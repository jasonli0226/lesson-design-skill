# 01 — How is next-token prediction trained?

> **Takeaway:** Autoregressive language modeling turns a token sequence into many context–target examples. The model predicts a probability distribution for the next token, and cross-entropy supplies a training signal [1].

## Learning objectives

By the end of this lesson, you can:

- construct shifted context–target pairs from a token sequence;
- distinguish logits, probabilities, a target token, and loss;
- calculate a simple negative log-likelihood value;
- explain the roles of training, validation, and inference;
- identify why lower loss does not guarantee factual or useful output.

## Prerequisites

Lesson 00, basic Python, and comfort with fractions, logarithms, and lists. The code uses Python 3.11+ and only the standard library.

## The motivating question

A language model does not receive a label such as “this paragraph is good.” Instead, a training sequence can be turned into repeated small questions: given the tokens so far, which token comes next? This converts raw text into a measurable prediction task [1].

## The first plausible model—and its limit

A baseline could always predict the most frequent token. It might achieve some success on a repetitive dataset, but it ignores context. A better model produces a distribution that changes with the preceding tokens.

The precise autoregressive task is:

\[
P(x_t \mid x_1, x_2, \ldots, x_{t-1})
\]

The model estimates a probability distribution for the next token `x_t`, conditioned on earlier tokens. During generation, one token is selected from that distribution and appended to the context; the process repeats [1].

## Worked example: shifting a sequence

Suppose token IDs are:

```text
[12, 5, 9, 9, 3]
```

With a one-token shift, the inputs and targets are:

| Context | Target |
|---|---:|
| `[12]` | `5` |
| `[12, 5]` | `9` |
| `[12, 5, 9]` | `9` |
| `[12, 5, 9, 9]` | `3` |

In an implementation that uses fixed-width windows, the same alignment is often represented by two arrays: `inputs = [12, 5, 9, 9]` and `targets = [5, 9, 9, 3]`. The target is not the input shifted by a mysterious operation; it is the next token at each position.

```python
# Python 3.11+; standard library only
sequence = [12, 5, 9, 9, 3]
for end in range(1, len(sequence)):
    context = sequence[:end]
    target = sequence[end]
    print(context, "->", target)
```

Expected output:

```text
[12] -> 5
[12, 5] -> 9
[12, 5, 9] -> 9
[12, 5, 9, 9] -> 3
```

## From scores to probabilities

A model commonly emits one score, called a **logit**, for each vocabulary item. A logit is an unrestricted score: it can be positive, negative, or zero, and it is not itself a probability. **Softmax** converts a list of logits into nonnegative probabilities that sum to one. It exponentiates each score and divides by the sum of all exponentiated scores:

\[
\operatorname{softmax}(z_i) = \frac{e^{z_i}}{\sum_j e^{z_j}}
\]

<div class="visual-embed" data-src="../visuals/scores-to-probabilities.html" data-title="How logits become probabilities through softmax"></div>

**Text alternative:** Three illustrative logits, 2, 1, and 0, become probabilities of approximately 0.665, 0.245, and 0.090 through softmax. The probabilities sum to one; they are not semantic scores. This is a self-authored visual.

```python
# Python 3.11+; standard library only
import math

logits = [2.0, 1.0, 0.0]
exponentials = [math.exp(score) for score in logits]
total = sum(exponentials)
probabilities = [value / total for value in exponentials]
print([round(probability, 3) for probability in probabilities])
print(round(sum(probabilities), 3))
```

Expected output:

```text
[0.665, 0.245, 0.09]
1.0
```

The output contains one probability for each logit. A target probability is one selected entry from this distribution, not the whole distribution.

Before using a logarithm, recall its basic relationship to exponentiation: `log(0.8)` asks which exponent produces `0.8` when the logarithm's base is used. Python's `math.log` uses the natural logarithm, whose base is approximately `2.718`. For probabilities between zero and one, the natural logarithm is negative; multiplying by `-1` turns the value into a positive penalty. You do not need calculus for this lesson.

For a small example with probabilities already supplied, if the target token has probability `0.8`, its negative log-likelihood is:

\[
L = -\log(0.8) \approx 0.223
\]

