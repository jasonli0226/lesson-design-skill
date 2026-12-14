# Mock-student review: Lessons 00–01

## Review setup

**Persona used:** Python-capable beginner who knows basic Python, command-line use, variables, lists, loops, and arithmetic; is willing to learn elementary linear algebra and probability; has no calculus background.

**Explicit context from `topics/llm-from-0-to-1/outline.md`:**

- The audience is Python-capable beginners new to language models.
- The sequence is Lesson 00 on representations, followed by Lesson 01 on next-token training.
- The intended outcomes include explaining tokenization, embeddings, next-token prediction, training, evaluation, and limitations.
- Lesson 00 is expected to include small vector and embedding experiments.
- Lesson 01 is expected to include cross-entropy and a loss-curve lab.

**Inferred assumptions, not explicitly established by the outline:**

- The student can follow simple mathematical notation if each symbol is explained.
- The student has access to Python 3.11+.
- The student can use `math.log` but may not know logarithms intuitively.
- The student can distinguish a token from a token ID after reading the lessons.
- The embedded visual files render correctly.

I read Lesson 00 first, attempted its checkpoint, practical activities, exercise, and self-checks, then read Lesson 01 and attempted the corresponding activities and questions. I did not use the supplied answers until after making my own attempts.

---

## Overall student experience

The sequence is sensible: Lesson 00 establishes parameters, vectors, embeddings, and objectives before Lesson 01 introduces context–target pairs and loss. The lessons are cautious about overclaiming that embeddings or fluent text demonstrate understanding. The code examples are short and runnable.

However, several concepts are named faster than they are taught. A beginner can reproduce the examples but may not yet understand how a real neural network changes its parameters, how logits relate to softmax, what “training” concretely does, or how validation differs operationally from training. Lesson 01’s stated outcome includes a loss-curve lab, but the lesson provides no loss curve or experiment that trains a model and records loss.

---

# Lesson 00 review

File: `topics/llm-from-0-to-1/lessons/00-neural-networks-and-representations.md`

## What worked

1. **The motivating problem is appropriate.**  
   The explanation that token ID `17` should not be treated as a measured quantity is accessible and directly prepares the student for embeddings (`00-neural-networks-and-representations.md:19–21`).

2. **The representation warning is strong.**  
   The lesson explicitly says that embedding coordinates are not universal semantic coordinates and that two models can use different vectors while behaving similarly (`00-neural-networks-and-representations.md:31–33`). This helps prevent the common misconception that dimension 1 means “animal-ness.”

3. **The code is runnable and appropriately small.**  
   The linear prediction example is easy to execute and has correct expected output (`00-neural-networks-and-representations.md:43–67`). The toy distance example also produces the documented values (`00-neural-networks-and-representations.md:69–95`).

4. **The lesson appropriately limits claims.**  
   The distinction between geometric closeness and synonymy, truth, or understanding is pedagogically valuable (`00-neural-networks-and-representations.md:95–99`).

## Forced inferences

These are conclusions I had to supply as a beginner:

- **“Scalar” is never explicitly defined**, despite appearing in the learning objectives (`00-neural-networks-and-representations.md:7–13`). I inferred that a scalar means one number.
- **The input shape is implicit.** The notation `x`, `x₁`, and `x₂` appears without explaining that `x = [x₁, x₂]` (`00-neural-networks-and-representations.md:35–41`).
- **“Parameter” is partly explained through the knob analogy, but not operationally.** I inferred that `w` and `b` are values stored by the model and that training changes them (`00-neural-networks-and-representations.md:23–27`, `43–51`).
- **“Learned” is not demonstrated.** The embedding table is explicitly toy data, so I had to infer that a real training process would update the rows rather than merely look them up (`00-neural-networks-and-representations.md:69–95`).
- **The map-coordinate analogy is referenced but not directly introduced.** The objective says the student should identify where the “coordinates on a map” analogy breaks down, but the lesson does not clearly present that analogy as a named explanation (`00-neural-networks-and-representations.md:7–13`).

## Undefined or underdefined terms

- scalar (`00-neural-networks-and-representations.md:7–13`)
- token (`00-neural-networks-and-representations.md:19–21`)
- vocabulary (`00-neural-networks-and-representations.md:31`)
- embedding width (`00-neural-networks-and-representations.md:31`)
- initialization (`00-neural-networks-and-representations.md:33`)
- activation function (`00-neural-networks-and-representations.md:41`)
- objective (`00-neural-networks-and-representations.md:23–27`, `101–105`)
- tokenizer (`00-neural-networks-and-representations.md:124`)
- cross-entropy (`00-neural-networks-and-representations.md:125`)

