# Changelog

## Round 0 (2026-07-28) — scored, no rewrite yet

Weighted mean **7.28** / 9.0. All four gate conditions failed.
Panel calibration passed: candidate beat the decoy by **3.77** points (needed 2.5), so the scores
are trustworthy.

### Convergent findings (6 of 7 personas raised these unprompted)

1. **The TODO comment shipped in the draft** and sits two sections below a quoted "in testing"
   result. Read as an admission that the quoted numbers came from nothing. Killed C4 credibility
   (4.62) and C12 action intent (4.78).
2. **No cost figure.** "About fifteen minutes" is wall clock only. Every persona asked for dollars
   or model calls, typical round count, and the name of the role that operates it. T5 = 4.55.
3. **No repeatability evidence.** The skeptic's loudest doubt was not "are simulated readers real"
   but "does this instrument return the same answer twice". The instrument predicted the wrong
   primary objection: T3 (synthetic-reader objection) scored 7.14, well above C9 (5.47).

### Structural (cannot be fixed by editing)

- **Absolute scoring versus pairwise.** The expert wants human agreement on a golden set, and notes
  the decoy proves only that the panel separates good from deliberately sabotaged, which is a weaker
  claim than the draft implies. Needs an experiment, not a paragraph.
- **No judge bias named.** Self-preference bias in particular, since the draft uses that exact
  argument to justify the slop linter and then does not apply it to the panel.

### Validity warning

Discriminant check failed: the non-target control scored 6.75 against a target mean of 7.28, a gap
of 0.53 against a 1.5 requirement. At a mean this low the whole panel is compressed, so re-check
after the rewrite before concluding the piece is generic.

## Rounds 1-3 (2026-07-28)

Trajectory: 7.28 -> 8.01 -> 7.94 -> 8.02. Plateau rule fired after round 3.

- **Round 1** (+0.73): added real run numbers, removed the TODO, moved the limits into section
  three, named the judge biases, stated the pairwise tradeoff.
- **Round 2** (-0.07): the targeted items jumped (bias question +1.69, cost +0.69) but the draft
  grew 83 words and clarity (-0.53), objection handling (-0.69), and credibility (-0.53) all fell.
  Bought coverage with length, which the word ceiling exists to prevent.
- **Round 3** (+0.08): cut 87 words, showed a rendered scorecard, fixed the install block, resolved
  "did this post pass its own gate".

### Root cause of the plateau: the instrument, not the draft

C12 was written as one concrete action ("install this and run it on your own draft"). Three personas
holding 0.48 of the weight are structurally incapable of scoring that highly: the buyer approves
rather than runs, the expert does not own marketing drafts, the skeptic is defending a budget
against this product category. Observed C12 by persona stayed at 4-6 for all three across all four
rounds while the modal reader reached 8.

Weighted ceiling on C12 with the other three at 10: about 8.1, against a 9.0 floor. **Unreachable by
arithmetic.** Cost of discovering it: 4 rounds, about 2M tokens.

### Skill changes made as a result

- C12 now reads each persona's `next_step` field instead of naming one universal action.
- `next_step` added to the persona schema and template.
- Pre-lock compatibility check: for each persona, confirm a perfect version of the content could
  plausibly earn a 9 on C12, or the gate is unreachable regardless of quality.
- Repeatability check and the golden-set limitation added to the scoring protocol.
- Loop now runs rounds unattended instead of pausing for approval between them.

### Not rerun under the corrected instrument

Changing the survey after seeing the scores voids the run by this skill's own rule. The post ships
at 8.02 with all scorecards published rather than at a number produced by a moved line.
