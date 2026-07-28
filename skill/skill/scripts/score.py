#!/usr/bin/env python3
"""Aggregate a content-review round, run the validity checks, and apply the gate.

The point of doing this in code rather than by inspection: the gate must be applied the same way
every round, thresholds must come from a file that was frozen before scoring started, and a
threshold cannot be quietly relaxed to manufacture a pass.

Usage:
    python3 score.py <workspace> --round N [--variant candidate]

Expects:
    <workspace>/config.json
    <workspace>/rounds/round-N/scores/<persona-id>.json

Writes:
    <workspace>/rounds/round-N/scorecard.md
    <workspace>/rounds/round-N/summary.json

Exit codes: 0 gate passed, 1 gate failed, 2 input or validity error that must be fixed first.
"""

import argparse
import json
import statistics
import sys
from pathlib import Path

MAX_SCORE = 10
MIN_SCORE = 1


def die(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(2)


def load_json(path):
    try:
        return json.loads(path.read_text())
    except FileNotFoundError:
        die(f"missing file: {path}")
    except json.JSONDecodeError as exc:
        die(f"invalid JSON in {path}: {exc}")


def effective(raw, reverse):
    """Reverse-keyed items are stored as raw agreement with a negative statement."""
    return (MAX_SCORE + MIN_SCORE) - raw if reverse else raw


def load_round(workspace, rnd, cfg):
    """Return {variant: {persona_id: {qid: raw_score}}} plus the raw submissions."""
    score_dir = workspace / "rounds" / f"round-{rnd}" / "scores"
    if not score_dir.is_dir():
        die(f"no scores directory at {score_dir}")

    known_personas = {p["id"] for p in cfg["personas"]}
    known_questions = {q["id"] for q in cfg["questions"]}

    variants, submissions = {}, []
    for path in sorted(score_dir.glob("*.json")):
        doc = load_json(path)
        pid = doc.get("persona_id")
        variant = doc.get("variant", "candidate")
        if pid not in known_personas:
            die(f"{path.name}: persona_id '{pid}' is not in config.json")

        by_q = {}
        for item in doc.get("scores", []):
            qid = item.get("q")
            if qid not in known_questions:
                die(f"{path.name}: question '{qid}' is not in config.json")
            raw = item.get("score")
            if not isinstance(raw, int) or not MIN_SCORE <= raw <= MAX_SCORE:
                die(f"{path.name}: {qid} score must be an integer {MIN_SCORE}-{MAX_SCORE}, got {raw!r}")
            by_q[qid] = raw

        missing = known_questions - set(by_q)
        if missing:
            die(f"{path.name}: missing scores for {sorted(missing)}")

        variants.setdefault(variant, {})[pid] = by_q
        submissions.append((path.name, doc))

    if not variants:
        die(f"no score files found in {score_dir}")
    return variants, submissions


def check_evidence(submissions):
    """Scores of 9-10 need a quote; scores of 7 and below need a specific fix."""
    problems = []
    for name, doc in submissions:
        for item in doc.get("scores", []):
            qid, raw = item.get("q"), item.get("score")
            if raw >= 9 and not (item.get("evidence") or "").strip():
                problems.append(f"{name}: {qid} scored {raw} with no verbatim evidence")
            if raw <= 7 and not (item.get("fix") or "").strip():
                problems.append(f"{name}: {qid} scored {raw} with no specific fix")
    return problems


def aggregate(scored, cfg):
    """Compute persona means, the weighted mean, and per-question means over scored personas."""
    reverse = {q["id"]: bool(q.get("reverse")) for q in cfg["questions"]}
    qids = [q["id"] for q in cfg["questions"]]
    weights = {p["id"]: float(p["weight"]) for p in cfg["personas"]}

    persona_mean, persona_stdev, eff = {}, {}, {}
    for pid, by_q in scored.items():
        vals = [effective(by_q[q], reverse[q]) for q in qids]
        eff[pid] = dict(zip(qids, vals))
        persona_mean[pid] = statistics.fmean(vals)
        persona_stdev[pid] = statistics.pstdev(vals) if len(vals) > 1 else 0.0

    targets = [pid for pid in scored if weights.get(pid, 0) > 0]
    total_w = sum(weights[pid] for pid in targets)
    if total_w <= 0:
        die("no scored personas with weight > 0 in this variant")
    if abs(total_w - 1.0) > 0.01:
        print(f"WARNING: weights of present personas sum to {total_w:.3f}, normalizing", file=sys.stderr)

    weighted_mean = sum(weights[pid] * persona_mean[pid] for pid in targets) / total_w
    question_mean = {
        q: sum(weights[pid] * eff[pid][q] for pid in targets) / total_w for q in qids
    }
    return {
        "persona_mean": persona_mean,
        "persona_stdev": persona_stdev,
        "weighted_mean": weighted_mean,
        "question_mean": question_mean,
        "targets": targets,
        "effective": eff,
    }


def check_straightlining(scored, cfg):
    """A rater who agrees with a positive claim and its negation is pattern-filling."""
    rev = [q["id"] for q in cfg["questions"] if q.get("reverse")]
    pos = [q["id"] for q in cfg["questions"] if not q.get("reverse")]
    if not rev:
        return ["no reverse-keyed item in the instrument; straight-lining cannot be detected"]
    flags = []
    for pid, by_q in scored.items():
        rev_raw = statistics.fmean([by_q[q] for q in rev])
        pos_raw = statistics.fmean([by_q[q] for q in pos])
        if rev_raw >= 7 and pos_raw >= 8:
            flags.append(
                f"{pid}: agreed with the reverse-keyed item (raw {rev_raw:.1f}) while rating "
                f"positive items {pos_raw:.1f}; round is unreliable"
            )
    return flags


def detect_tension(workspace, rnd, cfg, current, noise):
    """Find items that swing up then down (or down then up) across rounds, and name the personas
    pulling in each direction.

    An oscillating item is the signature of two personas with opposing needs under a fixed
    constraint. No rewrite resolves it: satisfying one reader costs the other, round after round.
    The output is a structural finding, not a fix list.
    """
    hist = []
    for prior in range(rnd):
        path = workspace / "rounds" / f"round-{prior}" / "summary.json"
        if path.is_file():
            hist.append(json.loads(path.read_text()))
    if len(hist) < 2:
        return []
    hist.append({"question_mean": current["question_mean"],
                 "persona_question": current["effective"]})

    threshold = max(3 * noise, 0.3) if noise else 0.3
    findings = []
    for q in current["question_mean"]:
        series = [h["question_mean"].get(q) for h in hist]
        if any(v is None for v in series):
            continue
        deltas = [b - a for a, b in zip(series, series[1:])]
        flips = [(i, deltas[i], deltas[i + 1]) for i in range(len(deltas) - 1)
                 if deltas[i] * deltas[i + 1] < 0
                 and abs(deltas[i]) > threshold and abs(deltas[i + 1]) > threshold]
        if not flips:
            continue
        i, d1, d2 = flips[0]
        # Who moved in each direction over the swing that went up?
        up_leg = i if d1 > 0 else i + 1
        movers = {}
        for pid in current["effective"]:
            a = hist[up_leg].get("persona_question", {}).get(pid, {}).get(q)
            b = hist[up_leg + 1].get("persona_question", {}).get(pid, {}).get(q)
            if a is not None and b is not None:
                movers[pid] = b - a
        gained = sorted([p for p, d in movers.items() if d > 0.5], key=lambda p: -movers[p])
        lost = sorted([p for p, d in movers.items() if d < -0.5], key=lambda p: movers[p])
        findings.append({
            "q": q, "series": [round(v, 2) for v in series],
            "gained": gained, "lost": lost,
        })
    return findings


def optimistic_ceiling(workspace, rnd, cfg, current):
    """The weighted mean you would get if every reader gave every item its best-ever score, all at
    once. Nothing can score above this. If the gate sits above it, the gate is not a quality bar,
    it is an impossible one, and no rewrite will ever clear it."""
    best = {}
    for prior in range(rnd + 1):
        path = workspace / "rounds" / f"round-{prior}" / "summary.json"
        pq = (json.loads(path.read_text()).get("persona_question") if path.is_file()
              else current["effective"] if prior == rnd else None)
        if not pq:
            continue
        for pid, qs in pq.items():
            for q, v in qs.items():
                best[(pid, q)] = max(best.get((pid, q), 0), v)
    for pid, qs in current["effective"].items():
        for q, v in qs.items():
            best[(pid, q)] = max(best.get((pid, q), 0), v)
    if not best:
        return None
    qids = [q["id"] for q in cfg["questions"]]
    weights = {p["id"]: float(p["weight"]) for p in cfg["personas"]}
    targets = current["targets"]
    tw = sum(weights[p] for p in targets)
    try:
        return sum(weights[p] * statistics.fmean([best[(p, q)] for q in qids])
                   for p in targets) / tw
    except KeyError:
        return None


def previous_means(workspace, rnd):
    means = []
    for prior in range(rnd):
        path = workspace / "rounds" / f"round-{prior}" / "summary.json"
        if path.is_file():
            means.append((prior, json.loads(path.read_text()).get("weighted_mean")))
    return [(r, m) for r, m in means if isinstance(m, (int, float))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workspace")
    ap.add_argument("--round", type=int, required=True)
    ap.add_argument("--variant", default="candidate")
    args = ap.parse_args()

    workspace = Path(args.workspace)
    cfg = load_json(workspace / "config.json")
    th = cfg["thresholds"]

    variants, submissions = load_round(workspace, args.round, cfg)
    if args.variant not in variants:
        die(f"variant '{args.variant}' not found; present: {sorted(variants)}")

    agg = aggregate(variants[args.variant], cfg)
    blockers, warnings = [], []

    # --- validity checks -------------------------------------------------
    ev = check_evidence([(n, d) for n, d in submissions if d.get("variant", "candidate") == args.variant])
    blockers.extend(ev)
    blockers.extend(check_straightlining(variants[args.variant], cfg))

    for pid in agg["targets"]:
        if agg["persona_stdev"][pid] < th["persona_stdev_floor"]:
            warnings.append(
                f"{pid}: stdev {agg['persona_stdev'][pid]:.2f} below {th['persona_stdev_floor']}; "
                "flat scores across 20 dimensions is not a judgment"
            )

    decoy_gap = None
    if args.round == 0 and "decoy" in variants:
        decoy_gap = agg["weighted_mean"] - aggregate(variants["decoy"], cfg)["weighted_mean"]
        if decoy_gap < th["decoy_gap"]:
            blockers.append(
                f"discrimination failed: candidate beats decoy by only {decoy_gap:.2f} "
                f"(need {th['decoy_gap']}). The panel cannot tell good from bad; recalibrate."
            )
    elif args.round == 0:
        warnings.append("no decoy variant scored in round 0; the panel is uncalibrated")

    # Discriminant is measured on FIT items only (relevance, action intent), never on the full mean.
    # Craft quality is universal: a non-target reader can admire clear, honest prose and still have
    # no use for it. Comparing full means punishes good writing and hides the real signal.
    control_gap = None
    fit_items = th.get("fit_items", ["C2", "C12"])
    controls = [p["id"] for p in cfg["personas"] if p["weight"] == 0 and p["id"] in variants[args.variant]]
    if controls:
        tgt_fit = statistics.fmean([agg["question_mean"][q] for q in fit_items])
        ctl_fit = statistics.fmean(
            [agg["effective"][c][q] for c in controls for q in fit_items])
        control_gap = tgt_fit - ctl_fit
        if control_gap < th["control_gap"]:
            warnings.append(
                f"discriminant check on {fit_items}: non-target control is only {control_gap:.2f} "
                f"below target (need {th['control_gap']}). The content reads as generic, not sharp."
            )

    # Repeatability: same draft, same personas, a second independent pass. This is the noise floor.
    repeat_gap = None
    if "candidate-repeat" in variants and args.variant == "candidate":
        repeat_gap = abs(agg["weighted_mean"] - aggregate(variants["candidate-repeat"], cfg)["weighted_mean"])
        if repeat_gap >= th.get("repeat_max", 0.5):
            blockers.append(
                f"repeatability failed: two identical runs differ by {repeat_gap:.2f} "
                f"(max {th.get('repeat_max', 0.5)}). Round-to-round deltas below this are noise."
            )

    # --- gate ------------------------------------------------------------
    # Tiered floors. Tier is assigned at lock time from whether a persona's next_step IS the goal
    # behavior, and frozen. A persona is never demoted after its scores are seen.
    tiers = {p["id"]: p.get("tier", "primary") for p in cfg["personas"]}
    floor_for = {"primary": th["persona_floor"], "secondary": th.get("secondary_floor", 7.5)}
    breaches = [(p, agg["persona_mean"][p], floor_for[tiers[p]])
                for p in agg["targets"] if agg["persona_mean"][p] < floor_for[tiers[p]]]
    worst_persona = min(agg["targets"], key=lambda p: agg["persona_mean"][p] - floor_for[tiers[p]])
    worst_q = min(agg["question_mean"], key=agg["question_mean"].get)
    action_id = th.get("action_intent_id", "C12")
    gate = [
        ("weighted mean", agg["weighted_mean"], th["weighted_mean"]),
        (f"lowest persona vs its floor ({worst_persona}, {tiers[worst_persona]})",
         agg["persona_mean"][worst_persona], floor_for[tiers[worst_persona]]),
        (f"lowest question ({worst_q})", agg["question_mean"][worst_q], th["question_floor"]),
        (f"action intent ({action_id})", agg["question_mean"][action_id], th["action_intent_floor"]),
    ]
    gate_rows = [(label, val, req, val >= req) for label, val, req in gate]
    passed = all(ok for _, _, _, ok in gate_rows) and not blockers

    # --- trajectory ------------------------------------------------------
    history = previous_means(workspace, args.round) + [(args.round, agg["weighted_mean"])]
    deltas = [b - a for (_, a), (_, b) in zip(history, history[1:])]
    plateau = len(deltas) >= 2 and all(d < th["plateau_delta"] for d in deltas[-2:])

    # Best-round retention. A rewrite that scores worse than the round it replaced is a failed
    # rewrite, not progress. Roll back to the best draft and try different fixes.
    best_round, best_mean = max(history, key=lambda rm: rm[1])
    regressed = best_round != args.round
    if regressed:
        warnings.append(
            f"REGRESSION: round {args.round} ({agg['weighted_mean']:.2f}) scores below round "
            f"{best_round} ({best_mean:.2f}). Roll back to round {best_round}'s draft and apply a "
            "different set of fixes. Do not build the next rewrite on this one."
        )

    ceiling = optimistic_ceiling(workspace, args.round, cfg, agg) if args.round >= 1 else None
    if ceiling is not None and ceiling < th["weighted_mean"]:
        blockers.append(
            f"THRESHOLD UNREACHABLE: the optimistic ceiling is {ceiling:.2f}, below the "
            f"{th['weighted_mean']} gate. That is every reader's best-ever score on every item at "
            "once. No draft can clear this gate. The threshold is inconsistent with the anchors, "
            "not too demanding for the content. Recalibrate the threshold and restart at round 0; "
            "do not keep rewriting."
        )

    # Structural tension: opposing readers under a fixed constraint. No rewrite resolves it.
    noise = None
    r0 = workspace / "rounds" / "round-0" / "summary.json"
    if r0.is_file():
        noise = json.loads(r0.read_text()).get("repeat_gap")
    tension = detect_tension(workspace, args.round, cfg, agg, noise)
    if len(tension) >= 3:
        warnings.append(
            f"STRUCTURAL TENSION: {len(tension)} items oscillate across rounds "
            "(fixing one costs another, repeatedly). This is not a rewrite problem. Stop the loop "
            "and choose: widen the length budget, split the artifact so each audience gets its own "
            "piece scored by its own panel, or narrow the panel to the readers the goal targets."
        )

    # --- output ----------------------------------------------------------
    out = workspace / "rounds" / f"round-{args.round}"
    lines = [
        f"# Scorecard: round {args.round} ({args.variant})",
        "",
        f"**Weighted mean: {agg['weighted_mean']:.2f}** / {th['weighted_mean']} required",
        f"**Gate: {'PASS' if passed else 'FAIL'}**",
        "",
        "## Gate",
        "",
        "| Criterion | Value | Required | |",
        "|---|---|---|---|",
    ]
    lines += [f"| {l} | {v:.2f} | {r} | {'pass' if ok else 'FAIL'} |" for l, v, r, ok in gate_rows]

    lines += ["", "## Personas", "", "| Persona | Weight | Mean | Stdev |", "|---|---|---|---|"]
    wmap = {p["id"]: p["weight"] for p in cfg["personas"]}
    for pid in sorted(agg["persona_mean"], key=lambda p: agg["persona_mean"][p]):
        lines.append(
            f"| {pid}{' (control)' if wmap[pid] == 0 else ''} | {wmap[pid]:.2f} | "
            f"{agg['persona_mean'][pid]:.2f} | {agg['persona_stdev'][pid]:.2f} |"
        )

    lines += ["", "## Questions, weakest first", "", "| Q | Mean |", "|---|---|"]
    for q, m in sorted(agg["question_mean"].items(), key=lambda kv: kv[1])[:20]:
        lines.append(f"| {q} | {m:.2f} |")

    if tension:
        lines += ["", "## Structural tension", "",
                  "| Item | Across rounds | Rose for | Fell for |", "|---|---|---|---|"]
        for f in tension:
            lines.append(f"| {f['q']} | {' -> '.join(str(v) for v in f['series'])} | "
                         f"{', '.join(f['gained']) or 'nobody'} | {', '.join(f['lost']) or 'nobody'} |")
        lines.append("")
        lines.append("Items that swing and swing back mean two readers want opposite things. "
                     "Rewriting trades one for the other; it does not converge.")

    lines += ["", "## Validity"]
    if decoy_gap is not None:
        lines.append(f"- Discrimination (candidate minus decoy): **{decoy_gap:.2f}**, need {th['decoy_gap']}")
    if control_gap is not None:
        lines.append(f"- Discriminant on {fit_items} (target minus control): **{control_gap:.2f}**, need {th['control_gap']}")
    if ceiling is not None:
        lines.append(f"- Optimistic ceiling (every reader's best-ever score on every item): "
                     f"**{ceiling:.2f}** against a {th['weighted_mean']} gate")
    if repeat_gap is not None:
        lines.append(f"- Repeatability (noise floor between two identical runs): **{repeat_gap:.2f}**, max {th.get('repeat_max', 0.5)}")
    lines += [f"- BLOCKER: {b}" for b in blockers] if blockers else ["- No blockers"]
    lines += [f"- warning: {w}" for w in warnings]

    if len(history) > 1:
        lines += ["", "## Trajectory", ""]
        lines += [f"- round {r}: {m:.2f}" for r, m in history]
        lines.append(f"- best round so far: **{best_round}** at {best_mean:.2f}")
        if plateau:
            lines.append(
                f"- **Plateau**: under +{th['plateau_delta']} for two consecutive rounds. "
                "Stop and report surviving objections."
            )
    if args.round >= th["max_rounds"] and not passed:
        lines.append(f"- **Round limit {th['max_rounds']} reached without a pass.** Deliver the best round and name the blockers.")

    (out / "scorecard.md").write_text("\n".join(lines) + "\n")
    (out / "summary.json").write_text(json.dumps({
        "round": args.round,
        "variant": args.variant,
        "weighted_mean": round(agg["weighted_mean"], 4),
        "persona_mean": {k: round(v, 4) for k, v in agg["persona_mean"].items()},
        "question_mean": {k: round(v, 4) for k, v in agg["question_mean"].items()},
        "persona_question": {p: dict(qs) for p, qs in agg["effective"].items()},
        "decoy_gap": None if decoy_gap is None else round(decoy_gap, 4),
        "repeat_gap": None if repeat_gap is None else round(repeat_gap, 4),
        "ceiling": None if ceiling is None else round(ceiling, 4),
        "regressed": regressed,
        "best_round": best_round,
        "control_gap": None if control_gap is None else round(control_gap, 4),
        "blockers": blockers,
        "warnings": warnings,
        "plateau": plateau,
        "tension": tension,
        "passed": passed,
    }, indent=2) + "\n")

    print("\n".join(lines))
    if blockers:
        print("\nValidity blockers must be resolved before this round counts.", file=sys.stderr)
        sys.exit(2)
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
