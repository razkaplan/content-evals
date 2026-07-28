# Persona design, grounding, and validation

A persona's only job is to produce **objections the author did not anticipate**. A persona that
produces generic praise is worse than useless: it burns a round and inflates the average. Every
rule here exists to force specificity.

## Why 6 plus 1, and not 12

Simulated personas correlate far more than real readers do. Past roughly 8, additional personas
mostly restate objections already surfaced, so cost rises and new failure modes do not. Six covers
the distinct failure modes that matter (does not understand it, does not believe it, does not care,
cannot approve it, will not finish it, already knows it) and leaves budget for 5 rounds rather than
2. The 7th, the control, is not a reader you are writing for; it exists to detect vagueness.

If the audience is genuinely two disconnected markets, run two panels of 6 and report two
scorecards. Do not stretch one panel across both: the weighted average will hide that you failed
one of them.

## Mandatory coverage matrix

All six slots must be filled. The archetype slot is the only one drawn freely from research.

| Slot | Detects | Must have |
|---|---|---|
| Skeptic | unsupported claims, hype, missing evidence | a specific prior bad experience with this category |
| Novice | jargon, assumed context, unexplained why | a named thing they do not yet know |
| Expert practitioner | oversimplification, things that are wrong, "I knew this already" | a strong existing opinion the content might contradict |
| Economic buyer | no business case, no cost or risk framing | a budget or approval they control, and what they answer to |
| Time-poor skimmer | buried lede, weak structure, no scannability | a realistic time budget in seconds and a device |
| Highest-volume archetype | the modal real reader from research | 3 verbatim quotes from `research.md` |

Weights reflect the real audience mix, not importance. They sum to 1.0. If the economic buyer is 5%
of readers but decides everything, keep the weight at 0.05 and raise it in the notes: distorting
the weight corrupts every comparison across rounds.

## Grounding: where personas come from

Invented-from-priors personas produce polite, symmetric, forgettable feedback. Grounded ones produce
the sentence that actually fixes the draft. Before writing personas, collect in `research.md`:

1. **Recurring objections.** Community threads, review sites, competitor comment sections, support
   and Q&A forums. What do they complain about unprompted.
2. **Vocabulary.** The words they use, and the vendor words they visibly resent.
3. **Prior beliefs.** What they already hold true that the content must either use or overturn.
4. **Bounce triggers.** What makes them close the tab in the first 10 seconds.
5. **Approval path.** Who signs off, and what that person needs to see.

Every line carries a source URL.

**Grounding rule:** each persona quotes 3 verbatim lines from `research.md` with URLs. A persona
that cannot is marked `grounded: false` and appears in the scorecard as unvalidated. Its scores
still count, but a pass carried by ungrounded personas is reported as low confidence.

## Collecting the research: Bright Data CLI

Use the `bdata` CLI (aliased `brightdata`) for all audience research. Search-engine snippets give
you topics; what personas need is the unfiltered comment text, which is what the pipelines return.
Check `bdata budget` if a long run is planned, and if the CLI is missing:
`npm i -g @brightdata/cli && bdata login`.

Save every raw response under `content-review/research/raw/` so quotes stay traceable to a URL.

**Step 1, map the conversation.** `discover` ranks by intent rather than keyword, which is what you
want when you are looking for complaints rather than documentation.

```bash
bdata discover "<audience> complaints about <problem area>" \
  --intent "first-person accounts of what frustrates them and what they tried" \
  --num-results 25 --include-content --pretty -o research/raw/discover-pain.json
```

Run it three or four times with different intents: what they tried and abandoned, how they justify
budget, what they think of the incumbent, what vocabulary they use.

**Step 2, pull the raw voice.** Comment threads are the highest-yield source for verbatim quotes,
because people are arguing with each other rather than performing for a vendor.

```bash
bdata pipelines reddit_posts "https://www.reddit.com/r/<subreddit>/comments/<id>/" --pretty \
  -o research/raw/reddit-<id>.json
bdata pipelines youtube_comments "https://www.youtube.com/watch?v=<id>" --pretty \
  -o research/raw/yt-<id>.json
bdata pipelines linkedin_posts "<post-url>" --pretty -o research/raw/li-<slug>.json
bdata pipelines x_posts "<post-url>" --pretty -o research/raw/x-<id>.json
```

`bdata pipelines list` shows every available type. Also useful: `instagram_comments`,
`tiktok_comments`, `linkedin_company_profile`.

**Step 3, calibrate role and seniority.** Job posts describe the role as the market actually defines
it, which beats guessing at titles and reporting lines.

```bash
bdata pipelines linkedin_job_listings "<linkedin-jobs-search-url>" --pretty \
  -o research/raw/jobs.json
bdata pipelines linkedin_people_search "<people-search-url>" --pretty \
  -o research/raw/people.json
```

