# Anti-slop: the always-on hard constraint

Adapted from Peter Yang's `no-ai-slop` skill (https://github.com/petergyang/no-ai-slop), MIT.
If that skill is installed in the session, invoke it for the editing pass and use this file only for
the loop integration rules below.

## Why this is a constraint and not a survey question

Asking a persona "does this sound like AI?" produces noise. The rater is a language model grading
language-model prose, and it will forgive its own habits. So slop is handled the way a linter handles
style: deterministically, before any human or simulated reader sees the draft.

**The panel never scores a draft with open hard findings.** Running the panel on sloppy prose wastes
a round on complaints that a checker catches for free, and it teaches the loop that the fix for
vagueness is more words.

## Where it runs in the loop

| When | What runs | Gate |
|---|---|---|
| Intake, before round 0 | `slopcheck.py` on the user's draft, then a de-slop edit pass | zero hard findings |
| After every rewrite | `slopcheck.py` on the new draft | zero hard findings, blocks scoring |
| Decoy generation | intentionally exempt | the decoy is allowed to be sloppy |
| Final delivery | `slopcheck.py` plus the eval checklist below | reported in the summary |

```bash
python3 ~/.claude/skills/content-review-loop/scripts/slopcheck.py draft.md
```

Findings come in two severities. **hard**: cut it, no judgment needed, blocks the round.
**review**: context-dependent, a human or the editing agent decides. A `review` finding that the
writer's voice justifies gets left alone and noted.

## The de-slop edit pass

Sharper and more human, without flattening the writer into generic polish.

- **Preserve the writer's real voice.** Notice the draft's vocabulary, cadence, bluntness, humor,
  uncertainty, and digressions first. Keep what is personal. Do not make every paragraph equally
  tidy.
- **Minimum effective edit.** Fix slop, errors, repetition, and genuinely unclear passages. Leave
  strong human sentences alone.
- **Be concrete.** "The integration improved efficiency" becomes "the integration cut deploy time
  from 40 minutes to 4". Names, numbers, dates, and mechanisms beat abstractions.
- **Protect the specific fact.** Never smooth a useful detail into generic importance.
- **Active voice, human subjects.** Never let inanimate things do human verbs.
- **Make verbs do the work.** "Made a decision" becomes "decided". "Has the ability to" becomes "can".
- **Keep useful edge.** Strong opinions, blunt language, humor, self-interruptions, and honest
  admissions belong to the writer. Do not make them safer.
- **Do not invent.** No new claims, stats, examples, or opinions. If a claim has no source, flag it
  for the user rather than inventing one.
- **Open it up, do not dumb it down.** Strip jargon and tangled structure, keep the substance.

## Patterns the checker flags

Full lexicon lives in `scripts/slopcheck.py`, which is the single source of truth. Summary:

**Banned words**: delve, foster, leverage, utilize, facilitate, empower, streamline, robust,
cutting-edge, paradigm shift, game changer, tapestry, realm, beacon, multifaceted, meticulous,
intricate, paramount, transformative, elevate, embark, supercharge, harness, ever-evolving.

**Empty phrases**: it's worth noting, at the end of the day, when it comes to, at its core, in
today's world, in the age of, the reality is, in order to, going forward, in this article, let's
dive in.

**Structural patterns**: binary contrasts ("not X, it's Y"), throat-clearing openers, faux-insight
setups ("what nobody tells you"), colon reveals, trailing `-ing` analysis clauses (highlighting,
underscoring), importance puffery, weasel attribution ("studies show"), synonym cycling, negative
listing, dramatic fragmentation, rhetorical setups, fake-profound kickers, summary-recap endings,
formatting slop (emoji headings, decorative bold, bullets that should be prose).

**Em dashes**: flagged as hard. None in short copy. This user's house rule is zero everywhere, so the
checker treats every em dash as hard by default.

## Interaction with the panel

Two rules keep the two systems from fighting:

1. **Anti-slop wins over a persona request.** If a persona asks for something the anti-slop rules
   forbid (more hype, a punchier kicker, a dramatic opener), log it in `changelog.md` under
   `Declined` and move on.
2. **Anti-slop never wins over a specific fact.** If de-slopping would delete a number, a name, or a
   mechanism, keep the fact and fix the sentence around it.

## Final eval checklist

Run before delivery, after the gate passes. Answer pass or fail, and fix anything that fails.

1. Does the edit preserve the writer's point without adding claims, examples, stats, or opinions?
2. Does it preserve their distinctive vocabulary, cadence, bluntness, humor, and digressions?
3. Are strong human sentences left alone rather than rewritten for consistency?
4. Is the amount of cutting proportional to the actual slop?
5. Do sentences earn their place, with concrete facts and direct verbs?
6. Active voice with human subjects where possible?
7. Are banned words, empty phrases, and inflated claims gone unless quoted as examples?
8. Are binary contrasts, negative listings, rhetorical setups, and throat-clearing openers removed?
9. Are puffery and weasel attribution replaced with plain facts and named sources, or flagged?
10. Are fake-profound kickers deleted rather than rewritten into better metaphors?
11. Are summary-recap endings cut, so it ends on a concrete point or next action?
12. Is formatting slop gone: emoji headings, decorative bold, bullets that should be prose?
13. Does it avoid robotic symmetry, repeated sentence shapes, and stacked punchy fragments?
14. Would the writer recognize this as their own voice?
15. Would it sound natural read aloud to a sharp colleague?
