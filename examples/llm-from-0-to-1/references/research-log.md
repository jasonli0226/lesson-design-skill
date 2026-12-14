# Research log

| Date | Question | Sources checked | Decision / next action |
|---|---|---|---|
| 2026-12-14 | What is the simplest accurate framing for an introductory lesson? | [1], [2], [3] | Introduce next-token prediction, tokenization, shifted context-target pairs, and the difference between training and generation. Verify metadata and add access dates before publication. |
| 2026-12-14 | How should beginners understand attention without calculus? | [2] | Teach attention as query–key compatibility, softmax weights, and a weighted value sum. Use a self-authored causal heatmap and a standard-library implementation. Cite [2] for scaled dot-product attention, masking, multi-head attention, positional information, residual/normalization/feed-forward components; label the visual and simplified block as self-authored/teaching abstractions. |

## Open research questions

- Which hands-on framework and versions should the labs use?
- What compute budget should the tiny-model exercise target?
- Which evaluation examples best expose memorization, hallucination, bias, and prompt sensitivity?
- Which diagrams should be exported to SVG or PNG for students who cannot render Mermaid?
