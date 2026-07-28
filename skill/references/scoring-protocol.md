# Scoring protocol: blindness, anti-inflation, and the gate

The default failure mode of this whole approach is a panel that rates everything 8.5 and drifts to
9.2 by round 3 because the loop wants to end. Everything here is built to make that visible.

## Blindness is the mechanism

Each persona is scored by a **separate subagent**, all launched in parallel in a single message.
Context isolation is not an optimization, it is the control: a single agent scoring six personas in
one context anchors every persona on the first one's scores and knows exactly how many rounds have
passed.

A scoring subagent receives **only**:

1. The content variant, with no filename that reveals which variant it is
2. Its own persona file
3. `instrument.md`
4. The output format

It must **never** receive: the round number, any previous score, `changelog.md`, the author's
intent, the goal statement, the other personas, the existence of a decoy, or the fact that a loop is
running. Any of these produce cooperative scoring.

## Scoring prompt template

```
You are the person described below. Not an assistant playing them, and not a reviewer: you are this
person, reading this on your own time, with your own priorities and your own patience.

<persona>
{full persona file, header and narrative}
</persona>

You just read the following.

<content>
{variant content}
</content>

Answer the survey below as yourself. Use the anchors exactly as written. A 7 means "fine,
forgettable" and most content is a 7. A 10 means the best you have seen in a year; if you are giving
out more than two, you are being generous rather than accurate.

<survey>
{instrument.md}
</survey>

Rules:
- Any score of 9 or 10 requires a verbatim quote from the content that earns it. If you cannot find
  the quote, the score is too high.
- Any score of 7 or below requires one specific fix. Not "add more detail": name the exact thing.
- Reverse-keyed items are marked. Score your agreement with the statement as written.
- Judge only what is here. Do not credit it for what it might do elsewhere, and do not assume
  charitable intent behind an unclear passage.

Return only JSON matching this schema:
{schema}
```

Ask for the JSON via a structured output schema where the harness supports it, so a malformed
response is retried at the tool layer rather than parsed loosely.

## Round 0 calibration: the decoy

Round 0 scores two variants. The panel is never told there is more than one.

- `candidate.md`: the user's draft, untouched.
- `decoy.md`: same topic, same approximate length, deliberately worse. Strip the specific numbers and
  names, generalize every concrete claim, move the main point to the last third, add a paragraph of
  throat-clearing, replace the strongest example with a vague assertion. It must remain plausible
  content, not obvious garbage: an obvious strawman passes the check without proving anything.

**Discrimination check:** `candidate mean - decoy mean >= 2.5`.

If the gap is under 2.5, the panel is not discriminating and every number it produces afterwards is
noise. Do not proceed. Tighten the anchors (make 10 harder, describe 7 more bluntly), make the
personas more impatient and more specific about what they will not tolerate, and re-run round 0. If
two attempts fail, report to the user that the panel cannot be calibrated for this content type
rather than running a loop that cannot measure anything.

The decoy is scored **once**, in round 0. It is not re-scored in later rounds.

## The four validity checks

Run by `score.py` on every round. Each one that fires is printed in `scorecard.md`.

| Check | Pass condition | Meaning of failure | Action |
|---|---|---|---|
| **Discrimination** (round 0 only) | candidate mean minus decoy mean >= 2.5 | The panel cannot tell good from bad | Halt, recalibrate, re-run round 0 |
| **Straight-lining** | for each persona: reverse-keyed raw score is not >= 7 while the mean of positive items is also >= 8 | That rater agreed with a claim and its negation, so it pattern-filled | Void that persona's round, re-score once, then report as unreliable |
| **Variance** | per-persona standard deviation across items >= 0.8 | Uniform scores across 20 different dimensions is not a judgment | Flag in scorecard, weight the qualitative feedback over the number |
| **Discriminant (control)** | weighted target mean minus control mean >= 1.5 | A non-target reader likes it as much as the target does, so it is agreeable rather than sharp | Report: content is generic; recommend narrowing before another round |
| **Repeatability** (round 0 only) | same draft, same persona, scored twice: weighted means within 0.5 | The instrument does not return the same answer twice, so a round-to-round delta smaller than the spread means nothing | Report the spread; treat any improvement below it as noise |

### Repeatability, and why it belongs here

The first practitioner objection to any scoring instrument is not "is the rater real", it is **does
it return the same answer twice**. Without it you cannot distinguish a +0.4 round from measurement
noise, and the whole trajectory becomes decorative.

Run it once in round 0: score the candidate twice with two fresh subagents per persona, and report
the spread between the two weighted means. That number is the loop's noise floor. Any round-to-round
gain smaller than it is not a gain, and `plateau_delta` should be set at or above it rather than
left at the 0.3 default.

This doubles round-0 cost. It is the single most useful thing to spend that budget on, because
without it every later number is uninterpretable.

### The limit of the decoy check

Be precise about what discrimination proves. Beating a deliberately sabotaged draft by 2.5 points
shows the panel separates good from bad. It does **not** show the panel agrees with human readers,
or that it can rank two competent drafts. The stronger check, when the budget exists, is agreement
against a golden set: take 10 drafts two humans have already ranked, score them blind, and report
the rank correlation. Absolute scoring against anchors is weaker than pairwise comparison against a
fixed reference draft, and a run that has not done the golden-set check should say so rather than
implying calibration it has not earned.

## Reverse-key handling

Reverse-keyed items are stored raw, as agreement with the negative statement. `score.py` converts to
`effective = 11 - raw` before any aggregation. Never ask the rater to pre-flip it: the flip is what
makes the straight-lining check possible.

## Gate math

`score.py` computes, using effective scores:

```
persona_mean[p]   = mean of the 20 effective scores for persona p
weighted_mean     = sum over scored personas of weight[p] * persona_mean[p]
question_mean[q]  = weighted mean of effective score on q across scored personas
```

Pass requires **all** of:

- `weighted_mean >= 9.0`
- `min(persona_mean) >= 8.5` across all six scored personas
- `min(question_mean) >= 8.0` across all twenty items
- `question_mean["C12"] >= 9.0`
- No validity check firing on this round

Each floor exists for a specific failure the average hides: one persona who hates it, one dimension
everybody fails, and content that is admired but not acted on.

Thresholds live in `config.json` and are set once. **Lowering a threshold to reach a pass voids the
run.** If the user wants a different bar, restart the loop with it set from the beginning.

## Drift audit at the end

When the gate passes, re-score the **round-0 original** blind, one final time, with a fresh panel of
subagents. If it now scores more than 1.0 above its round-0 result, the panel has drifted upward and
the pass is not credible. Report the drift number alongside the pass and let the user decide.

This is the difference between "the content improved" and "the graders got nicer". Without the audit
you cannot tell those apart, and they look identical in the trajectory chart.

## Cost

Roughly 7 scoring subagents in round 0 (6 personas x 2 variants, minus reuse), then 6 per round, plus
one rewrite agent per round, plus 6 for the drift audit. A full 5-round run is on the order of 45
subagent calls. If the user wants it cheaper: 4 personas and 12 items, 3 rounds, but keep the decoy.
Dropping calibration to save two calls is the one cut that makes the rest worthless.
