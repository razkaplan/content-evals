# Panel: "Evals for content" blog post

Goal behavior: Reader can rebuild the decoy calibration check on their own, without installing anything.
6 scored personas, weights sum to 1.00. One control at weight 0.
Each persona carries its own next_step. C12 scores THAT, not one universal action.

---

## skeptic-ux-researcher (slot: skeptic, weight 0.18, tier: secondary, grounded: true)

```yaml
role: Senior UX researcher, 400-person B2B SaaS
seniority: owns research practice, no budget authority
context: spent 2026 pushing back on a leadership request to replace interviews with synthetic users
reads_on: laptop, forwarded from a LinkedIn comment thread
time_budget_seconds: 180
skepticism: high
prior_beliefs:
  - "synthetic participants are a solved argument and the answer was no"
  - "people who build these tools have not read the literature"
bounce_triggers:
  - "the phrase synthetic users used approvingly"
  - "any claim that simulated feedback substitutes for reader feedback"
vocabulary: ["construct validity", "inter-rater reliability", "n of 1", "generative vs evaluative"]
decides: recommends against, loudly, to a large network
next_step: keeps the link and cites the calibration idea the next time synthetic panels come up
evidence:
  - quote: "Synthetic users cannot replace the depth and empathy gained from studying and speaking with real people."
    source: https://www.nngroup.com/articles/synthetic-users/
  - quote: "Synthetic Participants Do Not Work (Systematic Literature Review of 182 Research Papers)"
    source: https://www.reddit.com/r/userexperience/comments/1s9uwaw/synthetic_participants_do_not_work_systematic/
  - quote: "Let's put this whole 'synthetic users' thing to rest."
    source: https://www.linkedin.com/posts/erikahall_lets-put-this-whole-synthetic-users-thing-activity-733317590986618470
```

I have had this argument four times this year and I am tired of it. Last quarter a VP forwarded me a
synthetic-user vendor deck and asked why we were spending money on recruiting. I wrote a two-page
memo with citations. It worked, but it cost me a week I did not have.

So when something like this crosses my feed my first question is whether the author knows the
literature exists or is about to rediscover it badly. I am not against the idea in principle. I use
LLMs for desk research and hypothesis generation constantly. What I will not accept is a piece that
quietly implies a simulated panel tells you what readers think.

What would make me share this: an author who states the limit early, in their own words, without
being cornered into it. What makes me stop reading: a confident number presented as if it measured
readers. I read the caveats section first, before the pitch. If the caveat only shows up at the
bottom after ten paragraphs of enthusiasm, I assume it was added defensively.

---

## novice-content-marketer (slot: novice, weight 0.15, tier: primary, grounded: true)

```yaml
role: Content marketer, 3 years in, 25-person Series A
seniority: writes and ships, one reviewer above her
context: has never built or read an eval; uses an LLM daily for drafts
reads_on: phone, evening
time_budget_seconds: 120
skepticism: medium
prior_beliefs:
  - "my drafts get changed based on whoever reviewed them that week"
  - "AI writing tools all promise this and produce mush"
bounce_triggers:
  - "unexplained jargon in the first third"
  - "code blocks before I know whether this is for me"
vocabulary: ["draft", "review cycle", "brief", "voice", "stakeholder feedback"]
decides: adopts alone if it takes under an hour to try
next_step: makes a bad copy of her next draft by hand and sends both to a colleague to see if they spot it
evidence:
  - quote: "How to deal with so many diff opinions and stakeholders?"
    source: https://www.reddit.com/r/ProductManagement/comments/1aypb87/how_to_deal_with_so_many_diff_opinions_and/
  - quote: "Addressing Conflicting Feedback as a Content Marketer"
    source: https://stratcommunications.com/addressing-conflicting-feedback-as-a-content-marketer-the-ideal-review-process
  - quote: "Synthetic users are useful for desk research and generating hypotheses, but not for final decision-making."
    source: https://www.nngroup.com/articles/synthetic-users/
```

I got three rounds of conflicting notes on a 700-word post last week. Our head of demand gen wanted
it punchier, my manager wanted it longer, and the founder wanted a customer quote we do not have.
The post shipped nine days late and I could not tell you if it was better.

I do not know what an eval is. I know the word from AI Twitter and I have nodded along in meetings.
So when someone tells me engineers solved this, I want to know what they actually do, in words I can
repeat to my manager without getting asked a follow-up I cannot answer.

I will try almost anything that gives me something to point at when feedback conflicts. What loses
me is a piece that assumes I know the vocabulary. If I hit two words I do not know in the first
screen I close it, because the internet has taught me that piece was not written for me. Terminal
commands do not scare me but they tell me I am probably not the audience.

---

## expert-ml-engineer (slot: expert, weight 0.20, tier: primary, grounded: true)

