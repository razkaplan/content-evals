---
title: "The Decoy Check: A Twenty-Minute Test for Feedback You Can Trust"
date: "2026-07-28"
category: "GTM-as-Code"
readTime: "6 min read"
summary: "Before acting on a review, find out whether the reviewer can tell a good draft from a bad one. Psychometrics has had the test for fifty years. Content teams have never run it."
description: "A calibration check for content review, human or AI. Write a deliberately worse version, score both blind, and require a gap. What it proves, what it does not, and what it caught on a real draft."
---

*Before acting on a review, find out whether the reviewer can tell a good draft from a bad one. Psychometrics has had the test for fifty years. Content teams have never run it.*

A grade from an uncalibrated reviewer carries no information.

That is true of the colleague who says every draft looks good. It is equally true of a language model asked to score prose, which returns 8.5 for anything competent and 8.7 after a revision because it can see the previous version.

Psychometrics solved this a long time ago, under two names: the manipulation check and known-groups validity. Before trusting an instrument, demonstrate that it separates two groups already known to differ. Clinical research runs it as standard practice. Content review almost never does.

The test takes about twenty minutes and requires no tooling.

## The recipe

1. Take the draft that matters. Call it A.
2. Build **B**: a deliberately worse copy of A. Same topic, same length, same structure. Strip the specific numbers and names, generalize every concrete claim, move the main point to the final third, and open with a paragraph of throat-clearing. Keep it plausible. An obvious strawman proves nothing.
3. Distribute A and B **separately**. No reviewer sees both. No reviewer is told that two versions exist.
4. Ask each reviewer to score on the same fixed questions, 1 to 10.
5. Compare the averages. **A should beat B by at least 2.5 points.**

A smaller gap means the reviewer cannot reliably separate a good draft from a degraded one. Nothing they say about the next revision carries signal. The reviewer is the thing to fix, not the draft.

That single condition is the entire decoy check. A scored review loop built around it benefits from four more, each catching something an average conceals:

| Condition | Catches |
|---|---|
| Weighted mean above the threshold | overall quality |
| Every reviewer above their floor | one reader who hated it, averaged away by five who liked it |
| No single question below its floor | one dimension everybody failed, hidden among nineteen they passed |
| "Would you take your next step" above its floor | writing that is admired and never acted on |

## Running it without any tooling

The human version takes an afternoon. Writing B takes fifteen minutes, since every writer already knows precisely how to make their own work worse. Send A to two colleagues and B to two others, with identical questions and an identical scale. Collect four numbers.

The result resolves one of two ways. Either the reviewers discriminate, in which case their notes on A are worth acting on. Or they do not, in which case months of revisions have been chasing noise. Both answers justify the afternoon.

With a model in the loop the same test runs in about two minutes, because both versions can be scored in parallel. Isolation matters more than speed. Each grader must see exactly one version with no knowledge that another exists. A single grader shown both will simply prefer whichever it read first.

## Why 2.5

The threshold is a floor on discrimination, not a measure of quality. Set it too low and a coin-flipping reviewer passes. Set it too high and merely strict reviewers get rejected.

Two and a half points on a ten-point scale is roughly a quarter of the range, which separates noticing a difference from noticing and caring. A more principled route is to run one pair through five reviewers and take three times the standard deviation of their disagreement. On the run described below that came to 0.05, which would put the floor far below 2.5. The stricter number stayed.

Keep the degraded copy afterwards. It becomes a fixed reference point, and re-scoring it later reveals whether the reviewers have drifted, which is the failure mode that is invisible from the inside.

## Which biases this actually handles

Judge models carry a dozen documented biases. The decoy check touches four, and only one cleanly.

| Bias | Status |
|---|---|
| Leniency | **Controlled.** A lenient grader scores the decoy high and fails the check. That is the entire purpose. |
| Position | **Mitigated by isolation.** Each grader sees one version, so there is no A/B order to prefer. |
| Verbosity | **Untouched.** Cap length separately, or revisions buy points by growing longer. |
| Self-preference | **Open.** When a model grades prose that a model helped write, isolation cannot help. The graders are not independent of the writer. |

The panel described below ran as seven separate calls in seven separate contexts, not one call emitting seven voices. Six of seven reviewers raising the same objection means six independent agreements.

## What it does not prove

A passing check shows the reviewer separates a good draft from a sabotaged one. That is a low bar. It is not the same as agreeing with real readers, and not the same as ranking two competent drafts against each other.

The stronger version, not yet run: take ten drafts that two humans have already ranked, score them blind, and report the rank correlation. Until that exists, a passing decoy check licenses exactly one claim, that the grader is not returning noise. Anyone describing an AI reviewer as calibrated on this evidence alone is overclaiming.

## What it caught

The check ran against the launch post for a content review tool, with a panel of six weighted reader personas plus a non-target control. The gap came out at 4.42, so the panel discriminated and its complaints were worth reading.

The draft carried a leftover TODO note, a reminder to add real numbers later, sitting two sections below a sentence that quoted test results. Six of seven reviewers connected the two and read the whole piece as asserting results that did not exist. Credibility scored 4.62 out of 10. Without the check that draft ships.

The prepared objection turned out to be the wrong one. The panel's researcher persona was expected to attack the premise that simulated readers mean anything. That scored 7.14. Her actual doubt arrived at 5.47: *does this instrument return the same answer twice.* It had not been measured. It is now.

One revision made things worse. A round that fixed the two loudest complaints raised both of those scores, while clarity, effort and credibility each fell about half a point, because the fixes arrived as 83 extra words. An uncalibrated process records that round as progress.

## Where this fits

The decoy check is one control inside a longer loop: reader personas built from real audience language, a frozen survey, blind scoring, and a gate that cannot be argued with because it is code. That loop is open source, along with every scorecard from the runs above, including the ones where it failed its own bar.

Adopting the loop is a project. Stealing the decoy check takes twenty minutes, a text editor, and two colleagues, and it works on anything that gets reviewed: a draft, a design, a pull request, a strategy memo.

Write the bad version. Find out whether anyone notices.