Some of these are reasonable forward references, but a beginner may not know which words are essential now and which can safely wait.

## Abrupt transitions and confusing instructions

1. **The lesson moves from token IDs to a two-feature linear predictor without connecting the two explicitly.**  
   The student sees `x = [2, 3]`, but the lesson does not say whether these are token IDs, embedding coordinates, or arbitrary numerical features (`00-neural-networks-and-representations.md:43–51`).

2. **“Neural networks build richer functions” is asserted but not shown.**  
   The mention of nonlinear activation functions is technically useful but abrupt because no activation example follows (`00-neural-networks-and-representations.md:41`).

3. **The fourth-embedding activity lacks a specified test value.**  
   “Add a fourth toy embedding and calculate its distance to the others” is open-ended (`00-neural-networks-and-representations.md:111–115`). That is acceptable for exploration, but a beginner needs to know whether any coordinates are acceptable and which distances should be checked.

4. **The visual is important but not guaranteed to be available in the Markdown reading experience.**  
   The text alternative helps, but the lesson depends partly on external HTML embeds (`00-neural-networks-and-representations.md:97–105`).

## Likely misconceptions

- A learner may think an embedding is always a row from a token embedding table. Later, contextual representations will differ from a fixed token embedding, but this distinction is not introduced.
- A learner may think proximity in embedding space is a universal truth rather than a property of one model and one geometry choice, despite the warning.
- A learner may think all neural networks are just linear equations. The lesson says nonlinear activations are usually added, but does not demonstrate why this matters.
- A learner may interpret “objective connects predictions to parameter updates” as if the objective directly changes the parameters. The optimizer/update mechanism is not explained (`00-neural-networks-and-representations.md:131–136`).
- The exercise labels cross-entropy as both an “objective” and a “value used for training” (`00-neural-networks-and-representations.md:117–129`). That is defensible, but the distinction between the objective function and one computed loss value could be clearer.

## Attempted checkpoint, activities, exercise, and self-check

### Checkpoint

**Question:** If two token IDs are numerically adjacent, should their embeddings necessarily be close?

**My answer before consulting the supplied answer:** No. Token IDs are indexes assigned by a vocabulary, not measurements on a meaningful number line. The embedding lookup can assign adjacent IDs to distant vectors.

**Result:** Correct. The supplied answer agrees (`00-neural-networks-and-representations.md:107–109`).

### Practical activity

1. I changed `w` from `[0.4, -0.2]` to `[1.0, 0.5]` and `b` to `-1.0`.  
   Calculation: `1.0(2) + 0.5(3) - 1.0 = 2.5`.  
   This works well as a prediction-before-running activity.

2. I added `"bus": [-0.7, 0.2]`.  
   - `cat` to `bus`: `(1.0 + 0.7)² + (0.8 - 0.2)² = 3.25`
   - `dog` to `bus`: `(0.9 + 0.7)² + (0.7 - 0.2)² = 2.81`
   - `car` to `bus`: `(-0.8 + 0.7)² + (0.1 - 0.2)² = 0.02`

3. **Sentence:** The toy coordinates were manually chosen rather than learned from language-use data, so their closeness demonstrates only the behavior of this table, not that a model understands “cat” or “dog.”

### Exercise

1. Row selected from embedding table — **representation**
2. Bias added by a linear layer — **parameter**
3. Probability distribution over possible next tokens — **prediction**
4. Token ID produced by a tokenizer — **input**
5. Cross-entropy comparing target and predicted probabilities — **objective/loss value**

The provided answer agrees (`00-neural-networks-and-representations.md:117–129`).

### Self-check

1. **Why is a token ID not a useful semantic measurement by itself?**  
   It is an index, and its numerical size or adjacency does not encode semantic distance.

2. **Difference between an embedding and a prediction:**  
   An embedding is an internal vector representation of a discrete item. A prediction is an output, such as probabilities over possible next tokens.

3. **What additional ingredient is needed before an output can be called “good”?**  
   A specified objective or evaluation criterion, tied to the intended task. For factual or useful behavior, additional task-specific tests are also needed.

---

# Lesson 01 review

File: `topics/llm-from-0-to-1/lessons/01-next-token-prediction-and-training.md`

