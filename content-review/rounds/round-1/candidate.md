# Evals for content

AI engineers stopped arguing about whether a model output was good sometime around 2024. They wrote
a rubric, graded against it, and put a number on it. Content teams never made that move. We still
ship on the loudest opinion in the review thread.

So I built the content version. Then I ran this post through it. The first draft scored **7.28** and
failed all four of its gate conditions, and most of what you are reading now exists because of what
it caught.

## What it is

A Claude skill. You give it a draft and one sentence naming what you want the reader to do. It
researches your audience, builds six weighted reader personas plus a control, writes a 20-question
survey, has each persona score the draft blind in an isolated context, and rewrites from the
complaints until the panel clears a threshold. Scoring and the gate are Python, so they cannot be
argued out of a verdict.

## What it does not do

Simulated readers are not readers. Nielsen Norman Group's position is the right one: synthetic users
are useful for desk research and hypothesis generation, not for final decisions. A systematic review
of 182 papers reached the same conclusion. This does not predict conversion and a passing score is
not evidence anyone will click anything.

What it does is catch, in minutes, the failure modes a real review cycle catches in a week. It
replaces the first review round, the one where three colleagues tell you contradictory things. It
does not replace talking to customers.

## Why the obvious version fails

The naive design takes ten minutes to write and does not work:

1. Generate reader personas.
2. Ask each to rate the draft 1 to 10.
3. Rewrite until the average clears 9.

Every step has a hole. A model asked to rate prose returns 8.5 for anything competent, then 8.7
after a rewrite because it can see the previous draft. Three rounds later you have a 9.2 and a draft
nobody would read. An eval that always passes is a compliance ritual with a number attached.

These are known problems with known names. Judge models exhibit verbosity bias, position bias,
leniency bias, and self-preference bias, which is the tendency to rate their own output higher.
Practitioners on r/LocalLLaMA have been blunt about the core one: language models are bad at
assigning scores in meaningful numerical intervals.

## Fixing the grader

**A decoy in round zero.** The panel scores two drafts: the author's, and a deliberately degraded
copy. Same topic, same length, specifics stripped, main point buried. The panel is never told either
version exists. If the real draft does not beat the decoy by 2.5 points, the loop halts, because a
panel that cannot tell good from bad cannot tell round three from round four. On this post the gap
was 3.77, so the scores below are usable.

**Blind scoring, enforced by isolation.** Each persona is a separate subagent that receives the
draft, its own persona file, and the survey. No round number, no previous scores, no statement of
what I was going for. One agent scoring six personas in one context anchors all six on whatever it
said first.

**Reverse-keyed items.** One survey question is phrased negatively. A rater who scores the positive
items high and agrees with the negative one is pattern-filling rather than reading, and that round
gets thrown out. Survey researchers have used this for decades.

**Evidence obligations.** Any score of 9 or 10 needs a verbatim quote from the draft. Any score of 7
or below needs one specific fix. "Add more detail" is rejected.

**A drift audit.** When the loop passes, it re-scores the original draft blind with a fresh panel.
If the original now scores a point higher than it did in round zero, the graders drifted and the
pass does not count. That is the difference between the content improving and the graders getting
nicer, and both look identical on a trajectory chart.

## Floors, not averages

Four conditions, all required: weighted mean at or above 9.0, every persona at or above 8.5, no
single question below 8.0, and the "would you take the next step" question at or above 9.0.

Each floor catches something an average hides. One persona who hated it gets averaged away by five
who liked it. One dimension everybody failed disappears into nineteen they passed. Content readers
admire but would not act on scores beautifully and achieves nothing.

## What it found in this post

Round zero, seven personas, twenty items each:

| | Score |
|---|---|
| Weighted mean | 7.28 |
| Lowest persona (skeptical UX researcher) | 6.85 |
| Cost and effort question | 4.55 |
| Credibility | 4.62 |
| Action intent | 4.78 |

Three findings, six of seven personas each:

**I had left a TODO note in the draft** reminding myself to add real numbers later. It sat two
sections below a sentence quoting test results. The skeptic connected them: the piece asserted a
result across an unstated number of runs, then admitted at the bottom that none had happened. That
one comment took credibility to 4.62.

**No cost figure anywhere.** Every persona asked the same question in nearly the same words. Answer,
from this run: one round zero costs about **722,000 tokens across 13 scoring subagents and runs in
about two minutes** of wall clock, because the personas run in parallel. A writer runs it. Setup is
one-time and needs someone comfortable with a terminal.

**The objection I prepared for was the wrong one.** I built a survey item around the synthetic-users
argument, expecting the researcher to attack the premise. It scored 7.14. Her actual doubt came in
at 5.47: *does this instrument return the same answer twice.* Test-retest reliability. I had not
measured it, the post had not mentioned it, and she was right that it is the first question anyone
should ask of a scoring instrument.

## What I still have not proven

Three things, named because an unstated limit is worse than a known one.

**Repeatability.** I now report the spread between two identical scoring runs, and treat any
round-to-round gain smaller than that spread as noise. Round zero of this post predates that check.

**Human agreement.** The decoy proves the panel separates a good draft from a sabotaged one. It does
not prove the panel agrees with human readers or can rank two competent drafts. The real check is a
golden set: ten drafts two humans have already ranked, scored blind, reported as rank correlation. I
have not run it.

**Absolute scoring.** Pairwise comparison against a fixed reference is more reliable than a 1 to 10
scale, and most people who build judge pipelines end up there. I chose absolute anyway, because a
per-question floor is the thing that catches "admired but not acted on" and pairwise gives you one
number with no dimensions in it. That is a real tradeoff and I may have chosen wrong.

## Running it

The skill is at [github.com/razkaplan/content-evals](https://github.com/razkaplan/content-evals).
Drop it in `~/.claude/skills/`, point it at a draft, and give it one sentence describing what you
want the reader to do. You get back a scorecard, per-question means, and every persona's specific
complaint with the quote that triggered it.

Both scripts run standalone if you only want the linter and the scorer:

```bash
python3 scripts/slopcheck.py draft.md
python3 scripts/score.py content-review --round 0
```

Thresholds live in a config file frozen before the first round, and lowering one to reach a pass
voids the run. That rule matters more than it sounds like it should. The failure mode of every
self-grading system is the grader quietly moving the line, and the only defense is putting the line
somewhere the grader cannot reach.
