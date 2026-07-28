# Evals for content

AI engineers stopped arguing about whether a model output was good sometime around 2024. They wrote
a rubric, graded against it, and put a number on it. Content teams never made that move. We still
ship on the loudest opinion in the review thread.

So I built the content version, for the things a marketing team ships: blog posts, landing pages,
launch emails, docs. Then I ran this post through it. The first draft scored **7.28 out of 10** and
failed every one of its four pass conditions. Most of what you are reading exists because of what it
caught, and every scorecard is in the repo.

## What it is

A Claude Code skill, so it needs a terminal. You give it a draft and one sentence naming what you
want the reader to do. It researches your audience, builds six weighted reader personas plus a
control, writes a 20-question survey, has each persona score the draft blind in an isolated context,
then rewrites from the complaints and scores again.

To pass, all four must hold: weighted mean at or above 9.0, every persona at or above 8.5, no single
question below 8.0, and the "would you take the next step" question at or above 9.0. Each floor
catches something an average hides. One persona who hated it gets averaged away by five who liked
it. One dimension everybody failed disappears into nineteen they passed. Scoring and the gate are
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
competent, then 8.7 after a rewrite because it can see the previous draft. An eval that always
passes is a compliance ritual with a number attached.

These failures have names: position bias, leniency bias, verbosity bias, and self-preference bias,
the tendency to rate your own output higher.

## Fixing the grader

**A decoy in round zero** is the control on leniency. The panel scores two drafts: the author's, and
a deliberately degraded copy with the specifics stripped and the point buried. It is never told
either version exists. If the real draft does not beat the decoy by 2.5 points the loop halts,
because a panel that cannot tell good from bad cannot tell round three from round four. Here the gap
was 3.77.

**Blind scoring by isolated subagents** is the control on anchoring. Each persona gets the draft,
its own persona file, and the survey. No round number, no previous scores, no statement of intent.

**A frozen word ceiling** is the control on verbosity. A rewrite cannot buy points by getting
longer.

**Evidence obligations.** Any 9 or 10 needs a verbatim quote from the draft. Any 7 or below needs
one specific fix. "Add more detail" is rejected.

**Self-preference has no control here.** Claude writes the rewrite and Claude grades it. Isolation
cannot fix that, because the graders are not independent of the writer.

## What it found in this post

All figures are n of 1: one document, graded by the instrument described here.

| Round | Weighted mean | What changed |
|---|---|---|
| 0 | 7.28 | original draft |
| 1 | 8.01 | added real numbers, moved the limits up front |
| 2 | 7.94 | mapped the biases, added costs, and got 83 words longer |

Round 2 is the useful one. I fixed the two items the panel complained loudest about, and both jumped
(the bias question by 1.69, the cost question by 0.69). Clarity, effort, and credibility all fell,
and the weighted mean went backwards. The rewrite bought coverage with length, which is the exact
failure the word ceiling is supposed to prevent and did not.

Three findings from the panel itself:

**I had left a TODO note in the draft** reminding myself to add real numbers later, two sections
below a sentence quoting test results. Six of seven personas connected them and read it as a piece
asserting results that did not exist. Credibility scored 4.62.

**The objection I prepared for was the wrong one.** I built a survey item around the synthetic-users
argument, expecting the researcher to attack the premise. It scored 7.14. Her real doubt, at 5.47,
was *does this instrument return the same answer twice.*

**The panel forced the self-preference paragraph above.** Six personas independently said I named the
bias and walked past it.

Here is what one persona's output actually looks like:

```json
{"q": "C4", "score": 4,
 "fix": "Report n and variance for the 'in testing' claim. It asserts a modal result
         across an unstated number of runs, then the TODO admits none happened."}
```

Full scorecards, personas, and every complaint are in
[content-review/rounds/](https://github.com/razkaplan/content-evals/tree/main/content-review/rounds).

## Where this post landed

It has not cleared 9.0. The binding constraint is action intent, stuck near 6.3, and two of the six
personas have structural reasons never to install a marketing tool no matter how the piece is
written. The loop caps at five rounds and the thresholds are frozen in a config file, so lowering
the bar to reach a pass voids the run.

That leaves publishing below its own gate with the scorecards attached, which is the honest option
and also the argument. A system that graded its own launch post as a pass would have told you
nothing.

## What one run costs

One scoring round is about **410,000 tokens across six subagents and roughly two minutes** of wall
clock, since the personas run in parallel. Round zero costs about 722,000 because it scores the
decoy too. It runs inside Claude Code, so for most people this comes out of a subscription rather
than a metered API bill.

A writer runs it: two commands, and the scorecard lands as a markdown file next to the draft. If you
are approving rather than running, the pilot is one draft that already went through your normal
review, scored afterwards, to see whether it finds what your reviewers found.

## What I have not proven

**Repeatability.** Test-retest is unmeasured. The protocol is cheap: score one draft twice with
fresh subagents and report the spread, then treat any gain smaller than that spread as noise.

**Human agreement.** The decoy shows the panel separates good from sabotaged. It does not show the
panel agrees with human readers. That needs a golden set: ten drafts two humans have ranked, scored
blind, reported as rank correlation.

**Absolute scoring.** Pairwise comparison against a fixed reference is more reliable than a 1 to 10
scale. I chose absolute because a per-question floor is what catches "admired but not acted on", and
pairwise gives one number with no dimensions in it. I may have chosen wrong.

## Running it

```bash
git clone https://github.com/razkaplan/content-evals
cp -R content-evals/skill ~/.claude/skills/content-review-loop
```

Then point Claude at a draft. The linter and the scorer also run standalone:

```bash
python3 skill/scripts/slopcheck.py draft.md
python3 skill/scripts/score.py content-review --round 0
```

The failure mode of every self-grading system is the grader quietly moving the line. The only
defense is putting the line somewhere the grader cannot reach.
