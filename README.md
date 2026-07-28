# content-evals

A Claude skill that grades a draft the way an eval harness grades a model output: a locked rubric, a
blind panel of reader personas, a threshold with floors, and a rewrite loop that stops when it
passes or admits it is stuck.

The hard problem is not writing a rubric. It is trusting the grader. A language model asked to rate
prose returns 8.5 for anything competent, then 8.7 after a rewrite because it can see the previous
draft. Most of this repo is the machinery that stops that from happening.

## How it works

1. **Intake.** The draft, plus one sentence naming the reader behavior you want.
2. **De-slop.** A deterministic linter blocks the round on banned words, binary contrasts, puffery,
   weasel attribution, and em dashes. The panel never sees a draft with open hard findings.
3. **Research.** The Bright Data CLI pulls how the audience actually talks: `discover` with an
   intent filter to find where they complain, then Reddit, YouTube, LinkedIn, and X pipelines for
   verbatim quotes.
4. **Panel.** Six weighted personas filling fixed slots (skeptic, novice, expert, buyer, skimmer,
   modal reader) plus one non-target control. Each carries three real quotes with source URLs.
5. **Instrument.** 20 questions: 12 fixed core items, 8 written for the topic, at least one
   reverse-keyed. Locked before round 0. Changing it voids the run.
6. **Blind scoring.** One isolated subagent per persona. No round number, no prior scores, no
   changelog, no author intent.
7. **Gate.** Four conditions, all required.
8. **Rewrite.** The rewriting agent sees the complaints, never the numbers.
9. **Stop.** On pass, on plateau, or at round 5, and it reports which.

## The gate

| Condition | Default | Catches |
|---|---|---|
| Weighted mean | >= 8.4 | overall quality |
| Every persona's mean | >= 8.0 primary, 7.5 secondary | one reader who hated it, averaged away |
| Every question's mean | >= 7.8 | one dimension everybody failed |
| Action intent | >= 8.5 | admired but not acted on |

**Derive the threshold from your anchors, do not pick a round number.** The defaults above come from
the anchors this skill ships with, where 7 is the mode and raters are capped at about two 10s. An
earlier version set the gate at 9.0 and ran nine scoring rounds across three configurations before
the arithmetic showed why nothing ever cleared it: the optimistic ceiling, every reader's best-ever
score on every item at once, was 8.25. `score.py` now computes that ceiling and blocks the run when
the gate sits above it.

Thresholds live in a config file frozen before round 0. Lowering one mid-run to reach a pass voids
the run. An unreachable gate licenses recalibration plus a restart at round 0, never a quiet edit.

## The validity controls

| Control | Catches |
|---|---|
| Decoy calibration | A panel that cannot tell a good draft from a degraded one. Halts the run if the gap is under 2.5. |
| Blind scoring by subagent | Anchoring on prior rounds and cooperative score inflation. |
| Reverse-keyed item | A rater agreeing with a claim and its negation, which means pattern-filling. |
| Evidence obligation | A 9 with no quotable reason, a 7 with no specific fix. |
| Control persona | Content that reads as agreeable rather than sharp. |
| Drift audit | The graders getting nicer, which looks identical to the content improving. |
| Repeatability pass | A round-to-round delta smaller than the instrument's own noise. |
| Tension detection | Two readers with opposing needs, which makes items oscillate and never converge. |
| Ceiling check | A threshold no draft could ever clear. |

## Install

```bash
git clone https://github.com/razkaplan/content-evals
cp -R content-evals/skill ~/.claude/skills/content-review-loop
```

Then ask Claude to review a draft against your audience.

Research needs the Bright Data CLI:

```bash
npm i -g @brightdata/cli && bdata login
```

## Standalone scripts

Both run without Claude.

```bash
python3 skill/scripts/slopcheck.py draft.md
python3 skill/scripts/score.py content-review --round 0
```

`slopcheck.py` reports hard and review findings with line numbers and a fix for each, and exits 1 on
any hard finding. `score.py` aggregates a round, runs the validity checks, writes a scorecard, and
exits 0 on pass, 1 on fail, 2 on a validity blocker. No dependencies beyond the standard library.

## What it does not do

Simulated readers are not readers. This predicts nothing about conversion. It catches, in minutes,
the failure modes a real review cycle catches in a week: the unsupported number, the buried point,
the jargon that lost the novice, the ask nobody would act on. When an objection needs a demo or a
benchmark rather than an edit, it says so and stops rather than grinding out another round.

## Credits

Anti-slop lexicon and editing principles adapted from Peter Yang's
[no-ai-slop](https://github.com/petergyang/no-ai-slop), MIT.

MIT licensed.
