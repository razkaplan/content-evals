# Rewrite protocol

The rewrite is where the loop either improves the content or learns to game the survey. The
difference comes down to what the rewriting agent is allowed to see.

## The rewriter never sees the scores

Give it the `fix` notes, the `verbatim_reaction` lines, and the `would_forward_to` answers. Withhold
the numbers, the per-question means, the gate status, the distance to 9.0, and the round number.

An agent that knows C4 scored 6.2 optimizes C4. An agent that knows a platform lead wrote "I stopped
at the second paragraph because the 40% number had no source" fixes the content. The first raises
the score without improving the draft, which is exactly the failure this loop is meant to avoid.

The orchestrator uses the numbers to decide **which** complaints to hand over. The rewriter only ever
sees complaints.

## Triage before rewriting

Group every `fix` note from the round into four buckets:

1. **Convergent** (two or more personas raised it): fix first, always. These are real.
2. **High-weight single** (one persona, weight >= 0.20): fix, unless it directly conflicts with a
   convergent fix.
3. **Low-weight single**: fix only if cheap and harmless to others.
4. **Structural**: cannot be fixed by editing (wrong format, wrong channel, a claim you cannot
   substantiate, a promise the product does not keep). **Do not attempt these.** Log them in
   `changelog.md` as `structural`, surface them to the user, and stop pretending rounds will
   resolve them.

Bucket 4 is the honest exit from a plateau. A loop that keeps rewriting around a structural problem
burns rounds and converges at 8.6 forever.

## Rules for the rewrite

- **Hard constraints beat every persona.** Length ceiling, channel, banned words, house style. A
  persona asking for something the constraints forbid gets logged, not obeyed.
- **Never delete something a high-weight persona quoted approvingly.** Passages that earned a 9 or 10
  with evidence are protected. Losing a strength to fix a weakness is how round 3 scores below
  round 2.
- **One change per complaint.** Traceable edits. Rewriting wholesale destroys the ability to tell
  which change moved which score.
- **Cap the round at convergent plus high-weight fixes.** Applying every complaint at once is how a
  round regresses: each fix is locally correct, the sum is longer and muddier, and you cannot tell
  which one cost you the half point. Bucket 3 waits for a later round.
- **Net word count must not rise** unless the ceiling has room and a convergent fix genuinely needs
  the space. Pay for new material by cutting elsewhere in the same round.
- **Fix causes, not symptoms.** "Add a source for the 40% number" means find the source or drop the
  number. It does not mean adding the word "roughly".
- **Do not add length to solve a clarity problem.** C6 (effort) falls when C1 (clarity) is bought
  with volume, and the average barely moves.
- **Do not write to the questions.** Inserting a sentence that names the exact thing an item asks
  about is gaming. The panel is blind to the survey's origin, but the drift audit is not blind to a
  draft that reads like a checklist.
- **Preserve the author's voice.** The goal is the user's content, improved, not the panel's content.
  If the panel's feedback would flatten a deliberate stylistic choice, log it and ask.

## Changelog format

Append to `changelog.md` every round. This is the artifact the user actually reads afterwards.

```markdown
## Round 2

### Applied
- **Sourced the 40% claim** (convergent: skeptic-platform-lead, expert-sre)
  Trigger: "no source, so I assumed it was a vendor number"
  Change: replaced with the 2026 measured figure plus a link to the methodology.
- **Moved the failure mode into the opening** (high-weight: skimmer-vp, w=0.25)
  Trigger: "I gave it 30 seconds and never found out what it fixes"
  Change: lead paragraph now names the failure in the first sentence.

### Declined
- **"Add a comparison table"** (low-weight: novice-analyst, w=0.10)
  Reason: would push past the 900-word ceiling. Logged for a future companion piece.

### Structural (not fixable by editing)
- **"I would need to see it running before I would believe this"** (skeptic-platform-lead)
  Reason: needs a demo or a public benchmark, not a rewrite. Surfaced to the user.
```

## After the rewrite

Score the new draft with a **fresh set of subagents**. Never reuse a scoring context across rounds:
a rater that saw round 1 will score round 2 relative to it, which is exactly the drift the protocol
is built to prevent.

## When rewriting stops helping

If two consecutive rounds gain under +0.3, stop. Report:

- the trajectory by round,
- the surviving objections, split into fixable and structural,
- and what a human needs to decide or supply (a real number, a customer quote, a demo, a narrower
  audience).

A truthful 8.4 with three named blockers is a better deliverable than a manufactured 9.1.
