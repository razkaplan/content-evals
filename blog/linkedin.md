# LinkedIn post draft

<!-- Post as-is or trim. No hashtag spam, no emoji. Link in the first comment if you want reach. -->

AI engineers stopped arguing about whether a model output was good sometime around 2024. They wrote
a rubric, built a graded set, and put a number on it.

Content teams never made that move. We still ship on the loudest opinion in the review thread.

So I built evals for content. A Claude skill that grades a draft the way an eval harness grades a
model output: a locked rubric, a blind panel of reader personas, and a threshold with floors.

The naive version takes ten minutes to write and does not work. Generate personas, ask each to rate
the draft 1 to 10, rewrite until the average clears 9. Every step has a hole in it. A model asked to
rate prose returns 8.5 for anything competent, and 8.7 after a rewrite because it can see the
previous draft. Three rounds later you have a 9.2 and a draft nobody would read.

An eval that always passes is not an eval.

Most of the build went into making the grader trustworthy:

- Round 0 scores the real draft alongside a deliberately degraded copy. If the panel cannot tell
  them apart by 2.5 points, the run halts. A panel that cannot spot a bad draft cannot spot progress
  either.
- Each persona is scored by an isolated subagent. No round number, no prior scores, no author intent.
- One survey item is phrased negatively. A rater who agrees with a claim and its negation is
  pattern-filling, and that round gets thrown out.
- Any score of 9 needs a verbatim quote from the draft. Any score of 7 or below needs a specific fix.
- When it finally passes, it re-scores the original draft blind. If the original scores higher than
  it did in round 0, the graders drifted and the pass does not count.

The gate is four conditions, not one average. Weighted mean above 9, every persona above 8.5, every
question above 8, and "would you take the next step" above 9. In testing the most common failure was
a draft at 9.19 overall that failed action intent at 8.45. Useful failure. The writing was fine and
the ask was not landing, which needs a different fix from "write better".

Personas come from real audience language pulled with the Bright Data CLI, not from imagination.
Each carries three quotes with source URLs. Invented personas give polite, symmetric feedback.
Grounded ones give you the sentence that fixes the draft.

Open source, MIT, works standalone if you only want the linter and the scorer.

[link]