Use these for the `role`, `seniority`, and `decides` fields. Never scrape a named private individual
to build a persona: personas are composites of public, aggregate language, not profiles of real
people.

**Step 4, read specific pages.** For a review site, a competitor page, a docs page, or a forum thread
without a dedicated pipeline:

```bash
bdata scrape "<url>" -o research/raw/<slug>.md
bdata search "<audience> <product category> review site:g2.com" --pretty
```

**Step 5, distill.** Turn the raw files into `research.md`: recurring objections ranked by frequency,
a vocabulary list, prior beliefs, bounce triggers, and the approval path. Every entry carries the
quote and the URL it came from. If an objection appears in only one source, mark it `n=1` and do not
let it become a persona's defining trait.

For anything about Bright Data's own positioning, products, or competitors, query the
`bright-data-kb` MCP first, then use the CLI for outside-in audience language.

## Schema

Structured header for aggregation, narrative body for role-play quality. Both are required: the
header alone yields flat, interchangeable personas, and the narrative alone drifts between rounds
so the scores stop being comparable.

```yaml
id: skeptic-platform-lead          # stable, kebab-case, never changes mid-loop
slot: skeptic                       # one of the six, or "control"
weight: 0.20                        # 0 for the control; scored weights sum to 1.0
grounded: true

role: Platform engineering lead, 60-person Series B fintech
seniority: senior IC with budget influence, no final sign-off
context: evaluated three vendors in this category last year, one rollout failed
reads_on: laptop, between meetings
time_budget_seconds: 90
skepticism: high                    # low | medium | high
prior_beliefs:
  - "most vendors in this space fail at scale and hide it in the docs"
  - "the pricing page never reflects the real bill"
jobs_to_be_done:
  - "decide in under two minutes whether this is worth a deeper look"
bounce_triggers:
  - "a claim with a number and no source"
  - "the word seamless"
vocabulary: ["backpressure", "p99", "egress cost", "vendor lock-in"]
decides: recommends to the VP, does not sign
next_step: forwards it to the VP with a recommendation to trial it
evidence:
  - quote: "we got burned when the rate limits turned out to be per-account not per-key"
    source: https://example.com/thread/123
```

Then 150 to 250 words of narrative in first person: what they were doing right before they opened
this, what they are afraid of, what would make them share it, what makes them stop reading. Concrete
and particular. No demographics for their own sake.

## The tension matrix

The coverage matrix deliberately seats readers with opposing needs: the expert wants more mechanism,
the skimmer wants less of everything. That is what makes the panel useful and what makes a single
hard floor across all six impossible at a fixed length. Surface it before scoring.

Write one line per persona: **what does this reader want more of?**

| Persona | Wants more | Wants less |
|---|---|---|
| expert | mechanism, tradeoffs, numbers | framing, definitions |
| skimmer | the point, up front | everything else |
| novice | concepts explained, terms defined | jargon, assumed context |
| buyer | cost, operator, decision | mechanism |

Any pair whose "more" is another's "less" is a tension. Under a length ceiling it is zero-sum, and
rewriting will trade one against the other round after round without converging. Observed on a real
run: five of twenty items swung up and then back down across three rounds while the panel mean
drifted down, with a measured noise floor of 0.05, so the swings were real.

Resolve it before round 0 by widening the budget, splitting the artifact into pieces with their own
panels, or tiering the panel. Do not resolve it by rewriting.

## The control persona

Someone plausibly adjacent but explicitly **not** in the target audience: wrong function, wrong
company stage, wrong problem. Weight 0, never in the average.

Purpose: discriminant validity. If a non-target reader scores the content as highly as your target
readers, the content is not resonating, it is being agreeable. Content that is sharply right for one
audience is noticeably less right for another. The check is in `scoring-protocol.md`: the control
mean should sit at least 1.5 below the weighted target mean.

## Persona stability across rounds

Persona files are written once and frozen with the instrument. Do not "improve" a persona because it
scored the draft harshly: that is fitting the audience to the content. If a persona is genuinely
wrong (bad research, mis-specified slot), fix it and restart the loop at round 0, and say so.

## Validation checklist

Before round 0, confirm every item:

- [ ] All six slots filled, plus a control
- [ ] Weights sum to 1.0, control at 0
- [ ] Every persona has 3 sourced quotes, or is marked `grounded: false`
- [ ] At least two personas can disagree with each other about the same passage
- [ ] No persona is a restatement of another (if two produce the same objections in round 0, merge
      them and add a distinct slot)
- [ ] Each persona has a concrete reason to stop reading
- [ ] Each persona has a `next_step`, and a perfect version of this content could plausibly earn it
      a 9 on C12. If not, the persona or the goal is wrong, and the gate is unreachable by
      arithmetic rather than by quality
- [ ] The user has seen the panel and had a chance to correct it
