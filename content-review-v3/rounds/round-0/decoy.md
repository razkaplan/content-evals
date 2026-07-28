# On calibrating the people and systems that review your work

Reviewing written work is one of those activities that almost every organization does and very few
organizations do particularly well. We ask colleagues for feedback, we receive it, and we act on it,
usually without ever stopping to ask whether the feedback itself is any good. This seems worth
examining more closely than it usually is.

I have been thinking about this problem for some time now, and I wanted to share a technique that I
have found useful in my own work over the past year.

## Some context on the problem

The underlying difficulty is that quality assessment is subjective. Different reviewers bring
different standards, different levels of attention, and different amounts of context to the same
piece of work. Two people can read the same draft and come away with genuinely opposite impressions,
and neither of them is necessarily wrong.

This becomes more acute when the reviewer is an automated system rather than a person. Language
models in particular have a tendency to produce assessments that cluster in a fairly narrow band
regardless of the actual quality of what they are looking at. This is a well-documented phenomenon
and it has meaningful implications for anyone who wants to rely on that kind of assessment as part
of their process.

Traditional approaches to the problem have generally involved things like style guides, editorial
standards, and structured review checklists. These all help to some degree. But they address
consistency of criteria rather than consistency of judgment, which is a different thing, and
arguably the more important one.

## The general approach

The technique I want to describe involves creating a second version of whatever you are having
reviewed. This second version is intentionally made to be of lower quality than the original, though
it should still be reasonably plausible as a piece of work in its own right.

You then have your reviewers assess both versions, taking care to ensure that no individual reviewer
sees both, and that nobody is aware that more than one version is in circulation. This part matters
quite a bit, because a reviewer who knows they are being tested will behave differently from one who
does not.

Once you have the assessments back, you compare them. If the original scores meaningfully higher
than the degraded version, that tells you your reviewers are capable of distinguishing quality, and
you can have some confidence in what they say about the original. If the two versions score
similarly, that is useful information of a different kind, and it suggests you may want to reconsider
how much weight you place on that feedback going forward.

The degree of separation you should look for depends somewhat on your context and on the scale you
are using. The important thing is that there should be a clear and consistent difference rather than
a marginal one.

## Why this is worth doing

There are several reasons why an exercise like this tends to be valuable, even though it does require
some upfront investment of effort.

The first is confidence. Once you know your review process discriminates, you can act on its output
without second-guessing yourself, which removes a meaningful source of friction from the work.

The second is that it surfaces problems you would not otherwise see. Reviewers who are not really
engaging with the material tend to produce feedback that sounds reasonable but does not actually
correspond to anything in the document. This is very difficult to detect through ordinary means.

The third is that it gives you a fixed reference point over time. Standards drift, both for
individuals and for automated systems, and having something stable to compare against is genuinely
useful for noticing when that has happened.

There is also a broader benefit around organizational culture. Teams that examine their own processes
critically tend to improve them, and this is a relatively low-cost way of introducing that habit.

## Things to keep in mind

It is worth being realistic about what this does and does not establish. Demonstrating that reviewers
can tell the difference between a good piece of work and a deliberately weakened one is a fairly
modest claim. It does not establish that their judgment aligns with the judgment of your actual
audience, and it does not establish that they can make finer distinctions between two pieces of work
that are both reasonably good.

Stronger forms of validation exist and would be worth pursuing if the stakes were high enough.
Comparing reviewer assessments against known-good rankings would be one such approach. I have not
done that work myself, so I would encourage anyone relying heavily on this to think carefully about
what level of confidence is actually warranted.

The quality of the degraded version also matters more than you might expect. If it is too obviously
bad, the exercise proves very little, since almost anyone would catch it. Getting that calibration
right takes a bit of practice.

## In practice

I have applied this technique to my own writing over the past year, in the context of a broader
system I built for assessing content quality more systematically. The results were informative, and
in several cases they surfaced issues in drafts that I would otherwise have published without a
second thought.

The broader system is available as an open source project for anyone who wants to look at it in more
detail, along with documentation covering how the various pieces fit together.

If you regularly find yourself uncertain about whether the feedback you are receiving is worth
acting on, this is a reasonably straightforward way of finding out. It does not require any special
tooling, and the investment is modest relative to what you learn.

I would be interested to hear from anyone who tries it.
