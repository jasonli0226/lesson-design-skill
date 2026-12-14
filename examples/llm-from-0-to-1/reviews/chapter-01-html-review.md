# Chapter 1 review report

**Primary artifact reviewed:**  
`D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html`

**Supporting Markdown:**  
`D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\lessons\01-next-token-prediction-and-training.md`

**Review scope:** Generated HTML was reviewed as the student-facing artifact. The Markdown was consulted only to diagnose source content and compare publication behavior. No files were modified.

## Persona and performance task

- **Profile:** Python-capable beginner, new to language models.
- **Prior knowledge:** Basic Python, command line, lists, loops, arithmetic.
- **Constraints:** No calculus; standard-library Python examples preferred.
- **Expected outcome:** Explain next-token prediction and training, construct shifted context–target pairs, calculate simple negative log-likelihood values, distinguish training from inference, and avoid equating loss or fluency with factuality.
- **Performance task:** Complete the checkpoint, four code examples, all three practical activities, the diagnostic exercise, self-checks, and a 150–250 word peer explanation.

## Review method and results

I read the generated HTML sequentially and attempted each task before consulting the supplied explanation or answer.

### Checkpoint

The checkpoint at:

`D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:106`

was answered correctly:

- Probability `0.01` gives a **larger** loss than probability `0.5`.
- Reason: `-log(p)` increases as `p` decreases.

### Code examples

All four Python examples executed successfully using Python 3.14 and only the standard library. The chapter states Python 3.11+, so this is compatible.

Evidence in the generated HTML:

- Shifted context–target pairs: `...01-next-token-prediction-and-training.html:28-35`
- Softmax calculation: `...01-next-token-prediction-and-training.html:46-56`
- Negative log-likelihood: `...01-next-token-prediction-and-training.html:69-76`
- Loss trajectory: `...01-next-token-prediction-and-training.html:80-91`

Observed output matched every documented expected output.

### Practical activities

1. **Maximum context length:** Implemented the sliding-window behavior and obtained the expected output:

   ```text
   [12] -> 5
   [12, 5] -> 9
   [12, 5, 9] -> 9
   [5, 9, 9] -> 3
   ```

2. **Loss calculations:** Obtained:

   ```text
   -log(0.9) ≈ 0.105
   -log(0.5) ≈ 0.693
   -log(0.1) ≈ 2.303
   ```

3. **Validation-loss limitation:** Identified distribution shift, metric mismatch, memorization, data contamination, or factual unreliability as valid reasons lower validation loss might not improve user-facing answers.

The activities appear at:

`D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:108-112`

### Exercise

The exercise at:

`D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:113-115`

was completed before reading the answer.

Correct diagnosis:

- Fluent output does not prove that the model learned the facts in the output.
- Next-token prediction and fluency are not equivalent to factual accuracy or understanding.
- Stronger tests include verified held-out factual questions, targeted error analysis, paraphrase robustness, and distribution-shift testing.

### Self-checks

All four self-checks were answered accurately:

1. Inputs and targets are offset because each context is used to predict the immediately following token.
2. Negative log-likelihood increases when target probability decreases.
3. Validation data estimates performance on held-out examples rather than merely measuring memorization of training examples.
4. Next-token loss supports a claim about predictive performance under a specific evaluation setup; it does not alone establish truth, understanding, usefulness, fairness, or safety.

## Peer explanation

Next-token prediction turns a sequence of tokens into many small prediction problems. For each position, the context contains earlier tokens and the target is the next token. The model produces one unrestricted score, called a logit, for every vocabulary item. Softmax converts those scores into probabilities that add up to one. The probability assigned to the token that actually occurred becomes the basis for negative log-likelihood: assigning a low probability creates a larger penalty. Cross-entropy averages this penalty across targets, giving training a measurable objective.

Training and inference use the same learned model differently. During training, the target is known, so loss can be calculated and parameters can be updated. During inference, the target is unknown; the model predicts probabilities, a decoding rule selects a token, and that token is appended to the context. A falling loss or fluent text is useful evidence of predictive behavior, but neither proves factual accuracy, understanding, or safety. Validation data helps estimate performance on unseen examples, yet distribution shift, memorization, contamination, or a poor metric can still make the result misleading.