## What worked

1. **The shifted-sequence example is clear.**  
   The context–target table makes the one-token offset concrete (`01-next-token-prediction-and-training.md:35–52`).

2. **The loss comparison is effective.**  
   The values `-log(0.8) ≈ 0.223` and `-log(0.2) ≈ 1.609` demonstrate the central relationship without requiring calculus (`01-next-token-prediction-and-training.md:80–108`).

3. **Training and inference are explicitly separated.**  
   This is one of the strongest sections. It explains that training has known targets while inference does not (`01-next-token-prediction-and-training.md:110–114`).

4. **The lesson resists equating fluency with knowledge.**  
   The pipeline exercise directly addresses a major misconception (`01-next-token-prediction-and-training.md:132–146`).

## Forced inferences

- I had to infer that `x_t` means the token at position `t`, and that the vertical bar means “given” (`01-next-token-prediction-and-training.md:27–33`).
- I had to infer that the model produces one logit for every token in the vocabulary (`01-next-token-prediction-and-training.md:72–78`).
- I had to infer that cross-entropy is an average over multiple target positions, while the displayed negative log-likelihood examples concern one target probability (`01-next-token-prediction-and-training.md:80–92`).
- I had to infer what “held-out” means: examples not used to adjust the model’s parameters (`01-next-token-prediction-and-training.md:110–114`).
- I had to infer what a “decoding rule” is. The text names it but does not explain greedy selection, sampling, or temperature (`01-next-token-prediction-and-training.md:112`).

## Undefined or underdefined terms

- autoregressive (`01-next-token-prediction-and-training.md:3`, `27–33`)
- baseline (`01-next-token-prediction-and-training.md:23–25`)
- context (`01-next-token-prediction-and-training.md:43–52`)
- logit (`01-next-token-prediction-and-training.md:72–78`)
- softmax (`01-next-token-prediction-and-training.md:74–78`)
- cross-entropy (`01-next-token-prediction-and-training.md:92`)
- optimizer (`01-next-token-prediction-and-training.md:120`)
- validation split (`01-next-token-prediction-and-training.md:110–114`)
- data contamination (`01-next-token-prediction-and-training.md:114`)
- distribution shift (`01-next-token-prediction-and-training.md:114`)
- metric (`01-next-token-prediction-and-training.md:114`)
- decoding rule (`01-next-token-prediction-and-training.md:112`)

The softmax text alternative provides numerical output but not the formula or a minimal implementation. This makes the stated objective to distinguish logits from probabilities only partially achieved.

## Abrupt transitions and confusing instructions

1. **The lesson introduces probabilities before explaining where the model’s scores come from.**  
   The text says a model emits logits, then softmax converts them, but does not connect this to Lesson 00’s linear transformation or show a tiny logits-to-probabilities calculation (`01-next-token-prediction-and-training.md:72–78`).

2. **“Fixed-width windows” may confuse a beginner.**  
   The table uses growing contexts, then the lesson says the same alignment can be represented by fixed-width arrays (`01-next-token-prediction-and-training.md:43–52`). Padding, window boundaries, and multiple positions per window are not explained.

3. **The maximum-context-length activity is underspecified.**  
   “Use a maximum context length of 3” does not say whether to use:
   - only the first three tokens of each growing context,
   - sliding windows such as `[12, 5, 9] -> 9` and `[5, 9, 9] -> 3`,
   - or truncated left context such as `[12, 5, 9] -> 9` and `[5, 9, 9] -> 3`.

4. **The lesson promises a loss-curve lab but does not provide one.**  
   The outline says Lesson 01 should include “Cross-entropy and loss-curve lab” (`topics/llm-from-0-to-1/outline.md`, sequence table), while this lesson only computes isolated losses. There is no parameter update, repeated training step, or plotted/printed curve.

## Likely misconceptions

- A student may think the model predicts one token rather than a probability distribution, because the token-selection process is described but not demonstrated with example probabilities.
- A student may think a low loss means the model is factually correct. The lesson warns against this, but the difference between predicting likely text and verifying facts could use a concrete example.
- A student may confuse **target probability** with the probability distribution itself.
- A student may believe the target token is supplied to the model during inference because it was supplied during training. The training/inference distinction helps, but a short side-by-side table would reinforce it.
- “Cross-entropy averages this negative log probability” is correct for one-hot target labels, but the condition should be stated. Beginners may generalize this to any arbitrary distribution without understanding the distinction.
- The statement that the model uses “the same learned function” during training and inference may obscure that training includes loss computation and parameter updates, whereas inference does not (`01-next-token-prediction-and-training.md:110–114`).

