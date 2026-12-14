# 00 — How neural networks represent patterns

> **Takeaway:** A neural network is a parameterized function. Training changes its parameters so that its outputs become useful for a specified objective; an embedding is a learned vector representation, not a word's fixed meaning [4].

## Learning objectives

By the end of this lesson, you can:

- describe a model as a function with parameters;
- distinguish a scalar, vector, matrix, and embedding;
- compute a tiny linear prediction by hand and in Python;
- explain why training data and an objective are needed;
- identify where the analogy “coordinates on a map” breaks down.

## Prerequisites

Basic Python, variables, lists, loops, and elementary arithmetic. No calculus is required.

## The motivating question

Suppose a model receives a token ID such as `17`. What could it do with that integer? Treating `17` as a measured quantity would imply that token 18 is somehow “more” than token 17. A useful model needs a representation in which relationships can be learned rather than assumed.

## A first mental model: adjustable knobs

Imagine a small function with knobs. It receives numbers, combines them, and produces a prediction. Training is the process of adjusting the knobs using examples and an objective that says which predictions are better.

This analogy is useful for understanding parameters, but it breaks down in two ways: modern networks may have millions or billions of interacting parameters, and training does not install a human-readable rule for every fact. The precise model is a parameterized function.

## From input to representation

A **vector** is an ordered list of numbers. A **matrix** is a rectangular collection of numbers. An **embedding** is a learned vector assigned to a discrete item, such as a token. If the vocabulary has `V` tokens and the embedding width is `d`, an embedding table has shape `V × d` [4].

The rows are not universal semantic coordinates. Their values depend on the data, objective, initialization, and training process. Two models can assign different vectors while behaving similarly.

A small network can be written as:

\[
 y = w_1x_1 + w_2x_2 + b
\]

Here `x` is the input, `w` values are parameters, `b` is a bias, and `y` is the output. The equation is a **linear model**. Neural networks build richer functions by composing transformations and usually adding nonlinear activation functions.

## Worked example: a two-feature predictor

Let `x = [2, 3]`, `w = [0.4, -0.2]`, and `b = 0.5`.

\[
 y = 0.4(2) - 0.2(3) + 0.5 = 0.7
\]

The output is not automatically meaningful. It becomes meaningful only when we define what the output should represent and how prediction error will be measured.

```python
# Python 3.11+; standard library only
x = [2.0, 3.0]
w = [0.4, -0.2]
b = 0.5

prediction = sum(feature * weight for feature, weight in zip(x, w)) + b
print(prediction)
```

Expected output:

```text
0.7
```

## A tiny representation experiment

The following toy table is illustrative, not learned from a real corpus. It lets you see that distances are properties of the chosen representation. Do not infer that the dimensions have names such as “animal” or “vehicle.”

```python
# Python 3.11+; standard library only
embeddings = {
    "cat": [1.0, 0.8],
    "dog": [0.9, 0.7],
    "car": [-0.8, 0.1],
}

def squared_distance(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))

for left, right in [("cat", "dog"), ("cat", "car")]:
    print(left, right, round(squared_distance(embeddings[left], embeddings[right]), 2))
```

Expected output:

```text
cat dog 0.02
cat car 3.29
```

In a trained model, useful geometry can emerge from the objective and data, but closeness is not proof of synonymy, truth, or understanding. It is evidence about behavior that still needs testing [4].

<div class="visual-embed" data-src="../visuals/embedding-geometry.html" data-title="Illustrative geometry of learned embeddings"></div>

**Text alternative:** In an illustrative two-dimensional plot, cat and dog are close while car is farther away. The axes are arbitrary; the picture does not prove synonymy or understanding.

## Diagram: the representation boundary

<div class="visual-embed" data-src="../visuals/representation-training.html" data-title="From token ID to learned representation and updated prediction"></div>

**Text alternative:** A discrete token ID is mapped through an embedding lookup to a vector. The vector passes through parameterized transformations to produce a prediction. An objective measures error, and an update changes parameters before the next attempt. This is a self-authored visual.

## Checkpoint: predict before reading on

If two token IDs are numerically adjacent, should their embeddings necessarily be close? **No.** IDs are vocabulary indexes. The embedding table supplies learned vectors, so adjacency in the index does not imply semantic adjacency [3].

## Practical activity

1. Change `w` and `b` in the first code example and predict the output before running it.
2. Add a fourth toy embedding and calculate its distance to the others.
3. Write one sentence explaining why the toy coordinates are not evidence that a model understands the words.

## Exercise: parameter or representation?

For each item, label it as an input, parameter, representation, prediction, or objective:

1. a row selected from an embedding table;
2. a bias added by a linear layer;
3. a probability distribution over possible next tokens;
4. a token ID produced by a tokenizer;
5. cross-entropy comparing a target token with predicted probabilities.

**Hint:** Ask whether the item is supplied, learned, computed as an output, or used to score an output.

**Answer:** 1 representation; 2 parameter; 3 prediction; 4 input; 5 objective/value used for training.

## Summary

- A neural network is a parameterized function whose parameters are adjusted during training.
- Embeddings map discrete items to learned vectors.
- Vector geometry can support useful behavior, but it is not a dictionary of meanings.
- An objective connects predictions to parameter updates.

## Self-check

- Why is a token ID not a useful semantic measurement by itself?
- What is the difference between an embedding and a prediction?
- What additional ingredient is needed before a model output can be called “good”?

## References

- [3] Hugging Face, *Summary of the tokenizers*.
- [4] Yoav Goldberg, *Neural Network Methods for Natural Language Processing*.
