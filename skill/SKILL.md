---
name: content-review-loop
description: >-
  Stress-test and rewrite any piece of content against a simulated panel of reader personas until
  it clears a quantified quality gate. Researches the real audience, builds weighted personas,
  writes a locked 20-question survey, has each persona score the draft blind, rewrites from the
  complaints, and repeats until the weighted average clears a threshold derived from the scoring
  anchors, with per-persona and per-question floors. Use whenever the user wants content reviewed, critiqued, pressure-tested, or improved
  against an audience: blog posts, landing pages, decks, one-pagers, emails, docs, launch copy,
  pitches, playbooks, README files, or scripts. Triggers include "review this content", "will this
  land with", "persona review", "reader feedback", "how would my audience react", "score this
  draft", "make this good enough for", "content review loop", "rewrite until it is good",
  "simulate readers", "audience test", "critique this post".
---

# Content Review Loop

A closed loop that improves content against a measurable target instead of taste. The user supplies
a draft and a goal. This skill builds a weighted reader panel grounded in real audience language,
locks a 20-question instrument, scores the draft blind, rewrites from the complaints, and repeats
until the panel clears the gate or the loop plateaus. The gate is derived from the anchors before
any scoring starts (section 3d) and never moved afterwards.

**The scoring is only worth as much as its validity controls.** An LLM asked to rate content 1-10
inflates and converges on 8-9 regardless of quality. Sections 4 and 5 exist to stop that. Do not
skip them to save a round; a loop without calibration produces a fake 9.2 and a draft that is no
better than round 0.

## Workspace

All state goes in `content-review/` next to the content being reviewed:

```
content-review/
  config.json          # personas, weights, question ids, thresholds  (locked after round 0)
  research.md          # grounded audience evidence with source URLs
  personas.md          # the panel, structured + narrative
  instrument.md        # the 20 locked questions with anchors
  rounds/
    round-0/candidate.md  decoy.md  scores/<persona-id>.json  scorecard.md
    round-1/...
  changelog.md         # what changed each round and why
  final.md             # the shipped draft
```

## The workflow

### 1. Intake (do not skip, do not guess)

Collect, and write into `config.json`:

- **The content.** A file path, or paste. If it does not exist yet, stop: this skill reviews, it
  does not draft from nothing.
- **The goal**, as one sentence naming a reader behavior, not a feeling. "Reader books a demo",
  "reader switches to our SDK", "reader forwards this to their VP". If the user gives a vague goal
  ("make it good"), convert it to a behavior and confirm.
- **The audience sketch** in the user's own words. Verbatim, however rough.
- **Hard constraints**: length ceiling, channel, deadline, banned words or house style. Check for a
  brand or style file in the repo and load it. Constraints are enforced in rewriting and are not
  negotiable by the panel.
- **Research budget**: default is on. Skip only if the user says so or the topic is internal and
  unsearchable.

### 1b. De-slop before anyone reads it

Read `references/anti-slop.md`. Run the checker on the intake draft:

```bash
python3 ~/.claude/skills/content-review-loop/scripts/slopcheck.py path/to/draft.md
```

Apply the de-slop edit pass, preserving the author's voice, until there are zero **hard** findings.
`review` findings are judgment calls; keep the ones the writer's voice earns and note them.

This is a hard constraint, not a scored dimension. The panel never sees a draft with open hard
findings, and it runs again after every rewrite. Asking a persona whether prose "sounds like AI" is
unreliable; a checker is not. The one exception is the decoy in section 5, which is allowed to be
sloppy on purpose.

### 2. Ground the personas in real audience data

Read `references/persona-design.md` before writing any persona. It carries the full Bright Data CLI
research recipe.

Use the `bdata` CLI for audience research: `discover` with an intent to find where the audience
complains, then `pipelines reddit_posts` / `youtube_comments` / `linkedin_posts` / `x_posts` for
verbatim quotes, `pipelines linkedin_job_listings` to calibrate role and seniority, and `scrape` for
specific pages. Query the `bright-data-kb` MCP first for anything about Bright Data's own
positioning. Save raw responses under `content-review/research/raw/`.

