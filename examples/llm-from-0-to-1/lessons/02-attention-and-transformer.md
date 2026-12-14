# 02 — How does attention connect context?

> **Takeaway:** Self-attention lets each position build a context-dependent representation by comparing a query with keys and mixing the corresponding values. A causal mask prevents a position from using future tokens; this makes the mechanism compatible with next-token prediction [2].

## Learning objectives

By the end of this lesson, you can:

- explain why a fixed embedding for a token is not enough to represent every context;
- distinguish the roles of a query, a key, and a value;
- calculate attention scores, normalized weights, and a weighted value sum;
- explain why causal masking is required for autoregressive language modeling;
- describe attention as one component inside a Transformer block, not the entire language model.

## Prerequisites

Lessons 00–01, basic Python, lists, loops, arithmetic, and the idea that a token representation is a vector. You do not need calculus or a matrix library. The code uses Python 3.11+ and only the standard library.

## The motivating question: which context matters here?

In Lesson 01, the model predicted a next token from a context. But how should the representation at one position use that context? Consider the word **sat** in “The cat sat down.” The useful information may include the earlier noun **cat**, while a representation for another position may need a different combination of tokens.

A fixed lookup vector for `cat` cannot by itself mean “cat is the subject of this sentence” and “cat is being contrasted with a dog.” A model needs a way to let positions interact and build **context-dependent representations**. Self-attention is one such mechanism [2].

An analogy is a small meeting: each participant asks a question, checks which other participants have relevant information, and combines their answers. The analogy breaks in an important way: attention is not a conversation between conscious agents. It is a differentiable numerical operation whose parameters are learned from data.

## Query, key, and value

For each input vector, a learned linear transformation can produce three related vectors:

- a **query** represents what this position is looking for;
- a **key** represents what this position offers for matching;
- a **value** represents the information that can be passed onward.

The names describe roles in one calculation, not three different kinds of token. A position can contribute a key and value while also having its own query. In a real model, learned functions turn each input vector into these three vectors; our example starts with toy vectors so we can inspect the calculation directly. In self-attention, queries, keys, and values are derived from the same sequence; in other attention settings, they can come from different sequences [2].

## Step 1: compare queries with keys

A simple compatibility score is a dot product:


\[
a_{ij} = q_i \cdot k_j
\]

A large dot product means that the query and key point in similar directions under the learned representation. The original Transformer scales these scores by the square root of the key-vector width before applying softmax [2]:

\[
\operatorname{score}(q_i,k_j) = \frac{q_i \cdot k_j}{\sqrt{d_k}}
\]

The scale keeps dot products from becoming excessively large as vectors get wider. For this lesson, think of it as a calibration step before converting scores into weights.

## Step 2: turn scores into weights

Softmax converts the scores in one query row into nonnegative weights that sum to one, just as in Lesson 01:

\[
\alpha_{ij} = \operatorname{softmax}_j\left(\frac{q_i \cdot k_j}{\sqrt{d_k}}\right)
\]

The subscript `j` means that the normalization happens across the candidate key positions for one query. A row of weights is not a list of facts and is not automatically an explanation of the model’s reasoning. It is the mixing pattern used by this attention operation.

## Step 3: mix the values

The output at query position `i` is a weighted sum of the value vectors:

\[
o_i = \sum_j \alpha_{ij}v_j
\]

So the complete pattern is:

```text
query + keys → compatibility scores → softmax weights → weighted values → output
```

<div class="visual-embed" data-src="../visuals/causal-attention-heatmap.html" data-title="Causal self-attention heatmap for four tokens"></div>

**Text alternative:** In a four-token example, the attention rows are `[1.00, 0, 0, 0]`, `[0.35, 0.65, 0, 0]`, `[0.20, 0.30, 0.50, 0]`, and `[0.10, 0.20, 0.30, 0.40]`. These are rounded illustrative values chosen to show the lower-triangular pattern; the runnable example below computes a separate set of values from explicit toy vectors. Each row sums to one, and future-token cells are zero because of the causal mask. This is a self-authored visual.

## Causal masking: keep the future hidden

For next-token prediction, the representation at position `i` must not use token `i + 1` or any later token. Otherwise, training would give the model information that will be unavailable when it generates text.

A **causal mask** sets the scores for future positions to a very negative number before softmax. In the conceptual result, those future positions receive probability zero. The allowed pattern is lower triangular: position 1 can see itself, position 2 can see positions 1–2, and so on.

This is a data-flow constraint, not a claim that the model has no information about the whole training example. The mask controls which positions may interact in a particular attention calculation. The original Transformer describes masked self-attention for autoregressive decoding [2].

## Worked example: a tiny attention calculation

The following example deliberately keeps the vectors small and prints intermediate results. It uses the same sequence for queries, keys, and values, so it is **self-attention**. It does not train a model; it demonstrates the forward calculation.

