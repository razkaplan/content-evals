# Evals for content

AI engineers stopped arguing about whether a model output was good sometime around 2024. They wrote
a rubric, graded against it, and put a number on it. Content teams never made that move. We still
ship on the loudest opinion in the review thread.

So I built the content version, for the things a marketing team ships: blog posts, landing pages,
launch emails, docs. Then I ran this post through it. The first draft scored **7.28 out of 10** and
failed all four pass conditions. Most of what you are reading exists because of what it caught, and
every scorecard is in the repo.

## What it is

A Claude Code skill, so it needs a terminal. You give it a draft and one sentence naming what you
want the reader to do. It researches your audience, builds six weighted reader personas plus a
control, writes a 20-question survey, has each persona score the draft blind in its own isolated
context, then rewrites from the complaints and scores again.

To pass, all four must hold: weighted mean at or above 9.0, every persona at or above 8.5, no single
question below 8.0, and the "would you take the next step" question at or above 9.0. Each floor
catches something an average hides: one persona who hated it, one dimension everybody failed.
Scoring and the gate are Python, so they cannot be argued out of a verdict.

## What it does not do

Simulated readers are not readers. Nielsen Norman Group has it right: synthetic users are useful for
desk research and hypothesis generation, not for final decisions. A
[systematic review of 182 papers](https://www.reddit.com/r/userexperience/comments/1s9uwaw/synthetic_participants_do_not_work_systematic/)
reached the same conclusion. This predicts nothing about conversion.

What it does is catch, in minutes, the failure modes a real review cycle catches in a week. It
replaces the first review round, where three colleagues tell you contradictory things. It does not
replace talking to customers.

## Why the obvious version fails

Generate personas, ask each to rate the draft 1 to 10, rewrite until the average clears 9. That
takes ten minutes to build and does not work. A model asked to rate prose returns 8.5 for anything
competent, then 8.7 after a rewrite because it sees the previous draft. An eval that always passes
is a compliance ritual with a number attached. These failures have names: position bias,
leniency bias, verbosity bias, and self-preference bias, the tendency to rate your own output
higher.

## Fixing the grader

**A decoy in round zero** is the control on leniency. The panel scores two drafts: the author's, and
a deliberately degraded copy with the specifics stripped and the point buried. It is never told
either exists. If the real draft does not beat the decoy by 2.5 points the loop halts, because a
panel that cannot tell good from bad cannot tell round three from round four. Here the gap was
3.77.

**Blind scoring by isolated subagents** is the control on anchoring. Each persona gets the draft,
its persona file, and the survey. No round number, no previous scores, no statement of intent.

**A frozen word ceiling** is the control on verbosity. A rewrite cannot buy points by getting
longer.

**Evidence obligations.** Any 9 or 10 needs a verbatim quote from the draft. Any 7 or below needs a
specific fix. "Add more detail" is rejected.

**Self-preference has no control here.** Claude writes the rewrite and Claude grades it. Isolation
cannot fix that: the graders are not independent of the writer.

## What it found in this post

All figures are n of 1: one document, graded by the instrument described here.

| Round | Weighted mean | What changed |
|---|---|---|
| 0 | 7.28 | original draft |
| 1 | 8.01 | added real numbers, moved the limits up front |
| 2 | 7.94 | mapped the biases, added costs, and got 83 words longer |
| 3 | 8.02 | cut the words back, showed a real scorecard, fixed the install |

Round 2 is instructive. The two items the panel complained loudest about both jumped, the
bias question by 1.69 and the cost question by 0.69. Clarity, effort, and credibility all fell and
the mean went backwards. That rewrite bought coverage with length, the exact failure the word
ceiling exists to prevent and did not.

Three findings from the panel itself:

**I had left a TODO note in the draft** reminding myself to add real numbers later, two sections
below a sentence quoting test results. Six of seven personas connected them and read it as asserting
results that did not exist. Credibility scored 4.62.

**The objection I prepared for was the wrong one.** I built a survey item around the synthetic-users
argument, expecting the researcher to attack the premise. It scored 7.14. Her real doubt, at 5.47:
*does this instrument return the same answer twice.*

**The panel forced the self-preference paragraph above.** Six personas said I named the bias and
walked past it. One persona's raw output looks like this:

```json
{"q": "C4", "score": 4,
 "fix": "Report n and variance for the 'in testing' claim. It asserts a modal result
         across an unstated number of runs, then the TODO admits none happened."}
```

Full scorecards and every complaint are in
[content-review/rounds/](https://github.com/razkaplan/content-evals/tree/main/content-review/rounds).

## Where this post landed, and the bug it found

It never cleared 9.0. After round 3 the loop hit its plateau rule, two rounds gaining less than
0.3, and stopped.

The reason is the most useful thing the run produced. The binding constraint was always action
intent, which I had written as one concrete action: *would you install this and run it on your own
draft.* Three of the six personas cannot answer that highly however good the writing is. The head of
content approves work rather than running tools, the ML engineer does not own marketing drafts, and
the UX researcher is defending a research budget against this exact category of product.

Those three hold 48% of the panel weight. With the other three at 10, the ceiling on that question
is about 8.1 against a floor of 9.0. **The gate was unreachable by arithmetic before a word
was written.** Four rounds and roughly 2 million tokens to find that.

The skill now reads each persona's own next step instead of one universal action, and checks before
freezing the survey that a perfect draft could earn a 9 from every persona. That check catches this
at round zero, for free.

I did rerun it, from round zero, with a fresh decoy and a repeatability pass. Action intent went from
5.81 to 8.15 on this same draft and the panel mean from 8.02 to 8.19, which is the fix working. It
still did not reach 9.0. Two further rewrites scored 8.12 and 8.01, and the item detail shows why:
fixes trade against each other. Adding a control for position bias, which six of six readers
demanded, cost clarity and effort in the same round. Five of twenty items swung up and down across
rounds while the mean drifted down, and since two independent runs of one draft differ by only 0.05,
those swings are real rather than noise.

So the loop stopped and kept the best version, which is this one at 8.19. It ships below its own gate
with every scorecard attached. A system that graded its own launch post as a pass would have told you
nothing.

## What one run costs

One scoring round is about **410,000 tokens across six subagents and roughly two minutes** of wall
clock, since the personas run in parallel. Round zero costs about 722,000 because it scores the
decoy too. It runs inside Claude Code, so for most people this comes out of a subscription rather
than a metered API bill.

A writer runs it: two commands, and the scorecard lands next to the draft. If you approve rather
than run, pilot it on a draft that already cleared review and see whether it finds what your
reviewers found.

## What I have not proven

**Repeatability.** Test-retest is unmeasured. The protocol is cheap: score one draft twice with
fresh subagents and treat any gain smaller than the spread as noise.

**Human agreement.** The decoy shows the panel separates good from sabotaged, not that it agrees
with human readers. That needs a golden set: ten drafts two humans have ranked, scored blind,
reported as rank correlation.

**Absolute scoring.** Pairwise comparison against a fixed reference is more reliable than a 1 to 10
scale. I chose absolute because a per-question floor is what catches "admired but not acted on", and
pairwise gives one number with no dimensions in it. I may have chosen wrong.

## Running it

```bash
git clone https://github.com/razkaplan/content-evals
cp -R content-evals/skill ~/.claude/skills/content-review-loop
```

The linter and scorer also run standalone:

```bash
python3 skill/scripts/slopcheck.py draft.md
python3 skill/scripts/score.py content-review --round 0
```

The failure mode of every self-grading system is the grader quietly moving the line. The defense is
putting the line where the grader cannot reach it.