Capture into `research.md`: recurring objections ranked by frequency, the vocabulary they use, what
they already believe, what makes them bounce, who signs off. Every claim gets a source URL. This
file is the raw material for personas and for the 8 custom questions.

### 3. Build the panel: 6 scored personas plus 1 control

Follow the schema and the mandatory coverage matrix in `references/persona-design.md`. Use
`assets/persona.template.yaml`. Requirements:

- 6 scored personas, each with an audience weight; weights sum to 1.0.
- Coverage slots that must all be filled: skeptic, novice, expert practitioner, economic buyer,
  time-poor skimmer, plus the highest-volume archetype found in research.
- 1 non-target control persona, weight 0, never counted in the average. Used only for the
  discriminant check in section 5.
- Every persona carries 3 verbatim quotes from `research.md` with URLs. A persona with zero
  grounded quotes is flagged in the scorecard as unvalidated.

Show the panel to the user before scoring. This is the one point where a human correction is worth
far more than another round of compute.

### 3b. Pre-flight: is the gate reachable at all

Two checks, both free, both run before anything is scored. Skipping them is how a loop spends five
rounds discovering that no draft could have passed.

**Reachability.** For each persona, write its `next_step` and ask whether a perfect version of this
content could plausibly earn it a 9 on C12. If it could not, that persona caps the gate
arithmetically. Fix it here: change the persona, change the goal, or move the persona to secondary.

**Tension.** For each persona, write one line: *what does this reader want more of?* Then look for
pairs whose answers are mutually exclusive under the length ceiling. The expert wants more mechanism;
the skimmer wants less of everything. The novice wants the concept explained; the practitioner wants
it assumed. Under a fixed word budget those are zero-sum, and a single artifact cannot clear a hard
floor for both.

When a tension is real, decide **now**, not at round 4:

1. **Widen the length budget** and give each reader their own section.
2. **Split the artifact.** Two pieces, two panels, two scorecards. This is usually the right answer
   and the one authors resist.
3. **Tier the panel** (below), so the readers the goal targets carry the hard floor and the coverage
   readers carry a lower one.

If you skip this, `score.py` will find the tension empirically after three rounds by detecting items
that swing and swing back. That works, and it costs about 1.2M tokens more than asking the question
up front.

### 3c. Tier the panel

Every persona is scored, weighted, and reported. Not every persona is a target.

- **Primary**: its `next_step` *is* the goal behavior. Carries the full `persona_floor` (8.5).
- **Secondary**: on the panel for coverage, to catch a failure mode, but its next step is something
  else. Carries `secondary_floor` (7.5).

Set `tier` in `config.json` at lock time and freeze it. **A persona is never demoted after its
scores are seen.** That is the difference between a principled tier and moving the line, and it is
the single rule that keeps this from becoming a way to launder a failing round.

If the highest-weight persona lands in secondary, stop: the goal does not match the modal reader,
and no amount of rewriting fixes a goal aimed at the wrong action.

### 3d. Set the threshold from the anchors, not from a round number

**This is the step I got wrong, and it cost nine scoring rounds across three runs.**

The anchors say 7 means "fine, forgettable, and most content is a 7", 9 means "a real strength", and
raters are told that more than two 10s across 20 items means they are being generous. Those anchors
describe a scale whose realistic top end for excellent content is somewhere near 8.5, not 9.5.

Then I set the gate at a weighted mean of 9.0. On a 20-item survey across six readers with different
needs, that requires nearly every dimension to be a real strength for nearly every reader
simultaneously. The anchors and the threshold were mutually inconsistent from the first line of the
first draft. Three separate runs, three different goals and instruments, all converged to 7.9 to 8.2
and none of them could have done better.

**Derive the threshold before locking:**

