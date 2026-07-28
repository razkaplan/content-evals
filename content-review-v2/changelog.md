# Run 2 changelog (corrected instrument)

Run 1 was voided by changing C12 from one universal action to each persona's own `next_step`.
Run 2 restarted at round 0 with a fresh decoy and a repeatability pass.

## Round 0: 8.19

All three validity checks passed for the first time.

| Check | Value | Required |
|---|---|---|
| Discrimination vs decoy | 4.42 | 2.5 |
| Discriminant on C2+C12 vs control | 6.01 | 1.5 |
| Repeatability (two identical runs) | 0.05 | under 0.5 |

The C12 fix worked: action intent went 5.81 -> 8.15 on the identical draft, and the panel mean
8.02 -> 8.19. The old discriminant check, measured on the full mean, had failed every round of run 1
(0.53, 1.01, 0.89). Measured on fit items only it reads 6.01. The old check was punishing good
writing, because a non-target reader can admire clear honest prose and still have no use for it.

## Round 1: 8.12 (REGRESSION, cause identified)

Restructure worked: C1 +0.52, C6 +0.15, C2 +0.13. But making the bias-to-control mapping explicit
exposed that position bias was named and never paired, and 6 of 6 personas flagged it. T4 fell 0.93.

Rollback rule refined as a result: a regression with a convergent identified cause is a repairable
edit, so fix the cause; a regression with no identified cause means roll back. Compare the drop to
the repeatability figure before treating it as real (0.07 against a 0.05 floor is nearly a tie).

## Round 2: 8.01 (second regression, plateau)

T4 recovered 6.97 -> 8.02, so the position-bias fix landed. C9, C6, C1, C2 all fell back.

**Oscillation.** Across rounds 0-2, five of twenty items swung up then down or down then up by more
than 0.3: C1, C11, T3, T4, T6. Every persona is flat or declining. The mean went 8.19, 8.12, 8.01.
With a 0.05 noise floor these are real movements, not measurement error, and they cancel.

## Outcome: rolled back to round 0, 8.19

The plateau rule fired on two consecutive sub-0.3 rounds. Best draft retained. 9.0 was not reached.

The remaining gap is not one blocker. Every question sits between 7.2 and 9.7, six items are below
the 8.0 floor, and fixing any one of them has cost another the same round. That is a content-shaped
limit rather than a bug: at 1400 words this piece cannot satisfy the expert's demand for mechanism
detail and the novice and skimmer's demand for less of it at the same time.

Options, none of which the loop can take on its own:
1. Raise the word ceiling and give each audience its own section.
2. Split into a short post plus a technical appendix, and score them as separate artifacts.
3. Accept 8.19 and ship, which is what the draft currently says it does.

## Structural fixes to the skill

The oscillation was not a property of this blog post. It was a contradiction in the skill: the
coverage matrix seats an expert and a time-poor skimmer on the same panel, then applies one hard
floor to every persona at a fixed word ceiling. Those readers want opposite things. Four changes:

1. **Pre-flight tension check** (SKILL.md 3b). For each persona, write what it wants more of. Any
   pair whose "more" is another's "less" is zero-sum under the length ceiling. Decide before round 0:
   widen the budget, split the artifact, or tier the panel.
2. **Automatic tension detection** (`score.py`). Flags items whose round-to-round deltas change sign
   by more than 3x the measured noise floor, and names which personas gained and which lost on each
   swing. On this run it reproduces the hand analysis exactly: C1, C11, T3, T4, T6.
3. **Tiered persona floors.** Primary personas, whose `next_step` is the goal behavior, keep the 8.5
   floor. Secondary personas, present for coverage, carry 7.5. Tier is set at lock time and frozen;
   a persona is never demoted after its scores are seen.
4. **Stop signal when the modal reader is secondary.** If the highest-weight persona's next step is
   not the goal behavior, the goal is aimed at the wrong action and no rewrite fixes it.

### Applying the tiers to this panel exposed the deeper problem

Primary: novice, skimmer, buyer. Secondary: modal, expert, skeptic.

Tiering did **not** rescue the score. All three primaries still fail their floor (novice 7.75,
buyer 8.00, skimmer 8.35 against 8.5), which is the evidence that a tier is not a way to launder a
failing round.

More importantly, `modal-gtm-engineer` is the joint-highest weight at 0.20 and lands in secondary.
His next step is "rebuilds the mechanism himself and posts it in his Slack", not "installs the
skill". **The goal was aimed at the wrong action for this audience.** The modal reader of this blog
borrows ideas; he does not adopt tools. Every round was optimizing for an install that the largest
group of readers was never going to perform.