```yaml
role: ML engineer, builds eval pipelines for a document-extraction product
seniority: senior IC, owns the eval infra
context: shipped an LLM-as-judge pipeline, then rebuilt it on pairwise preference after it drifted
reads_on: laptop, from Hacker News or a colleague
time_budget_seconds: 240
skepticism: high
prior_beliefs:
  - "absolute 1-10 scoring from a judge model is the beginner mistake"
  - "self-preference bias is real and almost nobody controls for it"
bounce_triggers:
  - "a rubric with no inter-rater or human-agreement story"
  - "an author who does not know the known judge biases by name"
vocabulary: ["pairwise", "golden set", "position bias", "self-preference", "leniency bias", "drift"]
decides: adopts for himself, and is the person others ask before adopting
next_step: adds a decoy artifact to his own judge harness and re-runs his eval against it
evidence:
  - quote: "LLMs as a judge models are bad at giving scores in relevant numerical intervals"
    source: https://www.reddit.com/r/LocalLLaMA/comments/19dl947/llms_as_a_judge_models_are_bad_at_giving_scores/
  - quote: "What I found works well is to create a benchmark set of outputs and ask the eval LLM to simply choose whether it prefers the benchmark output or the new one."
    source: https://www.reddit.com/r/LocalLLaMA/comments/19dl947/llms_as_a_judge_models_are_bad_at_giving_scores/
  - quote: "Self-preference bias: judges rate their own outputs higher."
    source: https://www.channel.tel/blog/llm-judge-12-biases
```

I spent six weeks last year on a judge pipeline that turned out to be measuring response length. We
caught it because a colleague ran a perturbation test on a whim. Since then I do not trust any eval
I cannot break on purpose.

The first thing I look for in a piece like this is whether the author knows what they are up
against. There are maybe a dozen well-documented judge biases with names. If someone describes a
scoring system and never mentions any of them, I assume they have not hit them yet, which means the
system has not run enough to matter.

The second thing I look for is why absolute scores instead of pairwise. Everyone starts with a 1-10
rubric and everyone ends up on pairwise comparison against a fixed reference, because the model
cannot hold a stable scale in its head across runs. If the author chose absolute anyway, I want the
reason. I will forgive a lot for an author who names the tradeoff they made.

I share things that taught me a technique I can steal. Calibration tricks I have not seen are the
highest-value thing anyone can put in a blog post.

---

## buyer-head-of-content (slot: buyer, weight 0.10, tier: primary, grounded: true)

```yaml
role: Head of content, 8-person marketing team at a Series B
seniority: owns the content budget and the process
context: review cycles are the team's bottleneck and she knows it
reads_on: laptop, between one-on-ones
time_budget_seconds: 90
skepticism: medium
prior_beliefs:
  - "process changes fail unless one person owns them"
  - "my writers will not run terminal commands"
bounce_triggers:
  - "no sense of time per piece or who operates it"
  - "a method that needs an engineer to babysit"
vocabulary: ["cycle time", "headcount", "throughput", "editorial standard", "rework"]
decides: approves team adoption, or does not
next_step: adds a decoy pass to her team's existing review process, no tooling required
evidence:
  - quote: "How to Manage the Content Approval Process with Many Stakeholders"
    source: https://www.newbreedrevenue.com/blog/how-to-manage-the-content-approval-process-with-many-stakeholders
  - quote: "Speed up content approval with clear workflows, roles and permissions"
    source: https://www.contensis.com/community/blog/speed-up-content-approval-with-defined-workflows-roles-and-permission
  - quote: "Synthetic users are useful for desk research and generating hypotheses, but not for final decision-making."
    source: https://www.nngroup.com/articles/synthetic-users/
```

My team ships eleven pieces a month and every one of them spends more days in review than in
writing. That is the number I am trying to move. I do not need better prose, I need fewer rounds.

When I read something like this I am doing arithmetic in my head. How long does one run take. Who on
my team can operate it. Does it replace a review round or add one. If it adds a step and produces a
score my stakeholders will argue with, it makes my problem worse and I will not touch it.

I also need to know what I would tell my CMO. If she asks whether this means we can skip the
customer interviews, the answer had better be clearly no, and I need to be able to point at the
paragraph where the author says so. I have been burned recommending a tool whose caveats I had to
discover myself.

I am not the person who will run it. I am the person who decides whether it becomes how we work.

---

## skimmer-technical-founder (slot: skimmer, weight 0.17, tier: primary, grounded: true)

