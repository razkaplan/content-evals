# Audience research: "Evals for content"

Collected 2026-07-28 via `bdata discover` (3 intent queries), `bdata pipelines reddit_posts`, and
`bdata scrape`. Raw responses in `research/raw/`.

## Recurring objections, ranked by frequency and authority

### 1. Simulated readers do not substitute for real research (very high, authoritative)

The single most established objection, and the one with institutional weight behind it.

- "Synthetic users cannot replace the depth and empathy gained from studying and speaking with real
  people." Nielsen Norman Group, https://www.nngroup.com/articles/synthetic-users/
- "Product teams should avoid using AI as a litmus test for ideas and should instead seek feedback
  from real users to have confidence that solutions warrant investment." NNG, same source.
- "Synthetic users are useful for desk research and generating hypotheses, but not for final
  decision-making." NNG, same source.
- "Synthetic Participants Do Not Work (Systematic Literature Review of 182 Research Papers)",
  r/userexperience,
  https://www.reddit.com/r/userexperience/comments/1s9uwaw/synthetic_participants_do_not_work_systematic/
- "Let's put this whole 'synthetic users' thing to rest." Erika Hall, LinkedIn,
  https://www.linkedin.com/posts/erikahall_lets-put-this-whole-synthetic-users-thing-activity-733317590986618470
- "The Synthetic Persona Fallacy: How AI-Generated Research Undermines UX Research", ACM
  Interactions, https://interactions.acm.org/blog/view/the-synthetic-persona-fallacy-how-ai-generated-research-undermines-ux-r

**Implication for the draft.** This audience arrives already holding a position. A piece that does
not name the objection early reads as either naive or evasive. The draft does concede it, but late,
in "What it does not do".

### 2. LLM judges cannot use a numeric scale reliably (high, practitioner)

- "LLMs as a judge models are bad at giving scores in relevant numerical intervals > most LLM as a
  judge evals are probably [flawed]", r/LocalLLaMA,
  https://www.reddit.com/r/LocalLLaMA/comments/19dl947/llms_as_a_judge_models_are_bad_at_giving_scores/
- "They overfit on simple formatting. A, B, C choices will tend to favor A. I wonder if avoiding
  symbols and numbers in the score rubrics would give better results. For example having a
  description of each grade, but not pairing it to a letter or number." (same thread)
- "We know that LLMs are generally bad at math... even single-token numerical representations often
  don't get the basic relationships like counting numbers." (same thread)
- "Human annotators do a bad job at this too, the boundaries are too vague... What I found works
  well is to create a benchmark set of outputs and ask the eval LLM to simply choose whether it
  prefers the benchmark output or the new one." (same thread)
- Counterweight, same thread: "LLM as judges are proven to work, even if not perfect, and have
  biases like length-bias, but human judges have as well."
- "This paper https://arxiv.org/abs/2401.10020 addresses this by having a five-star scale and
  telling the judge separate criteria for awarding each star." (same thread)

**Implication for the draft.** The most credible practitioner fix is **pairwise preference against a
benchmark**, not absolute 1-10 scoring. The decoy check is pairwise, but the loop's gate is
absolute. An ML engineer will notice this and the draft never addresses it.

### 3. Named judge biases the draft does not mention (high, specific)

From "12 Ways Your LLM Judge Is Lying to You", https://www.channel.tel/blog/llm-judge-12-biases :
verbosity bias, format bias, authority bias, position bias, score order bias, ID type bias,
**self-preference bias**, egocentric bias, bandwagon bias, rubric order bias, reference answer bias,
leniency and strictness bias.

**Implication for the draft.** **Self-preference bias is the sharpest gap.** A language model
grading language-model-assisted prose prefers its own style. The draft uses exactly this argument to
justify making slop a linter, then does not apply it to the panel itself. Expect an expert reader to
catch the inconsistency. Verbosity bias is a second gap: nothing in the loop stops the rewrite from
winning points by getting longer.

### 4. Content review today is stakeholder opinion management (medium)

- "How to deal with so many diff opinions and stakeholders?", r/ProductManagement,
  https://www.reddit.com/r/ProductManagement/comments/1aypb87/how_to_deal_with_so_many_diff_opinions_and/
- "Addressing Conflicting Feedback as a Content Marketer",
  https://stratcommunications.com/addressing-conflicting-feedback-as-a-content-marketer-the-ideal-review-process
- Recurring framing across sources: the pain is approval bottlenecks, conflicting feedback, and
  unclear roles, not the absence of a score.

**Implication for the draft.** The opening lands. But this audience's felt pain is "too many
opinions and no way to resolve them", and the draft never says whether a score resolves a
disagreement or adds a seventh opinion to the thread.

## Vocabulary

Used freely: eval, rubric, LLM-as-judge, calibration, drift, ground truth, annotator agreement,
pairwise, golden set, positional bias, inter-rater reliability, regression.
Content side: draft, review cycle, stakeholder, approval, brief, voice, ICP.

Resented: "synthetic users" (a red flag term to UX readers), "AI-powered", "revolutionize",
tool announcements framed as thought leadership.

## Prior beliefs

- Evals are normal engineering practice, and content people are behind on them.
- Any AI-generated persona is suspect until proven grounded.
- A number attached to subjective work is often theater, and the burden is on the author.
- LLM-as-judge works well enough for relative comparison, poorly for absolute scores.

## Bounce triggers

- Claiming a synthetic panel substitutes for real readers (immediate close for UX-adjacent readers)
- A methodology post with no numbers from a real run
- A tool launch disguised as a methodology piece
- Any unsourced percentage

## Approval path

Individual practitioners self-adopt. Team adoption is decided by a head of content or a marketing
lead, whose criteria are time per piece, who runs it, and whether it reduces review cycles.
