# Evals for content

Content quality has always been one of the more difficult things for marketing teams to get right.
Everyone agrees that good content matters a great deal, but very few organizations have a reliable
way of knowing whether a particular draft is any good before it goes out the door. Most teams end up
relying on a review process built largely around opinions, and opinions vary quite a lot from person
to person and from week to week.

I have been thinking about this problem for a while, and I wanted to share some thoughts on an
approach I have been exploring.

## Some background on evaluation

Over the past several years, the field of artificial intelligence has developed increasingly
sophisticated methods for measuring the quality of model outputs. These methods are generally
referred to as evaluations, or evals. The basic idea is that rather than relying on intuition, you
define what good looks like ahead of time and then measure against that definition in a consistent
way.

This has become fairly standard practice in AI engineering circles. It has not become standard
practice in content marketing, which is interesting when you consider how similar the underlying
problem really is. In both cases you have an output whose quality is genuinely difficult to assess
in an objective manner, and in both cases the consequences of getting it wrong can be significant
for the organization.

Content teams have tried a number of approaches over the years. Style guides help somewhat.
Editorial standards help. Peer review helps. But none of these really addresses the core problem,
which is that quality assessment remains fundamentally subjective and therefore inconsistent from
one reviewer to the next.

## The approach I built

What I have put together is a system that applies evaluation thinking to written content. The way it
works is that you provide a draft along with some information about who you are writing for and what
you would like them to do after reading. The system then generates a set of reader personas that
represent your audience, and each of those personas evaluates the draft against a structured set of
criteria.

The personas are designed to reflect different segments of your readership. Some of them are more
skeptical than others, some are less familiar with the subject matter, and some are pressed for
time. This diversity matters because different readers fail to engage with content for different
reasons, and a review process that only captures one perspective is going to miss quite a lot of
what is actually happening.

Each persona answers a series of questions about the draft and provides a numerical rating. Those
ratings are then aggregated into an overall assessment of the piece. If the assessment falls below a
certain level, the draft gets revised based on the feedback that came back, and the process repeats.
This continues until the draft meets the standard, or until it becomes reasonably clear that further
revision is not going to help much.

There are also several mechanisms in place to make sure the scoring itself is trustworthy, since
that turns out to be an important consideration when you are asking a language model to assess
quality. The system includes various checks designed to catch situations where the ratings are not
reflecting genuine differences in quality.

## Why this produces better results

There are several reasons why an approach like this tends to produce better outcomes than a
conventional review process.

The first is consistency. Because the criteria are defined in advance and applied in the same way
every time, you end up with results that are comparable across different drafts and across
successive revisions of the same draft. This turns out to be genuinely valuable when you are trying
to understand whether your content is improving over time or simply changing.

The second is coverage. A single reviewer, no matter how skilled and experienced they might be,
brings one perspective to the work. A panel of personas brings several perspectives, and the
differences between them are often where the most useful feedback ends up living.

The third is speed. A conventional review cycle can take days or even weeks depending on how many
stakeholders are involved and how quickly each of them responds. This approach runs considerably
faster than that, which means you can iterate more times and ship sooner than you otherwise would.

There is also something to be said for the psychological benefit of having a number attached to the
work. Writers are frequently uncertain about their own drafts, and a structured assessment provides
a reference point that pure intuition simply does not offer.

## Things worth keeping in mind

Of course, no system is perfect, and it is important to be realistic about what this can and cannot
do for you. Simulated readers are not the same thing as real readers, and anyone using an approach
like this should understand that distinction clearly before they start relying on the output.

The assessments are best treated as one useful input among several rather than as any kind of
definitive verdict on the work. Real audience feedback, analytics data, and the judgment of
experienced editors all continue to matter a great deal. What this provides is a fast, structured
signal early in the process, at a point where making changes is still relatively easy and
inexpensive.

It is also worth noting that the quality of the output depends significantly on the quality of the
inputs you provide. If the personas do not accurately reflect your actual audience, the feedback you
get back will not be as useful as it could be. Time invested in getting that part right tends to pay
off considerably down the line.

There are some open questions as well. Measuring how reliable the instrument is over repeated runs
is something that would be worth doing. Comparing the results against human judgment on the same
material would also be informative. These are the kinds of things that would strengthen confidence
in the approach over time.

## Getting started

The system is available as an open source project and can be set up fairly quickly by anyone who is
comfortable with the basic tooling. There is documentation covering the setup process along with the
various configuration options that are available for people who want to adjust how it behaves.

If you write content on a regular basis, and you have ever found yourself genuinely uncertain about
whether a draft was ready to publish, this is probably worth a look. The underlying idea, which is
that content quality can be measured in some systematic way rather than merely debated around a
table, seems to me like one of the more useful things to come out of the intersection between AI
engineering practice and marketing work.

I would be quite interested to hear from anyone who decides to try it out, particularly if their
experience turns out to differ from my own in some meaningful way.