1. Read your own anchors. What does the scale actually call excellent?
2. Estimate the ceiling: what would a genuinely outstanding piece score on each item, from each
   persona, given those anchors? A persona whose bounce trigger the piece cannot avoid does not give
   a 9 for structural reasons, the same way an off-goal `next_step` caps C12.
3. Set `weighted_mean` below that ceiling with room for a real pass, and set the per-question floor
   from the same reasoning.
4. Write the derivation into `config.json` as a `threshold_rationale` field, so the next person can
   see it was reasoned rather than rounded.

From round 1 onward `score.py` computes the **optimistic ceiling**: every reader's best-ever score
on every item, all at once. Nothing can exceed it. If the gate sits above the ceiling, that is a
hard blocker, because no rewrite can ever clear it.

**The integrity boundary.** A threshold is set once, before any scores exist, and never moved
afterwards. Discovering mid-run that the gate is unreachable does not license lowering it to
manufacture a pass on the current draft. It licenses recalibrating and **restarting at round 0**,
and saying plainly in the report that the earlier runs were graded against an impossible bar.

### 4. Lock the instrument

20 questions: the 12 core items in `references/core-instrument.md` verbatim, plus 8 written for
this topic. Rules for the 8, in full in `references/core-instrument.md`:

- Single-barrelled, behavior-anchored, no leading language.
- At least 2 are comprehension checks (does the reader now actually know X).
- At least 2 come from objections in `research.md`.
- At least 1 is **reverse-keyed**, phrased negatively, and marked `"reverse": true`.

Write them to `instrument.md` with the shared 1/4/7/9/10 anchors. Then **freeze it**. If the
instrument changes after round 0, every prior round's scores are void and the loop restarts at 0.

### 5. Round 0: calibrate before you trust any number

Round 0 scores two variants:

- `candidate.md`: the user's draft, unchanged.
- `decoy.md`: a deliberately degraded version of the same draft. Keep the topic and length; strip
  the specifics, generalize the claims, bury the point, add filler. Never show the panel which is
  which; never mention that a decoy exists.

Score both per section 6. Then run the validity checks in `references/scoring-protocol.md`:

| Check | Pass condition | On failure |
|---|---|---|
| Discrimination | candidate mean minus decoy mean >= 2.5 | Tighten anchors, re-run round 0. Do not proceed. |
| Straight-lining | no persona agrees with both a positive item and the reverse-keyed item | Void that persona's round, re-score once |
| Control persona | control mean at least 1.5 below the weighted target mean | Report: the content is generic, not universal |
| Evidence | every score >= 9 carries a verbatim quote; every score <= 7 carries a fix | Void and re-score that persona |

A panel that cannot tell the draft from the decoy cannot tell round 3 from round 4. Fix it here or
the whole loop is theater.

### 6. Score a round (blind)

One subagent per persona, launched in parallel in a single message. Isolation is the mechanism that
makes the score honest, so each subagent receives **only**: the content variant, its own persona
file, and `instrument.md`. It must never receive the round number, any prior score, the changelog,
the author's intent, the existence of other personas, or the fact that a loop is running.

Each returns strict JSON to `rounds/round-N/scores/<persona-id>.json`, or
`<persona-id>-decoy.json` for the round-0 decoy pass:

```json
{
  "persona_id": "skeptic-platform-lead",
  "variant": "candidate",
  "scores": [
    {"q": "C1", "score": 7, "evidence": "\"...verbatim quote...\"", "fix": "name the failure mode in the first 100 words"}
  ],
  "verbatim_reaction": "two sentences in the persona's own voice",
  "would_forward_to": "who, or nobody, and why"
}
```

Then aggregate deterministically. Do not eyeball the average:

```bash
python3 ~/.claude/skills/content-review-loop/scripts/score.py content-review --round 0
```

It writes `scorecard.md`, applies the reverse-key flip, runs the validity checks, and prints the
gate verdict.

### 7. The gate

All four must hold, plus all validity checks from section 5:

