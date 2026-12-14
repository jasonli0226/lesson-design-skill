# Learn LLMs from 0 to 1

A research-backed learning path from the foundations of language modeling to building and evaluating a small language model.

> **Status:** Chapters 00 and 01 have been regenerated as the new foundation. Chapters 02–05 remain planned.

## Audience and prerequisites

Learners who can write basic Python and use the command line, but are new to modern language models. No prior deep-learning knowledge is required; essential mathematics is introduced as needed.

## Learning outcomes

By the end, a student should be able to:

- explain tokens, tokenization, embeddings, next-token prediction, and attention;
- distinguish training, inference, pretraining, and post-training;
- train or inspect a small language model;
- interpret loss curves and basic evaluation results;
- recognize limitations such as memorization, leakage, hallucination, and distribution shift.

## Roadmap

1. **[00 — Neural networks and representations](lessons/00-neural-networks-and-representations.md)** — complete
2. **[01 — Next-token prediction and training](lessons/01-next-token-prediction-and-training.md)** — complete
3. 02 — Attention and the Transformer — planned
4. 03 — Build a tiny language model — planned
5. 04 — From pretrained model to assistant — planned
6. 05 — Evaluation, limitations, and responsible use — planned

## Topic map

- [Ontology](ontology.yml)
- [Concept map](diagrams/concept-map.mmd)
- [Research log](references/research-log.md)

## Authoring model

Markdown is the canonical source. Student-facing HTML is generated from the same lessons by running:

```bash
python publish.py
```

The generated review site is in `site/`. Diagrams remain available as Mermaid source with text alternatives; SVG rendering can be added when the final visual-publication toolchain is selected.