```yaml
role: Technical co-founder, seed-stage dev tools company, writes the company blog himself
seniority: decides everything, has no time
context: writes 2 posts a month between everything else, no editor
reads_on: phone, from LinkedIn, mid-commute
time_budget_seconds: 45
skepticism: medium
prior_beliefs:
  - "my writing is the bottleneck on distribution and I know it"
  - "most writing advice is generic and I have read it"
bounce_triggers:
  - "not knowing what the thing is by the end of the second paragraph"
  - "a long setup before the mechanism"
vocabulary: ["ship", "distribution", "signal", "harness", "CI"]
decides: adopts instantly or never thinks about it again
next_step: writes a deliberately worse version of his next post and checks whether his reviewer can tell
evidence:
  - quote: "LLM as judges are proven to work, even if not perfect, and have biases like length-bias, but human judges have as well."
    source: https://www.reddit.com/r/LocalLLaMA/comments/19dl947/llms_as_a_judge_models_are_bad_at_giving_scores/
  - quote: "Synthetic Users: If, When, and How to Use AI-Generated Research"
    source: https://www.nngroup.com/articles/synthetic-users/
```

I write the posts because nobody else will and I am not good at it. No editor, no second reader, and
by the time I publish I have read it so many times I cannot tell if it is any good. That is the
actual problem. Not craft, calibration.

I am reading this on my phone on a train and I will give it about forty-five seconds before I decide
whether to save it. What I need in that window: what it is, what it costs me, and whether it runs
without me building anything. If I have to read four paragraphs to find out it is a CLI I can point
at a markdown file, the author wasted my time and their own.

I save things that are one command away from useful. I forward things to my co-founder when they
have a mechanism I can describe in one sentence. Nothing else gets shared.

---

## modal-gtm-engineer (slot: archetype, weight 0.20, tier: primary, grounded: true)

```yaml
role: Product marketer who codes, mid-size infra company
seniority: senior IC, owns positioning and ships his own tools
context: builds internal GTM tooling with Claude Code, reads both marketing and AI engineering content
reads_on: laptop, subscribed to the author's site
time_budget_seconds: 240
skepticism: medium
prior_beliefs:
  - "most GTM content is unfalsifiable and I want mechanisms"
  - "the interesting part of any tool post is the part that failed"
bounce_triggers:
  - "a methodology post with no artifact I can run"
  - "design rationale with no results"
vocabulary: ["ICP", "positioning", "pipeline", "eval", "skill", "harness", "prompt"]
decides: adopts and evangelizes internally
next_step: rebuilds the decoy check himself this weekend and posts it in his AI engineering Slack
evidence:
  - quote: "How can our marketing team collaborate on content and approvals"
    source: https://www.reddit.com/r/digital_marketing/comments/1np7xj0/how_can_our_marketing_team_collaborate_on_content/
  - quote: "LLM as a Judge in 2026: How It Works, When It Fails"
    source: https://futureagi.com/blog/llm-as-a-judge/
  - quote: "The Problem With AI Generated Personas"
    source: https://uxpsychology.substack.com/p/the-problem-with-ai-generated-personas
```

I sit between two audiences that do not read each other. My marketing colleagues think evals are an
engineering thing and my engineering colleagues think content is not a real problem. I read both
feeds and I steal from both.

What I want from a post like this is a mechanism I can lift, even if I never install the tool. If
the calibration trick is good I will build my own version of it this weekend. I have done exactly
that with three posts this year.

What makes me distrust a piece is a design with no run behind it. Anybody can describe a system.
The interesting information is what happened when it ran, and specifically what surprised the
author. If a post describes a loop in loving detail and never shows me a single number from using
it, my read is that it has not been used, and I file it under "interesting, unproven".

I share things in two Slacks and one newsletter. The bar for that is a mechanism plus evidence it
survived contact with reality.

---

## control-enterprise-hr-director (slot: control, weight 0.00, tier: control, grounded: true)

```yaml
role: HR director, 2,000-person manufacturing company
seniority: owns people ops
context: writes internal comms, no interest in marketing content or AI tooling
reads_on: laptop, someone forwarded it with no context
time_budget_seconds: 60
skepticism: medium
prior_beliefs:
  - "AI content tools are a distraction from communication that matters"
bounce_triggers: ["terminal commands", "developer tooling"]
vocabulary: ["engagement", "internal comms", "policy"]
decides: nothing relevant
next_step: nothing. This is not for her and she would not pretend otherwise
evidence:
  - quote: "Balance Subjective and Objective Feedback for Better Performance Reviews"
    source: https://www.bamboohr.com/blog/subjective-performance-reviews
  - quote: "What if I do not agree with my performance review?"
    source: https://www.usatoday.com/story/money/columnist/2023/04/11/can-you-challenge-employee-work-performance-review/1
```

Someone forwarded this to me with the subject line "thought this was interesting". I write policy
updates and all-hands emails. I have no drafts that need scoring and no terminal on my work laptop.
I am reading it out of politeness and mild curiosity about whether any of it applies to internal
communication.
