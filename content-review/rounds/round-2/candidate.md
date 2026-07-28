# Evals for content

AI engineers stopped arguing about whether a model output was good sometime around 2024. They wrote
a rubric, graded against it, and put a number on it. Content teams never made that move. We still
ship on the loudest opinion in the review thread.

So I built the content version, for the things a marketing team actually ships: blog posts, landing
pages, launch emails, docs, one-pagers. Then I ran this post through it. The first draft scored
**7.28** and failed all four gate conditions. Most of what you are reading exists because of what it
caught, and every scorecard is in the repo.

## What it is

A Claude Code skill, so it needs a terminal. You give it a draft and one sentence naming what you
want the reader to do. It researches your audience, builds six weighted reader personas plus a
control, writes a 20-question survey, has each persona score the draft blind in an isolated context,
and rewrites from the complaints until the panel clears a threshold. Scoring and the gate are
Python, so they cannot be argued out of a verdict.

## What it does not do

Simulated readers are not readers. Nielsen Norman Group's position is the right one: synthetic users
are useful for desk research and hypothesis generation, not for final decisions. A
[systematic review of 182 papers](https://www.reddit.com/r/userexperience/comments/1s9uwaw/synthetic_participants_do_not_work_systematic/)
reached the same conclusion. This predicts nothing about conversion.

What it does is catch, in minutes, the failure modes a real review cycle catches in a week. It
replaces the first review round, the one where three colleagues tell you contradictory things. It
does not replace talking to customers.

## Why the obvious version fails

Generate personas, ask each to rate the draft 1 to 10, rewrite until the average clears 9. That
takes ten minutes to build and does not work. A model asked to rate prose returns 8.5 for anything
competent, then 8.7 after a rewrite because it can see the previous draft. Three rounds later you
have a 9.2 and a draft nobody would read. An eval that always passes is a compliance ritual with a
number attached.

These failures have names. Judge models exhibit position bias, leniency bias, verbosity bias, and
self-preference bias, the tendency to rate their own output higher. Practitioners on r/LocalLLaMA
have been blunt about the root problem: language models are bad at assigning scores in meaningful
numerical intervals.

## Fixing the grader

Each control below answers a specific failure, and one important bias gets no control at all.

**A decoy in round zero.** The panel scores two drafts: the author's, and a deliberately degraded
copy. Same topic, same length, specifics stripped, main point buried. The panel is never told either
version exists. If the real draft does not beat the decoy by 2.5 points the loop halts, because a
panel that cannot tell good from bad cannot tell round three from round four. On this post the gap
was 3.77. This is also the control on leniency bias: a lenient panel scores the decoy high and fails
the check.

**Blind scoring, enforced by isolation.** Each persona is a separate subagent that receives the
draft, its own persona file, and the survey. No round number, no previous scores, no statement of
what I was going for. That is the control on position and anchoring effects, because there is no
first score for a second score to anchor on.

**Reverse-keyed items.** One survey question is phrased negatively. A rater who scores the positive
items high and agrees with the negative one is pattern-filling rather than reading, and that round
gets thrown out.

**Evidence obligations.** Any score of 9 or 10 needs a verbatim quote from the draft. Any score of 7
or below needs one specific fix. "Add more detail" is rejected.

**A word ceiling, frozen with the config.** That is the control on verbosity bias. A rewrite cannot
buy points by getting longer, because exceeding the ceiling is a hard constraint the rewriter is not
allowed to trade against.

**A drift audit.** When the loop passes, it re-scores the original draft blind with a fresh panel.
If the original now scores higher than it did in round zero, the graders drifted and the pass does
not count.

**Self-preference bias has no control here.** Claude writes the rewrite and Claude grades it. That is
the one bias isolation cannot fix, because the models are not independent. See the last section.

## Floors, not averages

Four conditions, all required: weighted mean at or above 9.0, every persona at or above 8.5, no
single question below 8.0, and the "would you take the next step" question at or above 9.0.

Each floor catches something an average hides. One persona who hated it gets averaged away by five
who liked it. One dimension everybody failed disappears into nineteen they passed. Content readers
admire but would not act on scores beautifully and achieves nothing.

## What it found in this post

All figures below are n of 1: one document, graded by the instrument described here.

| | Round 0 | Round 1 |
|---|---|---|
| Weighted mean | 7.28 | 8.01 |
| Lowest persona | 6.85 | 7.65 |
| Action intent | 4.78 | 6.46 |

**I had left a TODO note in the draft** reminding myself to add real numbers later. It sat two
sections below a sentence quoting test results. The skeptic connected them: the piece asserted a
result across an unstated number of runs, then admitted at the bottom that none had happened. Six of
seven personas raised it. Credibility scored 4.62.

**The objection I prepared for was the wrong one.** I built a survey item around the synthetic-users
argument, expecting the researcher to attack the premise. It scored 7.14. Her real doubt came in at
5.47: *does this instrument return the same answer twice.* Test-retest reliability, which I had not
measured.

**Round 1 caught the self-preference hole above.** Six personas independently pointed out that I
named the bias and then walked past it. The paragraph admitting it exists is there because the panel
would not let it go.

Raw scorecards and every persona's full complaint list are in
[`content-review/rounds/`](https://github.com/razkaplan/content-evals/tree/main/content-review/rounds).

## What one run costs

One scoring round is about **410,000 tokens across six subagents and roughly two minutes** of wall
clock, since the personas run in parallel. Round zero costs about 722,000 because it scores the
decoy too. Multiply by the number of rounds. It runs inside Claude Code, so for most people this
comes out of a subscription rather than a metered API bill.

A writer operates it. Setup is a git clone and a copy into `~/.claude/skills/`, about five minutes
if you already have Claude Code. If you are approving rather than running, the pilot is one draft
that already went through your normal review, scored afterwards, to see whether it finds what your
reviewers found.

## What I still have not proven

**Self-preference.** The same model family writes and grades. Isolation does not fix this and I have
no measurement of how much it inflates scores. The honest read is that every number here is a
comparison between drafts, not an absolute quality claim.

**Human agreement.** The decoy proves the panel separates a good draft from a sabotaged one. It does
not prove the panel agrees with human readers or can rank two competent drafts. The real check is a
golden set: ten drafts two humans have already ranked, scored blind, reported as rank correlation.

**Absolute scoring.** Pairwise comparison against a fixed reference is more reliable than a 1 to 10
scale, and most people who build judge pipelines end up there. I chose absolute anyway, because a
per-question floor is what catches "admired but not acted on" and pairwise gives you one number with
no dimensions in it. That is a real tradeoff and I may have chosen wrong.

## Running it

The skill is at [github.com/razkaplan/content-evals](https://github.com/razkaplan/content-evals).

```bash
python3 scripts/slopcheck.py draft.md
python3 scripts/score.py content-review --round 0
```

Thresholds live in a config frozen before the first round, and lowering one to reach a pass voids
the run. The failure mode of every self-grading system is the grader quietly moving the line, and
the only defense is putting the line somewhere the grader cannot reach.