**Word count:** 185

## Scores

Scores distinguish the instructional content from the generated HTML artifact.

| Category | Content | HTML artifact | Evidence |
|---|---:|---:|---|
| Orientation | 5 | 4 | The HTML provides a takeaway, learning objectives, prerequisites, and motivating question at `...01-next-token-prediction-and-training.html:1-10`. It lacks estimated completion time or a compact “how to use this lesson” indicator. |
| Clarity | 5 | 4 | Logits, probabilities, target probability, loss, training, validation, and inference are explicitly distinguished at `...01-next-token-prediction-and-training.html:39-105`. The logarithm explanation is beginner-conscious, though still dense. |
| Progression | 5 | 4 | The sequence moves from token shifting to probabilities, loss, training/inference, and evaluation limitations. The generated headings maintain a sensible hierarchy: `h1`, then `h2`, with the loss experiment as `h3`. |
| Accuracy | 5 | 4 | Code and numerical outputs matched execution. The softmax and training-loop visuals agree with the prose. The main citation resolves to bibliography anchor `#1`. |
| Cognitive load | 4 | 4 | The material is scaffolded and avoids calculus, but logits, exponentials, logarithms, negative log-likelihood, and cross-entropy occur in one relatively dense section. |
| Application | 4 | 4 | The learner modifies code, calculates values, and interprets validation loss. The activity supplies expected outputs, enabling self-checking. |
| Transfer | 4 | 4 | The diagnostic exercise requires separating predictive loss from factuality and proposing stronger tests. |
| Communication | 5 | 4 | The chapter uses direct explanations, expected outputs, checkpoint reasoning, captions, and text alternatives. The HTML presentation is functional but visually plain and iframe-dependent. |
| Exercise quality | 4 | 4 | The exercise targets an important misconception and requests concrete tests. A required response format or short rubric would make assessment more observable. |

### Artifact-specific assessment

- **Accuracy:** 5/5 — Published code, equations, outputs, and visuals are consistent.
- **Completeness:** 4/5 — All required lesson sections and activities are present; no time estimate or explicit exercise rubric is included.
- **Reasoning/evidence:** 4/5 — Claims are supported by explanation and one bibliography link; the bibliography itself contains a future access date consistent with the review environment.
- **Structure and audience awareness:** 4/5 — Heading order, sequencing, copy controls, captions, and fallbacks suit beginners. The two iframe visuals add a dependency and vertical density.
- **Transfer beyond examples:** 4/5 — The exercise moves from token prediction to factuality and evaluation, which is appropriate for this chapter.

## Confusion and forced-inference log

### 1. Logarithm transition

- **Location:** `...01-next-token-prediction-and-training.html:61-68`
- **Expected understanding:** A beginner should understand why lower target probability produces higher loss.
- **Observed issue:** The explanation is correct, but the transition from softmax probabilities to logarithms remains conceptually abrupt for a learner with only basic arithmetic.
- **Likely misconception:** The learner may think logarithms are an arbitrary technical transformation rather than a way to turn probabilities into an additive penalty.
- **Suggested revision:** Add a small table such as `p = 0.9 → loss ≈ 0.105`, `p = 0.5 → loss ≈ 0.693`, `p = 0.1 → loss ≈ 2.303` before introducing the formula.

### 2. Sliding-window instruction

- **Location:** `...01-next-token-prediction-and-training.html:108-112`
- **Expected understanding:** The learner should know how to preserve the target while truncating only the left side of an overlong context.
- **Observed issue:** The instruction is understandable after experimentation, but “slide the window from the left” requires a small implementation inference.
- **Suggested revision:** Add pseudocode or a one-line hint such as `context = sequence[max(0, end - 3):end]`.

### 3. Exercise assessment criteria