## Attempted checkpoint, activities, exercise, and self-check

### Checkpoint

**Question:** If the target token receives probability `0.01`, is its loss smaller or larger than when it receives `0.5`?

**My answer before consulting the supplied answer:** Larger. Since `-log(p)` increases as `p` gets smaller, assigning only 1% probability to the observed token is worse than assigning 50%.

**Result:** Correct. The supplied answer agrees (`01-next-token-prediction-and-training.md:122–124`).

### Practical activity

1. **Maximum context length of 3.**  
   My interpretation was to use sliding windows with at most three preceding tokens:

   ```text
   [12] -> 5
   [12, 5] -> 9
   [12, 5, 9] -> 9
   [5, 9, 9] -> 3
   ```

   The instruction is ambiguous enough that another reasonable student might retain only the first three contexts or use right-aligned padding.

2. **Losses:**

   - `-log(0.9) ≈ 0.105`
   - `-log(0.5) ≈ 0.693`
   - `-log(0.1) ≈ 2.303`

3. **Reason lower validation loss might not produce better user answers:**  
   The validation examples may not match the user’s questions or real-world distribution; alternatively, the metric may reward likely wording without testing factual accuracy.

### Exercise

**Reasoning error:** Fluency is evidence that the model produces plausible sequences, not evidence that it stored or verified the facts in those sequences. Next-token loss and fluency measure different properties from factual accuracy.

**Two stronger tests:**

1. Ask held-out factual questions with independently verified answers.
2. Test robustness under paraphrasing or distribution shift.

The provided answer also accepts targeted error analysis (`01-next-token-prediction-and-training.md:132–138`).

### Self-check

1. **Why are inputs and targets offset by one token?**  
   Each input context is used to predict the token immediately following it. The offset creates the supervised target for each position.

2. **What happens to negative log-likelihood as target probability decreases?**  
   It increases. A probability near zero produces a large penalty.

3. **Why separate validation from training data?**  
   To evaluate on examples that were not used to adjust the parameters. Otherwise, the measured performance may reflect memorization of the training examples rather than generalization.

4. **What claim does next-token loss support, and what claim does it not support?**  
   It supports a claim about how well the model assigns probability to observed next tokens under a specified dataset and tokenization. By itself, it does not establish truth, fairness, safety, understanding, or usefulness for a particular user.

---

# Student artifact: peer summary

**Word count: approximately 190 words**

A language model does not treat token IDs as meaningful numbers. A token ID is an index, so nearby IDs do not have to mean similar things. Instead, a model can look up an embedding: a learned vector representing a discrete item such as a token. These vectors can have useful geometry, but closeness is not proof that two words are synonyms or that the model understands them. More generally, a neural network is a function with parameters, and training changes those parameters according to an objective.

Next-token training turns a token sequence into many prediction examples. For each context, the target is the token immediately afterward. The model produces a score, called a logit, for every vocabulary token. Softmax turns the scores into probabilities. If the actual target receives probability \(p\), its negative log-likelihood is \(-\log(p)\): lower target probability gives higher loss. Cross-entropy averages this loss across targets.

During training, the target is known so the loss can update parameters. During inference, the target is unknown; the model selects a token and continues from the enlarged context. Low loss or fluent text can show predictive ability, but neither alone proves factual accuracy, understanding, or usefulness.

---

# Separate scoring

Scale: **1 = very weak, 5 = excellent**

## Material score

| Dimension | Score | Evidence and rationale |
|---|---:|---|
| Orientation | 4 | Clear takeaways, objectives, prerequisites, and motivating questions (`00:3–21`; `01:3–21`). |
| Conceptual clarity | 4 | The embedding cautions and shifted-sequence table are strong, but logits, softmax, scalar, and optimizer are underexplained. |
| Progression | 4 | Lesson 00 logically precedes Lesson 01, matching the outline dependency (`outline.md`, sequence table). The transition from representations to next-token prediction could be more explicit. |
| Technical accuracy | 4 | Core explanations and calculations are accurate. The affine equation is called a “linear model” (`00:35–41`), which is common informal usage but mathematically imprecise. |
| Cognitive load | 3 | Examples are small, but many new terms are introduced without definitions, especially in Lesson 01. |
| Application | 3 | Code experiments are runnable, but no actual parameter-training loop or loss curve is included despite the outline’s planned lab. |
| Transfer | 4 | The material repeatedly distinguishes predictive evidence from understanding, truth, and fluency (`00:95`; `01:114`, `146`). |
| Exercise quality | 3 | Exercises check classification and reasoning, but most are not diagnostic of whether the student can calculate, implement, or train anything. The context-length task is ambiguous. |

