# The instrument: 12 core questions, 8 custom, shared anchors

20 items is near the ceiling before a rater starts pattern-filling instead of judging. The split is
12 fixed and 8 custom, and the ratio is deliberate.

**Why fixed core items.** They make round 3 comparable to round 0, and this piece of content
comparable to the last one. They are the only reason the trajectory means anything.

**Why custom items.** A universal rubric cannot tell you that the reader still does not know what
the product actually does, or that the one objection your audience always raises went unanswered.
The custom items carry the topic.

**Lock rule.** The instrument is written once, before round 0, and frozen. Changing a question after
scoring has begun voids every prior round. A loop that edits its own measure will always reach 9.

## Shared anchors

Every item is scored 1 to 10 against these anchors. Put them at the top of `instrument.md` and
include them in every scoring prompt.

| Score | Means |
|---|---|
| **10** | Best I have seen on this dimension in the last year for someone in my role. I would be surprised to see better. |
| **9** | Clears the bar with room to spare. A real strength. |
| **7** | Fine. Does the job, forgettable. No complaint I would voice unprompted. |
| **4** | A problem I noticed while reading and would mention if asked. |
| **1** | Complete failure on this dimension. |

Scores of 2, 3, 5, 6, 8 are available; the anchors are reference points, not the only options.

**10 is rare by construction.** If a rater is handing out more than two 10s across 20 items, the
anchors are not being applied and the round is suspect.

## Evidence obligations

Not optional. `score.py` voids scores that violate them.

- Any score of **9 or 10** requires `evidence`: a verbatim quote from the content that earns it.
  If you cannot quote the thing that impressed you, it did not impress you.
- Any score of **7 or below** requires `fix`: one specific, actionable change. "Add more detail" is
  not a fix. "Say which database, and what the p99 was" is a fix.

## The 12 core items

Scored on the anchors above. Higher is better for the content on all 12.

| ID | Dimension | Question, asked in first person |
|---|---|---|
| C1 | Clarity | I understood the main point on a single read, without re-reading anything. |
| C2 | Relevance | This is about a problem I actually have right now, not one I might have someday. |
| C3 | Specificity | It gives concrete details, numbers, names, and examples rather than general claims. |
| C4 | Credibility | I believe the claims. The evidence offered is the kind I would accept. |
| C5 | Novelty | I learned something I did not already know. |
| C6 | Effort | What I got out of it was worth the time it took. It did not make me work for it. |
| C7 | Structure | Skimming it, I could find the part I needed and knew where I was. |
| C8 | Voice fit | It sounds like it was written for someone like me, in language I use. |
| C9 | Objection handling | The biggest doubt I had while reading was addressed, not sidestepped. |
| C10 | Honesty | It felt like it was being straight with me, including about limits and tradeoffs. |
| C11 | Memorability | Tomorrow I could tell a colleague the main point without looking at it again. |
| C12 | Action intent | I would take **my** next step, the one named in my persona file. |

C12 carries its own floor in the gate (mean >= 9.0). Content the panel likes but would not act on
has not achieved the goal, and averaging lets that hide.

### C12 is per-persona, and getting this wrong makes the gate unreachable

Every persona has a different next step, so C12 must read each persona's `next_step` field rather
than naming one universal action. The buyer approves a pilot, they do not run a CLI. The expert
borrows a mechanism, they may never adopt the tool. The skeptic stops objecting. The modal reader
installs it.

Phrasing C12 as one concrete action (`"I would install this and run it on my own draft"`) caps the
personas for whom that action is nonsensical, and the cap is arithmetic, not editorial. Measured on
a real run: three personas holding 0.48 of the weight were structurally stuck at 4 to 6 on an
install-shaped C12, which put the weighted ceiling near 8.1 against a 9.0 floor. No rewrite could
have passed. Four rounds were spent discovering that.

**Compatibility check before locking the instrument.** For each persona, write its `next_step` and
confirm that a perfect version of this content could plausibly earn a 9. If it could not, either the
persona does not belong on this panel, or the goal is wrong for this audience. Resolve it here, at
zero cost, rather than at round 3.

## Writing the 8 custom items

IDs `T1` through `T8`. Derived from the goal and from `research.md`, never from the draft itself:
questions written by reading the draft will grade it on what it already does well.

Composition requirements, all mandatory:

- **At least 2 comprehension checks.** Falsifiable knowledge, not feelings. "After reading, I could
  explain to a colleague what this product does differently from X." A high score here that the
  content does not actually support is caught by the evidence obligation.
- **At least 2 from objections in `research.md`.** Take the recurring complaint and ask whether this
  content resolves it. Quote the source objection in the item's note.
- **At least 1 reverse-keyed item.** Phrased negatively, marked `"reverse": true` in `config.json`.
  The rater scores agreement with the negative statement; `score.py` flips it to `11 - raw`.
  Examples: "This read like marketing copy dressed up as help." / "I finished it still not knowing
  what I am supposed to do next." A rater who scores both the positive items and the negative item
  highly is not reading, and the straight-lining check catches it.
- **At most 1 item per unique sub-topic.** Two items about pricing means pricing gets double weight
  in the average by accident.

Quality rules for each item:

- **Single-barrelled.** "Clear and convincing" is two questions and one unusable score.
- **Behavior or knowledge anchored** where possible, over sentiment.
- **Not leading.** "How well does this explain the powerful new capability" is a request for a high
  score, not a question.
- **Answerable from the content alone.** If a persona needs outside knowledge to answer, it is
  testing the persona, not the draft.

## instrument.md format

```markdown
# Instrument (LOCKED 2026-07-28)

## Anchors
[the table above]

## Evidence obligations
[the rules above]

## Items
- **C1** (core, clarity): I understood the main point on a single read...
...
- **T1** (custom, comprehension): After reading, I could explain what this does differently from...
- **T7** (custom, reverse-keyed): This read like marketing copy dressed up as help.
  _reverse: true. Source objection: "every vendor blog is just an ad" (https://...)_
```

Mirror the ids, `reverse` flags, and any per-question floors into `config.json` so `score.py` and the
prose stay in sync.