- **Location:** `...01-next-token-prediction-and-training.html:113-115`
- **Expected understanding:** The learner should know what counts as a complete answer.
- **Observed issue:** The answer is accurate, but the prompt does not explicitly require the reasoning error plus exactly two tests.
- **Suggested revision:** Request “one sentence identifying the reasoning error and two tests, each with a sentence explaining what it measures.”

These are improvement opportunities, not blockers.

## Static publication review

### Headings

Pass.

- One `h1` identifies the lesson.
- Section headings use `h2`.
- The mini loss-trajectory subsection correctly uses `h3`.
- No heading-level jump was found.

Evidence:

`D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:1-122`

### Links and fragments

Pass.

Verified local references:

- `../styles.css`
- `../index.html`
- `../references/bibliography.html#1`
- `../visuals/scores-to-probabilities.html`
- `../visuals/next-token-training.html`

The bibliography target exists at:

`D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\references\bibliography.html`

and contains anchor `id="1"`.

### Code blocks and copy targets

Pass.

- Nine generated code cards have copy buttons.
- Each `data-copy="code-*"` target exists.
- No duplicate code IDs were found.
- The practical activity output is rendered as a real `<pre><code>` block rather than exposing Markdown fence markers.

The generated copy controls appear throughout:

`D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:19-91`

### Visuals and text alternatives

Pass under static inspection.

The softmax visual has:

- local iframe source;
- descriptive iframe title;
- caption;
- lesson-level text alternative.

Evidence:

`D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:44-45`

The training-loop visual has the same elements:

`D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:104-105`

The local visual assets also contain their own fallback text:

- `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\visuals\scores-to-probabilities.html`
- `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\visuals\next-token-training.html`

### Math markup

Pass with a backlog item.

The HTML includes MathJax configuration and display math markup at the end of:

`D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:122`

The equations remain present as source markup if MathJax cannot load. However, rendering depends on:

```text
https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js
```

Offline publication will not receive typeset equations without an additional local fallback or bundled dependency.

### Local assets

Pass.

All referenced local stylesheet, index, bibliography, and iframe assets exist. No broken local path was found.

## Gates

- **Content/mock-student gate: `PASS`**
  - The learner completed the checkpoint.
  - All code examples executed successfully.
  - All practical activities were completed.
  - The exercise and self-checks were answered accurately.
  - The peer explanation met the 150–250 word requirement.
  - No critical conceptual, safety, code, or exercise defect was found.

- **Static-publication gate: `STATIC_PASS`**
  - Headings, local links, fragments, code targets, visual titles, text alternatives, math source markup, and local assets passed static inspection.
  - MathJax CDN dependence is a non-blocking offline-publication concern.

- **Browser gate: `PENDING_BROWSER`**
  - No real browser, responsive-layout, keyboard, focus, iframe-rendering, or screen-reader test was performed.

- **Overall status using the least-complete-gate rule: `PENDING_BROWSER`**

## Improvement backlog

| Priority | Finding | Rationale | Suggested revision | Re-review required? |
|---|---|---|---|---|
| Medium | Logarithm transition is dense | Beginners may understand the formula procedurally without understanding the penalty pattern | Add a probability-to-loss table before the equations | Targeted content review |
| Medium | Sliding-window activity requires an implementation inference | A Python beginner may not know how to express the left truncation | Add pseudocode or a slice hint | Targeted content review |
| Low | Exercise lacks explicit response rubric | Makes self-assessment less observable | Require one reasoning error and exactly two tests | No, unless exercise is materially changed |
| Low | No estimated lesson time | Reduces orientation and planning | Add approximate completion time | No |
| Low | MathJax depends on a CDN | Offline users may see raw TeX rather than rendered math | Bundle MathJax or provide stronger plain-text equation fallbacks | Static re-review if changed |
| Medium | Browser/accessibility behavior remains unverified | Static inspection cannot establish real rendering, keyboard, focus, or screen-reader behavior | Serve the site over local HTTP and test in a real browser with keyboard and assistive technology checks | Yes |

## Recommendation

**Content:** Proceed to the next chapter.  
**Static publication:** Proceed to browser validation.  
**Overall:** Do not mark the chapter fully published until the browser gate is completed.