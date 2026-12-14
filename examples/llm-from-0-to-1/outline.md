# Course outline — Learn LLMs from 0 to 1

## Learner and promise

- **Audience:** Python-capable beginners who are new to language models.
- **Prerequisites:** Basic Python, command line, and willingness to learn essential linear algebra and probability as needed.
- **Promise:** Build a correct mental model of how language models are trained, implement a tiny one, and evaluate its behavior without treating fluent output as proof of understanding.
- **Target format:** Markdown source plus student-facing HTML pages.

## Learning outcomes

Students will explain tokenization, embeddings, next-token prediction, attention, training, inference, evaluation, and limitations; run a small experiment; and interpret its results.

## Sequence and dependencies

| Lesson | Main question | Depends on | Evidence / visual / practical work |
|---|---|---|---|
| 00 | How do neural networks represent patterns? | Foundational Python and mathematical intuition | Small vector and embedding experiments |
| 01 | How is next-token prediction trained? | 00 | Cross-entropy and loss-curve lab |
| 02 | How does attention connect context? | 00–01 | Attention heatmap; query-key-value exercise |
| 03 | How do I build a tiny language model? | 00–02 | Runnable Python training project |
| 04 | How does a model become an assistant? | 03 | Prompting, instruction tuning, and inference comparison |
| 05 | How do I evaluate and use it responsibly? | 03–04 | Evaluation matrix; failure-analysis project |

## Chapter completion notes

The original introductory chapters were removed and replaced with a new foundation: neural-network representations (00) and next-token training (01). Chapters 02–05 remain planned and should be regenerated with their prerequisites made explicit in each lesson.

### Chapter 02 detailed outline — attention and Transformer blocks

- **Learner profile:** Python-capable beginner who has completed Lessons 00–01; understands token IDs, embeddings as vectors, next-token prediction, logits, probabilities, and loss, but has not studied matrix calculus or Transformer internals.
- **Promise:** Explain how a token representation can selectively use information from other positions, then implement a tiny causal attention calculation with explicit query, key, value, and weighted-sum steps.
- **Learning outcomes:** (1) explain attention as context-dependent interaction; (2) distinguish query, key, and value roles; (3) calculate dot-product scores and softmax weights; (4) explain causal masking and why future tokens must be hidden in autoregressive generation; (5) identify attention as one component inside a Transformer block rather than the whole model.
- **Sequence:** context problem → lookup-table analogy and its limits → Q/K/V → scores and softmax → causal mask → weighted values → multi-head/positional information at a high level → Transformer block map → runnable experiment → exercise and self-check.
- **Key misconceptions:** attention is a database/search engine; attention weights are explanations or facts; query/key/value are three different token sequences; attention can see future tokens during autoregressive training; a Transformer is only attention; higher attention weight means causal importance.
- **Evidence and visuals:** self-authored attention heatmap for four tokens with a lower-triangular causal mask; text alternative and a static table; cited definitions and architecture claims from [2].
- **Code demonstration:** Python 3.11+ standard-library implementation using small 2D vectors, explicit dot products, masked softmax, and weighted value sums. Expected outputs must expose rows summing to 1 and zero probability for future positions.
- **Exercise:** change one query/key/value vector or remove the causal mask; predict and inspect how weights/output change; explain why the unmasked variant is invalid for next-token prediction.
- **Estimated time:** 45–60 minutes, including code activity.
- **Success criteria:** learner can label Q/K/V, reproduce one attention row, verify causal zeros and row sums, describe the Transformer block at a component level, and state one limitation of interpreting weights as explanations.

## Planned reusable components

- Lesson header with takeaway, objectives, prerequisites, and time.
- Learning-objectives card.
- Semantic code block with language/runtime label, copy control, expected output, and fallback plain text.
- Diagram figure with caption, source, and alt text.
- Checkpoint callout.
- Exercise card with hint and answer disclosure.
- References section and last-updated metadata.

## Research and media plan

- Prefer original papers and official documentation for technical claims.
- Use self-authored Mermaid/SVG diagrams first.
- Use external images only when they add learning value; verify license and attribution, download a local copy, and provide alt text.
- Record evidence and media provenance in `references/research-log.md`.

## Completion criteria

- Every lesson has objectives, an explanation, a worked example, a practical activity, a self-check, an exercise, and references.
- At least one lesson includes runnable code with version and expected output.
- HTML pages pass manual responsive and keyboard checks.
- Claims, diagrams, code, and images have traceable sources or are explicitly marked as self-authored.
