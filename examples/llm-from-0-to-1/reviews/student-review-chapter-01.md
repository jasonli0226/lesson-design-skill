# Chapter 1 mock-student review

## Persona and review basis

- **Profile:** Python-capable beginner, new to language models.
- **Explicit prior knowledge:** Python basics, command line, variables, lists, loops, arithmetic; no calculus; willing to learn elementary linear algebra and probability.
- **Prerequisite context reviewed:** `topics/llm-from-0-to-1/lessons/00-neural-networks-and-representations.md`
- **Expected outcome:** Explain how next-token training creates examples, produces probabilities, calculates loss, and differs from inference; complete the chapter’s practical work and diagnostic exercise.
- **Success criteria:** Produce an accurate peer explanation of 150–250 words and complete the checkpoint, activities, exercise, and self-checks without relying on expert knowledge.

I read Chapter 1 sequentially and attempted the checkpoint, activities, exercise, and self-checks before consulting the supplied exercise answer. The chapter’s inline checkpoint answer is immediately visible, and the exercise has a supplied answer; the self-checks do not.

## Student-produced artifact: explanation for a peer

*197 words*

> Next-token training turns a piece of tokenized text into many small prediction questions. If the sequence is `[12, 5, 9, 9, 3]`, the model sees `[12]` and is asked to assign high probability to `5`; then it sees `[12, 5]` and is asked about `9`, and so on. The model produces a score, called a logit, for every vocabulary token. Softmax converts those scores into probabilities that add to 1. The probability assigned to the token that actually occurred determines the negative log-likelihood: high probability gives a small loss, while low probability gives a large loss. Cross-entropy averages this loss across target tokens. An optimizer uses the loss to adjust the model’s parameters, so training is repeated prediction, scoring, and updating. In validation, the parameters are not updated; held-out examples estimate predictive performance. In inference, the next token is unknown. The model produces probabilities, a decoding rule selects a token, and that token is appended to the context before predicting again. Low loss can show that the model predicts selected data well, but it does not by itself prove factual accuracy, understanding, fairness, or usefulness. Those require separate tests, such as verified held-out questions and robustness checks.

## Checkpoint result

**Location:** `topics/llm-from-0-to-1/lessons/01-next-token-prediction-and-training.md`, “Checkpoint: predict before reading on”

The loss is **larger** when the target probability is `0.01` than when it is `0.5`, because `-log(p)` increases as `p` decreases.

Approximate values:

- `-log(0.01) ≈ 4.605`
- `-log(0.5) ≈ 0.693`

## Practical activities: answers and results

### Activity 1 — Maximum context length of 3

**Location:** Chapter 1, “Practical activity,” item 1; worked shifting example at lines 35–70.

Interpreting “maximum context length of 3” as a sliding window, the result is:

```text
[12] -> 5
[12, 5] -> 9
[12, 5, 9] -> 9
[5, 9, 9] -> 3
```

The final context drops `12` so that it remains at most three tokens long.

**Review finding:** The activity does not explicitly state whether the window should slide, whether shorter prefixes should be retained, or whether the learner should emit only full-width contexts. This required an inference.

### Activity 2 — Loss calculations

**Location:** Chapter 1, “Practical activity,” item 2; “From scores to probabilities”

Using `L = -log(p)`:

| Target probability | Loss, approximately |
|---:|---:|
| `0.9` | `0.105` |
| `0.5` | `0.693` |
| `0.1` | `2.303` |

The result supports the stated relationship: assigning less probability to the observed target produces greater loss.

### Activity 3 — Why lower validation loss might not improve user answers

**Location:** Chapter 1, “Practical activity,” item 3; “Training is not generation”

One reason is **distribution shift**: the validation examples may not resemble the questions users ask. Other valid reasons include:

- the loss measures token prediction rather than factual correctness;
- the validation set may contain memorized or contaminated examples;
- the metric may not measure usefulness, safety, or robustness.

## Exercise result

**Location:** Chapter 1, “Exercise: diagnose the pipeline”

The reasoning error is equating fluent text with factual learning or understanding. Next-token loss rewards predictive performance on the evaluated data, and fluency only shows that the sequence is stylistically plausible.

