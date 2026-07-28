# Pre-flight, run 3

Goal: **reader can rebuild the decoy calibration check on their own, without installing anything.**

Changed from run 2's "reader installs the skill" after the modal reader (weight 0.20) landed in
secondary, which is the skill's stop signal for a goal aimed at the wrong action.

## Reachability: could a perfect draft earn each persona a 9 on C12?

| Persona | Weight | Tier | next_step | Reachable? |
|---|---|---|---|---|
| modal-gtm-engineer | 0.20 | primary | rebuilds the decoy check this weekend | Yes. He already rebuilds mechanisms from posts; this one is small enough to hold in his head. |
| expert-ml-engineer | 0.20 | primary | adds a decoy artifact to his judge harness | Yes. He said outright he would steal it. Needs the threshold justified. |
| skimmer-technical-founder | 0.17 | primary | writes a worse version of his next post, checks his reviewer | Yes. A 2-minute action with no tooling. |
| novice-content-marketer | 0.15 | primary | makes a bad copy by hand, sends both to a colleague | Yes, and this is the unlock: the technique needs no terminal, so she stops being structurally capped. |
| buyer-head-of-content | 0.10 | primary | adds a decoy pass to her existing review process | Yes. It is a process change, not a purchase. |
| skeptic-ux-researcher | 0.18 | secondary | keeps the link, cites the calibration idea | Yes. She already called the decoy the one good idea in the piece. |

All six reachable. Primary weight 0.82, and the joint-highest-weight persona is primary. No
arithmetic ceiling.

Contrast with run 2, where three personas holding 0.48 could not exceed 6 on an install-shaped
question and capped the gate at 8.08 against a 9.0 floor.

## Tension: what does each reader want more of?

| Persona | Wants more | Wants less |
|---|---|---|
| expert | why 2.5, what the check fails to prove, failure modes | framing, motivation |
| modal | enough detail to rebuild it exactly | narrative |
| skimmer | the mechanism, in the first 45 seconds | everything else |
| novice | the concept in plain words, one worked example | thresholds, jargon |
| buyer | where it slots into an existing review | mechanism internals |
| skeptic | limits stated before benefits | claims |

**Residual tension, and it is much smaller than run 2's.** The expert wants the threshold justified;
the novice wants no numbers. That is one paragraph in conflict, not a whole document.

Run 2's tension was structural: the expert wanted mechanism detail across a six-part system while
the skimmer wanted brevity across the same 1400 words. Zero-sum, and it produced five oscillating
items. Narrowing the goal from "understand the system" to "rebuild one check" collapses the surface
area that both readers are competing over.

**Mitigation, decided now rather than at round 3:** the recipe goes first and complete, so the
skimmer and novice can stop reading at the point they have what they need. The threshold
justification and failure modes come after, where the expert will still find them and the novice has
already left. Ordering resolves what a length ceiling alone cannot.

Not splitting the artifact. Not widening the ceiling, which stays at 1400.
