# Scorecard: round 2 (candidate)

**Weighted mean: 8.01** / 9.0 required
**Gate: FAIL**

## Gate

| Criterion | Value | Required | |
|---|---|---|---|
| weighted mean | 8.01 | 9.0 | FAIL |
| lowest persona vs its floor (novice-content-marketer, primary) | 7.65 | 8.5 | FAIL |
| lowest question (C9) | 7.17 | 8.0 | FAIL |
| action intent (C12) | 8.13 | 9.0 | FAIL |

## Personas

| Persona | Weight | Mean | Stdev |
|---|---|---|---|
| control-enterprise-hr-director (control) | 0.00 | 7.30 | 1.76 |
| novice-content-marketer | 0.15 | 7.65 | 0.91 |
| skeptic-ux-researcher | 0.18 | 7.75 | 1.04 |
| buyer-head-of-content | 0.10 | 7.85 | 1.06 |
| skimmer-technical-founder | 0.17 | 8.05 | 0.86 |
| expert-ml-engineer | 0.20 | 8.10 | 0.94 |
| modal-gtm-engineer | 0.20 | 8.45 | 0.97 |

## Questions, weakest first

| Q | Mean |
|---|---|
| C9 | 7.17 |
| T5 | 7.20 |
| C6 | 7.33 |
| C4 | 7.42 |
| C1 | 7.47 |
| C2 | 7.52 |
| C8 | 7.55 |
| T7 | 7.67 |
| C7 | 7.82 |
| T2 | 7.85 |
| T6 | 7.93 |
| C11 | 8.00 |
| T4 | 8.02 |
| C12 | 8.13 |
| T3 | 8.38 |
| T8 | 8.39 |
| C5 | 8.57 |
| T1 | 9.00 |
| C3 | 9.05 |
| C10 | 9.65 |

## Structural tension

| Item | Across rounds | Rose for | Fell for |
|---|---|---|---|
| C1 | 7.47 -> 7.99 -> 7.47 | modal-gtm-engineer, novice-content-marketer, skimmer-technical-founder | control-enterprise-hr-director |
| C11 | 8.0 -> 8.4 -> 8.0 | expert-ml-engineer, modal-gtm-engineer | nobody |
| T3 | 8.55 -> 7.9 -> 8.38 | modal-gtm-engineer, skeptic-ux-researcher | buyer-head-of-content |
| T4 | 7.9 -> 6.97 -> 8.02 | modal-gtm-engineer, buyer-head-of-content, control-enterprise-hr-director, expert-ml-engineer, novice-content-marketer | nobody |
| T6 | 8.01 -> 8.55 -> 7.93 | modal-gtm-engineer, control-enterprise-hr-director, novice-content-marketer, skimmer-technical-founder | skeptic-ux-researcher |

Items that swing and swing back mean two readers want opposite things. Rewriting trades one for the other; it does not converge.

## Validity
- Discriminant on ['C2', 'C12'] (target minus control): **2.83**, need 1.5
- No blockers
- warning: REGRESSION: round 2 (8.01) scores below round 0 (8.19). Roll back to round 0's draft and apply a different set of fixes. Do not build the next rewrite on this one.
- warning: STRUCTURAL TENSION: 5 items oscillate across rounds (fixing one costs another, repeatedly). This is not a rewrite problem. Stop the loop and choose: widen the length budget, split the artifact so each audience gets its own piece scored by its own panel, or narrow the panel to the readers the goal targets.

## Trajectory

- round 0: 8.19
- round 1: 8.12
- round 2: 8.01
- best round so far: **0** at 8.19
- **Plateau**: under +0.3 for two consecutive rounds. Stop and report surviving objections.