Two stronger tests would be:

1. Ask verified factual questions held out from training and score the answers against reliable references.
2. Test robustness under paraphrased prompts or distribution shift.

Targeted error analysis would also be useful. This agrees with the supplied answer.

## Self-check answers

**Location:** Chapter 1, “Self-check”

1. **Why are input and target sequences offset by one token?**  
   Each input context is used to predict the token that follows it. The offset creates the context–target pairs used for training.

2. **What happens to negative log-likelihood when target probability decreases?**  
   It increases. A smaller target probability produces a larger penalty.

3. **Why separate validation data from training data?**  
   To estimate performance on examples not used to adjust the parameters. Evaluating only training data can hide memorization and overfitting.

4. **What claim does next-token loss support, and what does it not support by itself?**  
   It supports a claim about predictive performance on the evaluated token sequences. By itself, it does not establish factual accuracy, understanding, fairness, safety, or usefulness.

## How Chapter 00 supports Chapter 01

Chapter 00 provides a sound foundation:

- a model is a parameterized function;
- embeddings represent discrete items as vectors;
- an objective measures whether an output is good;
- training adjusts parameters based on that objective.

Evidence: `topics/llm-from-0-to-1/lessons/00-neural-networks-and-representations.md`, “A first mental model: adjustable knobs,” “From input to representation,” and “Worked example: a two-feature predictor.”

However, Chapter 00 does not introduce logarithms, probability distributions, or softmax. Chapter 01 therefore has an abrupt mathematical transition when it introduces logits, softmax, and negative log-likelihood.

# Scores

Scores are diagnostic rather than measurements of actual learner outcomes.

## Material scores

| Category | Score | Evidence |
|---|---:|---|
| Orientation | 4/5 | Clear takeaway, objectives, prerequisites, and motivating question at lines 3–21. A time estimate is absent despite being listed as a planned component in `outline.md:29–37`. |
| Conceptual clarity | 4/5 | The context–target example and training/inference distinction are clear. Softmax and logits are named but not formally explained enough for a beginner. |
| Progression | 4/5 | The sequence moves from tokens to shifted examples, probabilities, loss, and inference. The jump to logarithms is under-supported. |
| Technical accuracy | 4/5 | Code outputs, loss values, probability values, and core claims are correct. The lesson is conceptually accurate but omits some qualifications around validation and training implementation. |
| Cognitive load | 4/5 | Short examples and two focused diagrams help. Logits, softmax, negative log-likelihood, cross-entropy, validation, inference, decoding, contamination, and distribution shift arrive in one lesson. |
| Application | 3/5 | Activities exercise shifting and loss calculations, but no activity demonstrates parameter updates or a loss curve despite the outline promising a “cross-entropy and loss-curve lab” at `outline.md:19`. |
| Transfer | 4/5 | The fluency-versus-facts exercise and validation discussion encourage transfer beyond the worked examples. |
| Communication | 4/5 | Prose is concise and the text alternatives are useful. The activity instructions need more explicit expected outputs. |
| Exercise quality | 3/5 | The diagnostic exercise is appropriate and answerable, but it is primarily conceptual and does not require a concrete test design, result, or observable output. |

## Artifact scores

| Category | Score | Evidence |
|---|---:|---|
| Orientation | 5/5 | Identifies the data transformation, training loop, validation, and inference purpose. |
| Conceptual clarity | 5/5 | Correctly distinguishes logits, probabilities, loss, training, validation, and inference. |
| Progression | 5/5 | Follows the chapter’s conceptual order from sequence to prediction to evaluation. |
| Technical accuracy | 5/5 | Correctly describes shifted examples, softmax, negative log-likelihood, cross-entropy, parameter updates, and limitations of loss. |
| Cognitive load | 5/5 | Uses one small sequence and avoids unnecessary notation while retaining the essential distinctions. |
| Application | 4/5 | Explains the mechanism accurately but does not show executable code or a numerical loss calculation. |
| Transfer | 5/5 | Extends beyond the lesson by naming fairness and usefulness as claims not established by loss alone. |
| Communication | 5/5 | Fits the requested 150–250 words and is suitable for a peer audience. |
| Exercise quality | 4/5 | Demonstrates successful completion of the chapter’s minimum conceptual task, though it does not itself provide evidence from a runnable experiment. |

