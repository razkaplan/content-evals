# Evals for content

> **What it is:** a Claude Code skill that scores a draft against a panel of reader personas.
> **Who runs it:** a writer, from a terminal. **What a round costs:** about two minutes and 410,000
> tokens. **What it will not tell you:** anything about conversion. Simulated readers are not
> readers. If you do not draft prose for readers who can close the tab, this is not for you.

AI engineers stopped arguing about whether a model output was good sometime around 2024. They wrote
a rubric, graded against it, and put a number on it. Content teams never made that move. We still
ship on the loudest opinion in the review thread.

So I built the content version, for prose a reader actually reads: blog posts, landing pages, launch
emails, docs. Then I ran this post through it. The first draft scored **7.28 out of 10** and failed
all four pass conditions. Most of what you are reading exists because of what it caught.

## What it is

You give it a draft and one sentence naming what you want the reader to do. It researches your
audience, builds six reader personas plus a control, writes a 20-question survey, has each persona
score the draft blind in its own isolated context, then rewrites from the complaints and scores
again.

Each persona carries a weight, its share of your real audience, and the panel score is the weighted
average of the six. To pass, all four must hold: weighted mean at or above 9.0, every persona at or
above 8.5, no single question below 8.0, and each persona's own next step at or above 9.0. Every
floor catches something an average hides: one reader who hated it, one dimension everybody failed.
Scoring and the gate are Python, so they cannot be argued out of a verdict.

## What it does not do

Simulated readers are not readers. Nielsen Norman Group has it right: synthetic users are useful for
desk research and hypothesis generation, [not for final
decisions](https://www.nngroup.com/articles/synthetic-users/). This predicts nothing about
conversion, and it is for prose only. Do not point it at a research readout or an interview guide.

What it does is catch, in minutes, the failure modes a real review cycle catches in a week. It
replaces the first review round, where three colleagues tell you contradictory things. It does not
replace talking to customers.

## Why the obvious version fails

Generate personas, ask each to rate the draft 1 to 10, rewrite until the average clears 9. That takes
ten minutes to build and does not work. A model asked to rate prose returns 8.5 for anything
competent, then 8.7 after a rewrite because it sees the previous draft. An eval that always passes is
a compliance ritual with a number attached. These failures have names: position bias, leniency bias,
verbosity bias, and self-preference bias, rating your own output higher.

## Fixing the grader

**A decoy in round zero** is the control on leniency. The panel scores two drafts: the author's, and
a deliberately degraded copy with the specifics stripped and the point buried. It is never told
either exists. If the real draft does not beat the decoy by 2.5 points the loop halts, because a
panel that cannot tell good from bad cannot tell round three from round four. Here the gap was 4.42.

**Blind scoring by isolated subagents** is the control on anchoring and on position bias. Each
persona gets the draft, its persona file, and the survey. No round number, no previous scores, no
statement of intent. No agent ever sees two drafts, so there is no A/B order to prefer, and the
question order is frozen with the survey so it cannot shift between rounds.

**A frozen word ceiling** is the control on verbosity. A rewrite cannot buy points by getting longer.

**Evidence obligations.** Any 9 or 10 needs a verbatim quote from the draft. Any 7 or below needs a
specific fix. "Add more detail" is rejected.

**A repeatability pass.** Two independent runs of the same draft came out 0.05 apart on the panel
mean. That is one pair, not a noise floor: establishing that needs five to ten runs and the
per-question spread, which I have not done. Treat small round-to-round gains as unproven.

**Self-preference has no control here.** Claude writes the rewrite and Claude grades it. Isolation
cannot fix that: the graders are not independent of the writer.

The decoy and the pre-flight check below are artifact-independent. The rest assumes prose.

## What one run costs

One scoring round is about **410,000 tokens across six subagents and roughly two minutes** of wall
clock, since the personas run in parallel. Round zero costs more: it also scores the decoy and a
repeat pass. It runs inside Claude Code, so for most people this comes out of a subscription rather
than a metered API bill.

A writer runs it, and it replaces the first review round rather than adding one. Back comes a
scorecard next to the draft: a score per question, and every persona's complaint with the quote that
triggered it. You stop arguing about whether the opening works and start reading that four of six
readers could not find the point.

## Running it

```bash
git clone https://github.com/razkaplan/content-evals
cp -R content-evals/skill ~/.claude/skills/content-review-loop
```

Then, in Claude Code: `review draft.md against my audience, goal is <what the reader should do>`.
The linter and scorer also run standalone, without Claude:

```bash
python3 skill/scripts/slopcheck.py draft.md
python3 skill/scripts/score.py content-review --round 0
```

## What it found in this post

All figures are n of 1: one document, graded by the instrument described here.

**I had left a TODO note in the draft** reminding myself to add real numbers later, two sections
below a sentence quoting test results. Six of seven personas connected them and read it as asserting
results that did not exist. Credibility scored 4.62.

**The objection I prepared for was the wrong one.** I built a survey item around the synthetic-users
argument, expecting the researcher to attack the premise. It scored 7.14. Her real doubt, at 5.47:
*does this instrument return the same answer twice.* That is why the repeatability pass exists.

**A rewrite made it worse.** One round fixed the two loudest complaints, both jumped, and clarity,
effort and credibility each fell about half a point because the fixes arrived as 83 extra words. The
loop now flags regressions against the best round.

## The bug it found in itself

The first run stalled at 8.02 and never cleared the bar. The reason was the survey, not the draft. I
had written the action-intent question as one universal action, *would you install this and run it,*
which three of the six personas cannot answer highly by definition. The head of content approves work
rather than running tools, the ML engineer does not own marketing drafts, and the UX researcher
holds that simulated readers should never stand in for real ones.

Their weights are 0.10, 0.20 and 0.18. Even scoring those three a generous 6 and the other three a
perfect 10, the ceiling is 0.48 × 6 plus 0.52 × 10, or 8.08, against a floor of 9.0. **It was
unreachable before a word was written.** Four rounds to find that.

The question now reads each persona's own next step: the buyer approves a pilot, the expert borrows a
mechanism, the skeptic stops objecting. It went from 5.81 to 8.15 on the same draft. A pre-flight
check now confirms a perfect draft could earn a 9 from every persona, catching this at round zero.

## What I have not proven

**Human agreement.** The decoy shows the panel separates good from sabotaged, not that it agrees with
human readers. That needs a golden set: ten drafts two humans have ranked, scored blind, reported as
rank correlation.

**Absolute scoring.** Pairwise comparison against a fixed reference is more reliable than a 1 to 10
scale. I chose absolute because a per-question floor is what catches "admired but not acted on", and
pairwise gives one number with no dimensions in it. I may have chosen wrong.

**That this makes writing better rather than committee-shaped.** Twenty items scored by six readers
could converge on the safe middle. The floors exist to stop that, by refusing to let a strong piece
with one weak dimension pass on its average. I have no evidence yet that they do.

Full scorecards and every complaint are in
[content-review/](https://github.com/razkaplan/content-evals/tree/main/content-review).

The failure mode of every self-grading system is the grader quietly moving the line. The defense is
putting the line where the grader cannot reach it.