**Material average: 3.6 / 5**

## Student-artifact score

| Dimension | Score | Evidence and rationale |
|---|---:|---|
| Orientation | 4 | The summary introduces the representation-to-training path in the correct order. |
| Conceptual clarity | 4 | It distinguishes IDs, embeddings, logits, probabilities, loss, training, and inference. |
| Progression | 4 | It moves from representation to prediction to evaluation in a natural sequence. |
| Technical accuracy | 4 | The claims are accurate and appropriately qualified. |
| Cognitive load | 4 | It is short enough for a peer and avoids unnecessary notation. |
| Application | 3 | It explains the process but does not include a concrete runnable experiment or numerical example. |
| Transfer | 4 | It explicitly states what low loss and fluency do and do not establish. |
| Communication | 4 | The prose is coherent, compact, and suitable for the stated peer audience. |

**Student-artifact average: 3.9 / 5**

---

# Findings requiring revision

## High-priority findings

1. **The promised loss-curve lab is missing.**  
   The outline lists “Cross-entropy and loss-curve lab” as Lesson 01 practical work, but `01-next-token-prediction-and-training.md:94–108` only computes two independent loss values. Add a tiny model or parameterized probability experiment that performs repeated updates and prints or plots loss over steps.

2. **The stated objective about logits is only partially supported.**  
   Logits and softmax are introduced at `01-next-token-prediction-and-training.md:72–78`, but there is no worked numerical softmax calculation or code. Add a three-logit Python example and explicitly distinguish:
   - logits: unrestricted scores;
   - probabilities: nonnegative values summing to one;
   - target probability: one entry selected for loss.

3. **The maximum-context activity is ambiguous.**  
   `01-next-token-prediction-and-training.md:126–130` needs an explicit expected interpretation and output. State whether the intended result is sliding windows, truncation from the left, or fixed-width padded examples.

4. **Several required terms are introduced without beginner definitions.**  
   At minimum, define scalar, token, vocabulary, autoregressive, logit, softmax, validation split, and decoding rule at first use. The current density is likely to cause students to memorize vocabulary without a stable mental model.

## Medium-priority findings

5. **Connect Lesson 00’s linear example to Lesson 01’s logits.**  
   Explain that a real model can use parameterized transformations to produce one score per vocabulary item, and that these scores are logits before softmax.

6. **Clarify the “linear model” terminology.**  
   The expression `y = w₁x₁ + w₂x₂ + b` is affine when `b` is nonzero (`00-neural-networks-and-representations.md:35–41`). Either call it an affine model or explain that “linear model” is common informal terminology.

7. **Make the exercise classification less ambiguous.**  
   The fifth item can be “objective,” “loss,” or “loss value,” depending on the intended taxonomy (`00:117–129`). Add a sentence distinguishing the objective function from an individual computed loss.

8. **Explain how validation relates to user quality.**  
   The warning is correct (`01:110–114`), but one concrete example—such as lower loss on formal text while performance worsens on conversational questions—would make distribution shift and metric mismatch more tangible.

---

# Confidence and limitations

**Confidence: high** for findings based directly on the Markdown text, code, arithmetic, and explicit outline requirements.

**Limitations:**

- I did not evaluate the visual HTML embeds themselves. The review assumes the referenced files exist and render as intended.
- I did not run a browser or test the student-facing HTML experience.
- I did not independently verify every bibliography source; the bibliography itself says metadata and links should be verified (`topics/llm-from-0-to-1/references/bibliography.md:3`).
- The mock-student perspective necessarily involves assumptions about how much elementary probability and notation a beginner can absorb.

# Recommendation

## **Revise and re-review**

The two lessons are fundamentally sound and appropriately ordered, so a major redesign is not necessary. Before publication, add the missing loss-curve experiment, define the key terms, connect the two lessons more explicitly, and disambiguate the practical activities. Then repeat the mock-student review to verify that the revised student can independently explain logits, softmax, validation, and the training loop rather than only reproduce the existing examples.