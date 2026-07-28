# Evals for content

AI engineers stopped arguing about whether a model output was good sometime around 2024. They wrote
a rubric, built a graded set, and put a number on it. Content teams never made that move. We still
ship on the loudest opinion in the review thread.

I built a Claude skill that closes the gap. It treats a draft the way an eval harness treats a model
output: a fixed rubric, a panel of graders, a threshold, and a loop that runs until the draft clears
the threshold or the loop admits it is stuck.

The interesting part was not writing the rubric. It was making the grader trustworthy.

## The naive version, and why it fails

The obvious design takes about ten minutes to write and does not work:

1. Generate some reader personas.
2. Ask each one to rate the draft from 1 to 10.
3. Rewrite until the average clears 9.

Every step of that has a hole in it. A model asked to rate prose gives you 8.5 for almost anything
competent. Ask again after a rewrite and it gives you 8.7, because it can see the previous draft and
knows you want progress. Three rounds later you have a 9.2 and a draft nobody would read.

An eval that always passes is not an eval. It is a compliance ritual with a number attached.

Same three problems an AI engineer would recognize immediately. The grader is uncalibrated. The
grader is not blind. The metric is a single average, so it hides its own failures.

## Fixing the grader

Five controls, all of them borrowed from how you would evaluate a judge model.

**A decoy in round zero.** Before scoring anything for real, the panel scores two drafts: the
author's, and a deliberately degraded copy of it. Same topic, same length, specifics stripped out,
main point buried, claims generalized. The panel is never told either version exists.

If the real draft does not beat the decoy by at least 2.5 points, the loop halts. A panel that
cannot tell a good draft from a bad one cannot tell round three from round four, and every number it
produces afterward is noise. This check is cheap and it fails more often than I expected on the
first pass, usually because the anchors were too generous.

**Blind scoring, enforced by isolation.** Each persona is scored by a separate subagent that
receives the draft, its own persona file, and the survey. Nothing else. No round number, no previous
scores, no changelog, no statement of what the author was going for. One agent scoring six personas
in one context anchors all six on whatever it said first, and it always knows how many rounds have
gone by.

**Reverse-keyed items.** At least one survey question is phrased negatively, along the lines of
"I finished it still not knowing what I am supposed to do next." A rater who scores the positive
items high and agrees with the negative item too is pattern-filling rather than reading. That
combination gets flagged and the round is thrown out. Survey researchers have used this trick for
decades to catch people who tick boxes down the page.

**Evidence obligations.** Any score of 9 or 10 has to carry a verbatim quote from the draft that
earns it. Any score of 7 or below has to carry one specific fix. "Add more detail" is rejected.
"Say which database, and what the p99 was" is accepted. If a grader cannot quote the thing that
impressed it, it was not impressed.

**A drift audit at the end.** When the loop finally passes, it re-scores the original round-zero
draft one more time, blind, with a fresh panel. If the original now scores a point higher than it
did in round zero, the panel drifted upward and the pass does not count.

That last one is the difference between the content improving and the graders getting nicer. Both
look identical on a trajectory chart.

## Floors, not averages

The gate is four conditions, and all four have to hold:

- weighted mean at or above 9.0
- every individual persona at or above 8.5
- no single question below 8.0
- the "would you take the next step" question at or above 9.0

Each floor exists for something an average hides. One persona who hated it gets averaged away by
five who liked it. One dimension everybody failed disappears into nineteen they passed. And content
that readers admire but would not act on scores beautifully while achieving nothing.

In testing, the most common outcome was a draft that cleared 9.19 overall and failed on action
intent at 8.45. That is the useful failure. It says the writing is fine and the ask is not landing,
which is a different fix from "write better".

## The panel

Six weighted personas plus one control. The six fill fixed slots, each one there to catch a
different failure: the skeptic finds unsupported claims, the novice finds assumed context, the
expert finds oversimplification, the buyer finds the missing business case, the skimmer finds the
buried lede, and the modal reader represents whoever actually shows up.

The seventh is a control persona from outside the target audience, weighted zero and never counted.
If a non-target reader likes the draft as much as the target readers do, the draft is being
agreeable rather than sharp. Discriminant validity, applied to a blog post.

Personas come from research, not from imagination. The skill uses the Bright Data CLI to pull how
the audience actually talks: `bdata discover` with an intent filter to find where they complain,
then the Reddit, YouTube, LinkedIn, and X pipelines for verbatim comment text, and LinkedIn job
listings to calibrate what the role really involves. Each persona carries three real quotes with
source URLs. A persona without them gets marked ungrounded, and a pass that depended on ungrounded
personas is reported as low confidence.

Invented personas give polite, symmetric feedback. Grounded ones give you the sentence that fixes
the draft.

## Slop is a linter, not a survey question

Asking a language model whether prose sounds like AI is a waste of a round. It is grading its own
habits and it will forgive them.

So slop gets handled the way a build handles style. A checker runs over the draft, flags banned
words, empty phrases, binary contrasts, colon reveals, importance puffery, weasel attribution, and
em dashes, with line numbers and a fix for each. Hard findings block the round. The panel never sees
a draft with open hard findings, and the checker runs again after every rewrite, because rewriting
to please a persona is the most reliable way to reintroduce a punchy opener nobody asked for.

The lexicon is adapted from Peter Yang's `no-ai-slop` skill, which is worth reading on its own.

## What it does not do

Simulated readers are not readers. This does not predict conversion, and a 9.2 is not evidence that
anyone will click anything. What it does is catch, in about fifteen minutes, the failure modes that
a real review cycle catches in a week: the unsupported number, the buried point, the jargon the
novice bounced off, the ask nobody would act on.

It also refuses to lie about the result. If two rounds gain less than 0.3 between them, it stops and
reports the plateau instead of grinding out a fifth round. If the surviving objection needs a demo
or a customer quote or a benchmark, it says that the objection is structural and no amount of
editing will close it. A truthful 8.4 with three named blockers is more useful than a manufactured
9.1.

## Running it

The skill is on GitHub at [github.com/razkaplan/content-evals](https://github.com/razkaplan/content-evals).
Drop it in `~/.claude/skills/`, point it at a draft, and give it one sentence describing what you
want the reader to do.

```bash
python3 scripts/slopcheck.py draft.md
python3 scripts/score.py content-review --round 0
```

The scoring and the gate are Python, deliberately. The thresholds live in a config file that gets
frozen before the first round, and lowering one to reach a pass voids the run. That rule matters
more than it sounds like it should. The whole failure mode of self-grading systems is the grader
quietly moving the line, and the only defense is putting the line somewhere the grader cannot reach.

<!-- TODO Raz: add one paragraph here with your own numbers once you have run this on a real piece.
     The trajectory by round, and one specific objection a persona surfaced that you had missed.
     A real example will do more for this post than another paragraph of design rationale. -->
