# The decoy check: how to find out whether your reviewer can actually tell

You cannot trust a grade from a reviewer you have never calibrated. That is true of the colleague
who says every draft looks good, and it is true of a language model asked to score prose, which
returns 8.5 for anything competent and 8.7 after a rewrite because it can see the previous version.

There is a cheap test for this, borrowed from how you would validate any instrument. It takes about
twenty minutes, needs no tooling, and it is the single most useful thing I built this year.

## The recipe

1. Take the draft you actually care about. Call it A.
2. Make **B**: a deliberately worse copy of A. Same topic, same length, same structure. Strip the
   specific numbers and names, generalize every concrete claim, move the main point to the last
   third, and add a paragraph of throat-clearing at the front. Keep it plausible. An obvious
   strawman proves nothing.
3. Give A and B to your reviewers **separately**. No reviewer sees both. No reviewer is told that
   two versions exist.
4. Ask each to score it on the same fixed set of questions, 1 to 10.
5. Compare the averages. **A should beat B by at least 2.5 points.**

If the gap is smaller than that, stop. Your reviewer cannot reliably tell a good draft from a
degraded one, so nothing they tell you about your next revision means anything. Fix the reviewer
before you fix the draft.

## Doing it without any tooling

The version above works with humans and takes an afternoon. Write B yourself, it takes fifteen
minutes and you already know exactly how to make your own writing worse. Send A to two colleagues
and B to two others, with the same three questions and the same 1-to-10 scale. Collect four numbers.

You will learn one of two things. Either your reviewers discriminate, in which case their notes on A
are worth acting on. Or they do not, in which case you have been rewriting to feedback that was
noise, possibly for years. Both answers are worth an afternoon.

With a model in the loop it takes two minutes instead, because you can score both versions in
parallel. The isolation matters more than the speed: each grader must see exactly one version, with
no idea the other exists. A single grader shown both will just prefer whichever came first.

## Why 2.5, and what the number is doing

The threshold is a floor on discrimination, not a measure of quality. Set it too low and a
coin-flipping reviewer passes. Set it too high and you reject reviewers who are merely strict.

Two and a half points on a 10-point scale is roughly a quarter of the range, which in practice
separates "noticed the difference" from "noticed and cared". I picked it by degrading drafts until
the difference was one a careful reader would name unprompted, then reading off the gap. If you want
a principled number rather than a calibrated guess, run the same pair through five reviewers and use
three times the standard deviation of their disagreement. Mine came out at 0.05 across two identical
runs, which would put the floor far lower than 2.5. I kept the stricter number.

Then keep the degraded copy. It is a fixed reference point, and re-scoring it later tells you
whether your reviewers have drifted, which is the failure mode you will never notice from the
inside.

## What it does not prove

It shows your reviewer can separate a good draft from a sabotaged one. That is a low bar, cleared
easily, and it is not the same as agreeing with real readers or ranking two competent drafts against
each other.

The stronger version, which I have not run: take ten drafts two humans have already ranked, score
them blind, and report the rank correlation. Until then a passing decoy check licenses one claim
only, that the grader is not returning noise. Anyone who tells you their AI reviewer is calibrated,
and means only this, is overclaiming.

## What it caught for me

I ran it on the launch post for the review tool I had just built. The gap came out at 4.42, so the
panel was discriminating and its complaints were worth reading. They included these.

I had left a TODO note in the draft reminding myself to add real numbers later, sitting two sections
below a sentence that quoted test results. Six of seven reviewers connected them and read the whole
piece as asserting results that did not exist. Credibility scored 4.62 out of 10. I would have
shipped it.

Then the objection I had prepared for turned out to be the wrong one. I expected the researcher on
the panel to attack the premise that simulated readers mean anything. That scored 7.14. Her real
doubt came in at 5.47: *does this instrument return the same answer twice.* I had not measured it.
Now I do.

And a rewrite made things worse. One round fixed the two loudest complaints, both scores jumped, and
clarity, effort and credibility each fell about half a point, because the fixes arrived as 83 extra
words. Without a calibrated panel I would have recorded that round as progress.

## Where this came from

The decoy check is one control inside a longer loop: reader personas built from real audience
language, a fixed survey, blind scoring, and a gate the grader cannot argue with. That loop is open
source at [github.com/razkaplan/content-evals](https://github.com/razkaplan/content-evals), along
with every scorecard from the runs above, including the ones where it failed its own bar.

But the loop is the part you would have to adopt. The decoy check is the part you can steal in the
next twenty minutes, with a text editor and two colleagues, and it works on anything that gets
reviewed: a draft, a design, a pull request, a strategy memo.

Write the bad version. Find out whether anyone notices.
