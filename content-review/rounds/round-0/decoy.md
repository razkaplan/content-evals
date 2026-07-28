# Evals for content

Content quality is one of the most persistent challenges facing modern marketing teams. Everyone
agrees that good content matters, but very few teams have a reliable way of knowing whether a
particular draft is any good before it goes out the door. Most organizations rely on a review
process built around opinions, and opinions vary.

I have been thinking about this problem for a while now, and I want to share some thoughts on a
different approach that I have been exploring recently.

## Some background

Over the past few years, the field of artificial intelligence has developed increasingly
sophisticated methods for measuring the quality of model outputs. These methods are generally
referred to as evaluations, or evals for short. The basic idea is that instead of relying on
intuition, you define what good looks like ahead of time and then measure against that definition.

This has become standard practice in AI engineering. It has not become standard practice in content
marketing, which is interesting when you consider how similar the underlying problem is. In both
cases you have an output whose quality is difficult to assess objectively, and in both cases the
stakes of getting it wrong are meaningful.

Content teams have tried various approaches over the years. Style guides help. Editorial standards
help. Peer review helps. But none of these really solve the core problem, which is that quality
assessment remains fundamentally subjective and therefore inconsistent from reviewer to reviewer and
from week to week.

## The approach

What I have built is a system that applies evaluation thinking to written content. The way it works
is that you provide a draft along with some information about who you are writing for and what you
want them to do. The system then generates a set of reader personas that represent your audience,
and each of those personas evaluates the draft against a structured set of criteria.

The personas are designed to reflect different segments of your readership. Some are more skeptical,
some are less familiar with the subject matter, some are pressed for time. This diversity is
important because different readers fail to engage with content for different reasons, and a review
process that only captures one perspective will miss a lot.

Each persona answers a series of questions about the draft and provides a rating. Those ratings are
then aggregated into an overall assessment. If the assessment falls below a certain level, the draft
is revised based on the feedback and the process repeats. This continues until the draft meets the
standard or until it becomes clear that further revision is not helping.

## Why this works

There are several reasons why this approach produces better results than a conventional review
process.

The first is consistency. Because the criteria are defined in advance and applied the same way every
time, you get comparable results across drafts and across revisions. This is genuinely valuable when
you are trying to understand whether your content is improving over time.

The second is coverage. A single reviewer, no matter how skilled, brings one perspective. A panel of
personas brings several, and the differences between them are often where the most useful feedback
lives.

The third is speed. A conventional review cycle can take days or weeks depending on how many
stakeholders are involved and how quickly they respond. This runs much faster than that, which means
you can iterate more and ship sooner.

There is also something to be said for the psychological benefit of having a number. Writers are
often uncertain about their own work, and a structured assessment provides a reference point that
pure intuition does not.

## Some things worth keeping in mind

Of course, no system is perfect, and it is important to be realistic about what this can and cannot
do. Simulated readers are not the same as real readers, and anyone using an approach like this
should understand that distinction clearly.

The assessments should be treated as one useful input among several rather than as a definitive
verdict. Real audience feedback, analytics data, and the judgment of experienced editors all
continue to matter. What this provides is a fast, structured signal early in the process, at a point
where making changes is still relatively easy.

It is also worth noting that the quality of the output depends significantly on the quality of the
inputs. If the personas do not reflect your actual audience, the feedback will not be as useful. Time
invested in getting that part right pays off considerably.

## Getting started

The system is available as an open source project and can be set up fairly quickly. There is
documentation covering the setup process and the various configuration options that are available.

If you write content regularly and you have ever found yourself uncertain about whether a draft was
ready to publish, this is worth a look. The underlying idea, which is that content quality can be
measured rather than merely debated, seems to me like one of the more useful things to come out of
the intersection of AI engineering and marketing practice.

I would be interested to hear from anyone who tries it, particularly if your experience differs from
mine.