## Confusion and issue log

| Priority | Location and section | Finding | Suggested improvement | Re-review? |
|---|---|---|---|---|
| Important | `topics/llm-from-0-to-1/lessons/01-next-token-prediction-and-training.md:72–92`, “From scores to probabilities” | **Softmax is introduced but not defined or calculated.** The reader is told that logits become probabilities and is shown a visual, but no formula, short calculation, or explicit explanation of exponentiation is provided. A beginner can memorize the distinction without being able to reproduce it. | Add a one-sentence definition and either a tiny calculation or an explicit statement that the visual is an intuition-only treatment. | **Yes** |
| Important | `topics/llm-from-0-to-1/lessons/01-next-token-prediction-and-training.md:15–17`, “Prerequisites” | **Logarithms are assumed without preparation.** Chapter 00 does not establish logarithms, while this chapter requires “comfort with fractions, logarithms, and lists.” This is a prerequisite mismatch for the stated beginner persona. | Add a short base-`e` logarithm intuition and a worked calculator/Python example, or explicitly revise the prerequisite and provide a preparatory note. | **Yes** |
| Moderate | `topics/llm-from-0-to-1/lessons/01-next-token-prediction-and-training.md:126–130`, “Practical activity” | **Maximum context length is underspecified.** The learner must infer a sliding-window interpretation and expected output. | Specify whether to retain short prefixes and then slide the window once it reaches length 3; include expected output. | No, unless the activity is substantially redesigned |
| Moderate | `topics/llm-from-0-to-1/lessons/01-next-token-prediction-and-training.md:92–114`, “Training is not generation” | **Training is described but not exercised.** The chapter explains that an optimizer updates parameters, but no runnable experiment shows a parameter update or a changing loss. This falls short of the outline’s stated “loss-curve lab.” | Add a small probability/loss experiment or explicitly narrow the outline’s evidence claim to a loss-calculation lab. | **Yes** |
| Minor | `topics/llm-from-0-to-1/lessons/01-next-token-prediction-and-training.md:155–158`, “References” | **Inline references are not linked to the bibliography.** The repository standard calls for inline references linked to `references/bibliography.md`; the lesson uses bare `[1]` and `[2]` markers. Reference [2] is also unused in the lesson. | Convert markers to links such as `[1](../references/bibliography.md#1)` and remove or use [2]. | No, unless publication validation is being rerun |
| Minor | `topics/llm-from-0-to-1/lessons/01-next-token-prediction-and-training.md:126–138`, practical activity and exercise | **Expected outputs are missing for the new practical work.** The learner can calculate correct results, but the chapter does not state what form the output should take or how to check it. | Add expected output for the context-window script and a small answer rubric for the diagnostic exercise. | No |

## Non-blocking improvement backlog

1. Add a brief logarithm and softmax primer.
2. Clarify the maximum-context activity and provide expected output.
3. Add a minimal loss-curve or parameter-update experiment, or adjust the course outline.
4. Add a lesson time estimate.
5. Link inline citations to `references/bibliography.md` and remove the unused [2] citation.
6. Strengthen the exercise by requiring the learner to design one concrete factuality or robustness test, including input, expected evidence, and interpretation.

## Confidence and limitations

- **Confidence:** High for the code outputs, numerical loss calculations, sequencing, and learner-facing clarity assessment.
- **Limitation:** This was a simulated review by the requested persona, not an observation of an actual beginner. Visual rendering and browser accessibility were inspected only at the source level, not through a local HTTP publication review.
- The lesson’s core claims and supplied code are technically sound, and the minimum conceptual exercise is achievable.

# Gate decision: REVISE

The chapter is broadly correct and the minimum explanation and exercise can be completed. It does not meet a clean `PASS` because the probability/logarithm transition is important for the stated audience, and the promised practical training evidence is weaker than the outline specifies. These are fixable gaps rather than critical factual errors, unusable code, or missing fundamentals.

**Recommendation:** Revise the logarithm/softmax explanation and clarify or strengthen the practical activity, then re-run the complete Chapter 1 mock-student review.