- Weighted mean across the 6 scored personas **>= 9.0**, and this round is not a regression
- Every persona's mean at or above **its tier floor** (primary 8.5, secondary 7.5)
- No single question's mean **< 8.0**
- Core item C12, action intent, **>= 9.0**

Averaging alone hides a persona who hates it and a question everyone fails. That is why the floors
exist.

### 8. Rewrite

Read `references/rewrite-protocol.md`. The short version: the rewriting agent gets the `fix` notes
and the verbatim reactions, **not the numbers**, so it fixes the reading experience instead of
optimizing a metric. Address the lowest-scoring items first, respect hard constraints, and never
delete something a high-weight persona praised. Log every change and its trigger in `changelog.md`.

Then run `slopcheck.py` on the new draft, and check it against the word ceiling in `config.json`.
Zero hard findings and under the ceiling before it goes back to the panel. Rewriting to please a
persona is the most common way slop gets reintroduced, usually as a punchier opener, a stronger
kicker, or another paragraph of coverage.

**Keep the best draft, not the latest.** If a round scores below the best round so far, `score.py`
flags a REGRESSION. Never let a regressed draft be the deliverable. Two ways to respond, and the
choice depends on whether you know what broke:

- **A convergent complaint names the cause.** Fix that one cause on the current draft and re-score.
  A regression with a single identified cause is a repairable edit, not a bad direction, and rolling
  back would also discard the items that improved. If the next round is still below the best, stop
  arguing and roll back.
- **No identified cause, or the drop exceeds the noise floor by a wide margin.** Roll back to the
  best draft and apply a different set of fixes. Do not compound a direction you cannot explain.

Compare the drop against the repeatability figure before treating it as real. A 0.07 fall against a
0.05 noise floor is nearly a tie; a 0.7 fall is a direction. Observed failure this guards against: a round that fixed the two
loudest complaints (+1.69 and +0.69 on those items) while clarity, effort, and credibility each fell
half a point, because the fixes arrived as 83 extra words.

### 9. Loop, and know when to stop

**Run the rounds unattended.** Score, rewrite, re-score, repeat, without pausing to ask whether to
continue. The user asked for a draft that clears the gate, so deliver rounds until one of the stop
conditions below fires. The only mid-loop interrupt is section 3's panel review and a validity
blocker that halts round 0. Reporting a failing round and waiting for permission is not a result.

Max **5 rounds**. Stop early and report honestly when:

- The gate passes. Then re-score the **round-0 original** blind one last time. If it now scores
  more than 1.0 above its round-0 result, the panel drifted upward and the pass is not credible.
  Say so plainly.
- Improvement is under +0.3 across two consecutive rounds. Report the plateau, the surviving
  objections, and which are structural rather than fixable by editing.
- Round 5 ends without a pass. Deliver the best round, name the exact blockers, and recommend what
  a human needs to decide.

Never report a pass you did not compute, and never quietly relax a threshold to reach one. A
truthful 8.4 with three named blockers is worth more than a manufactured 9.1.

## Deliverable

`final.md` plus a short summary: the score trajectory by round, what changed and why, which
objections survive, and any validity warning that fired.

## Reference files

- `references/anti-slop.md` : the always-on hard constraint, de-slop edit pass, final checklist
- `references/persona-design.md` : persona schema, coverage matrix, Bright Data CLI research recipe
- `references/core-instrument.md` : the 12 core questions, anchors, rules for the 8 custom ones
- `references/scoring-protocol.md` : blind scoring prompt, anti-inflation controls, gate math
- `references/rewrite-protocol.md` : how to rewrite from complaints without gaming the score
- `assets/persona.template.yaml`, `assets/config.template.json`
- `scripts/slopcheck.py` : deterministic slop linter, hard and review findings with line numbers
- `scripts/score.py` : deterministic aggregation, validity checks, scorecard

Anti-slop lexicon adapted from Peter Yang's `no-ai-slop`
(https://github.com/petergyang/no-ai-slop), MIT.