If the target probability is `0.2`, then:

\[
L = -\log(0.2) \approx 1.609
\]

The model is penalized more when it assigns low probability to the token that actually occurred. **Cross-entropy loss** averages this negative log probability over target tokens. Training adjusts parameters to reduce the loss on examples [1].

```python
# Python 3.11+; standard library only
import math

for target_probability in (0.8, 0.2):
    loss = -math.log(target_probability)
    print(target_probability, round(loss, 3))
```

Expected output:

```text
0.8 0.223
0.2 1.609
```

### Mini loss-trajectory experiment

The following is a deliberately simplified experiment. It is **not** a neural-network optimizer: it moves one target probability toward `1` so you can observe a loss trajectory. A real model changes parameters, which then produce probabilities for many tokens and examples. Here, the decreasing values show why a training curve can be useful evidence that an objective is improving, but they do not establish that the model is learning useful or factual behavior.

```python
# Python 3.11+; standard library only
import math

probability = 0.05
step_size = 0.25

for step in range(8):
    loss = -math.log(probability)
    print(step, round(probability, 3), round(loss, 3))
    probability += step_size * (1 - probability)
```

Expected output:

```text
0 0.05 2.996
1 0.287 1.247
2 0.466 0.764
3 0.599 0.512
4 0.699 0.358
5 0.775 0.255
6 0.831 0.185
7 0.873 0.136
```

The loss falls as the assigned target probability rises. In a real training run, record loss over batches or steps and inspect both training and validation curves.

## Training is not generation

During **training**, the target token is known and is used to calculate loss. During **inference**, the target is unknown: the model predicts a distribution, a decoding rule selects a token, and that token becomes part of the next context. The two processes use the same learned function but have different information available.

A validation split helps estimate performance on held-out examples. It does not prove that generated text is true, unbiased, or safe. Memorization, data contamination, distribution shift, and an unsuitable metric can all make a number misleading [1].

## Diagram: the training loop

<div class="visual-embed" data-src="../visuals/next-token-training.html" data-title="Training and inference from context to next token"></div>

**Text alternative:** A token sequence is shifted into context–target pairs. The model emits logits, which become probabilities; cross-entropy compares them with the target and an optimizer updates parameters. At inference time, a selected token is appended to the context and the prediction repeats. This is a self-authored visual.

## Checkpoint: predict before reading on

If the target token receives probability `0.01`, will its loss be smaller or larger than when it receives probability `0.5`? **Larger**, because `-log(p)` increases as `p` decreases.

## Practical activity

1. Extend the shifting script to use a maximum context length of 3. Keep the shorter prefixes, then slide the window from the left once a context would exceed three tokens. Expected output:

   ```text
   [12] -> 5
   [12, 5] -> 9
   [12, 5, 9] -> 9
   [5, 9, 9] -> 3
   ```

2. Compute losses for target probabilities `0.9`, `0.5`, and `0.1`. You should obtain approximately `0.105`, `0.693`, and `2.303`.
3. Write down one reason a lower validation loss might fail to produce better answers for a user.

## Exercise: diagnose the pipeline

A student reports: “The model generated a fluent paragraph, so it must have learned the facts in the paragraph.” Identify the reasoning error and name two tests that would provide stronger evidence.

**Hint:** Separate the training objective from the property the student wants to claim.

**Answer:** Next-token loss measures predictive performance on selected data; fluency does not establish factual accuracy or understanding. Possible tests include held-out factual questions with verified answers, targeted error analysis, and robustness checks under paraphrase or distribution shift.

## Summary

- A sequence yields many context–target examples through a one-token shift.
- The model predicts a distribution, not a single inevitable continuation.
- Cross-entropy penalizes low probability assigned to the observed target.
- Training uses known targets; inference generates without knowing the target.
- Loss and fluency are useful evidence, but neither alone establishes truth or understanding.

## Self-check

- Why are the input and target sequences offset by one token?
- What happens to negative log-likelihood when target probability decreases?
- Why should validation data be separated from training data?
- What claim does next-token loss support, and what claim does it not support by itself?

## References

- [1](../references/bibliography.md#1) Alec Radford et al., “Improving Language Understanding by Generative Pre-Training.”