```python
# Python 3.11+; standard library only
import math

queries = [[1.0, 0.0], [0.0, 1.0], [1.0, 1.0], [0.0, 1.0]]
keys = [row[:] for row in queries]  # independent copy: changing queries will not change keys
values = [[1.0, 0.0], [0.0, 1.0], [1.0, 1.0], [2.0, 1.0]]

def softmax(scores):
    largest = max(scores)
    exponentials = [math.exp(score - largest) for score in scores]
    total = sum(exponentials)
    return [value / total for value in exponentials]

def attend(queries, keys, values):
    width = len(keys[0])
    all_weights = []
    outputs = []
    for i, query in enumerate(queries):
        scores = []
        for j, key in enumerate(keys):
            dot = sum(q * k for q, k in zip(query, key))
            scores.append(dot / math.sqrt(width) if j <= i else -math.inf)
        weights = softmax(scores)
        output = [
            sum(weights[j] * values[j][dimension] for j in range(len(values)))
            for dimension in range(len(values[0]))
        ]
        all_weights.append([round(weight, 3) for weight in weights])
        outputs.append([round(value, 3) for value in output])
    return all_weights, outputs

weights, outputs = attend(queries, keys, values)
for row in weights:
    print(row, round(sum(row), 2))
print(outputs)
```

Expected output:

```text
[1.0, 0.0, 0.0, 0.0] 1.0
[0.33, 0.67, 0.0, 0.0] 1.0
[0.248, 0.248, 0.503, 0.0] 1.0
[0.141, 0.286, 0.286, 0.286] 1.0
[[1.0, 0.0], [0.33, 0.67], [0.752, 0.752], [1.0, 0.859]]
```

Read the second row slowly. The second query assigns about `0.33` of its output to the first value and `0.67` to the second value. It assigns zero to later values because the causal mask replaced those scores with negative infinity before softmax. Every row still sums to one over the allowed positions.

### Practical activity: change the information flow

Modify the code in two separate experiments:

1. Change the third query from `[1.0, 1.0]` to `[2.0, 0.0]`. Print the third row of weights. Which keys receive the largest weights, and why? A tie is possible, so report every key sharing the largest rounded weight.
2. Remove the condition `if j <= i else -math.inf`, replacing it with the unmasked score. Compare the third row. Explain why the unmasked output is invalid for an autoregressive model even though the arithmetic still works.

Record the changed weight rows and a two-sentence explanation. The important observation is not a particular decimal; it is that scores determine the mixture, while the mask determines which information is permitted to enter the mixture.

## From attention to a Transformer block

Attention is powerful, but it is not a complete language model. The original Transformer combines attention with other operations, including position information, residual connections, normalization, and a position-wise feed-forward network [2]. A simplified decoder-style block can be pictured as:

```text
token IDs
   ↓
embeddings + position information
   ↓
causal self-attention
   ↓
residual connection + normalization
   ↓
feed-forward network applied at each position
   ↓
residual connection + normalization
   ↓
next-token logits
```

A **residual connection** adds an earlier representation to a transformed representation, giving information a direct path through the block. **Normalization** rescales intermediate activations to help optimization. A **feed-forward network** transforms each position independently after attention has mixed information across positions. Exact block layouts vary across model families; this diagram is a learning-level map, not a full implementation specification [2].

Many Transformers use **multiple attention heads**. Each head can learn a different projection and interaction pattern, and their outputs are combined. “Multiple heads” does not mean that the model has a set of human-readable specialists; it means the calculation has several learned subspaces in which interactions can be computed [2].

Position information matters because attention alone does not automatically encode the order in which a set of vectors was presented. Transformers therefore add or otherwise represent positional information. The exact method varies; the key lesson is that “which tokens are present” and “where they occur” are separate signals [2].

## Checkpoint: predict before reading on

Suppose the query at position 3 gives positive scores to positions 1, 2, and 3, but position 4 is a future token. After causal masking and softmax, what should happen to position 4’s weight?

**Answer:** It should be zero (or numerically indistinguishable from zero). The mask removes the future position before normalization, so the remaining allowed weights are renormalized to sum to one.

## Exercise: explain and test the mask

A learner says: “If future tokens make the prediction easier during training, we should let attention use them and then the model will learn faster.”

1. Identify the information mismatch in this proposal.
2. Change the program so it reports the third query’s weights with and without the causal mask.
3. State one sentence explaining why lower training loss from the unmasked version would not be valid evidence of better autoregressive generation.

**Hint:** Compare what is visible during teacher-forced training with what is available one token at a time during generation.

<details>
<summary>Show answer</summary>
<p>The unmasked version leaks future target information during training, so it solves a different and easier task than generation. Its loss is not comparable to a properly masked next-token objective. A valid autoregressive model must preserve the same information boundary during training and generation.</p>
</details>

## Summary

- Attention lets each position compare a query with keys and mix the corresponding values.
- Softmax turns compatibility scores into weights that sum to one over permitted positions.
- A causal mask blocks future tokens so training matches autoregressive generation.
- Query, key, and value are roles in a calculation, not three different token types.
- A Transformer combines attention with position information, residual paths, normalization, and feed-forward transformations.
- Attention weights describe a mixing operation; they are not automatically complete explanations of model behavior.

## Self-check

- What is the difference between a key and a value?
- Why are future positions masked before softmax rather than after it?
- In the code, why do the rows of weights sum to one?
- Why is attention only one component of a Transformer?
- Why should attention weights not automatically be treated as proof of what a model “understood”?

## References

- [2](../references/bibliography.md#2) Ashish Vaswani et al., “Attention Is All You Need.”
