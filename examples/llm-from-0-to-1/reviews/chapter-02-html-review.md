## Final targeted re-review — Chapter 2

### Gates

- **Content gate: PASS**
- **Static gate: STATIC_PASS**
- **Browser gate: PENDING_BROWSER**
- **Overall least-complete status: PENDING_BROWSER**

### Confirmed fixes

- **Independent `keys` copy:**  
  `topics/llm-from-0-to-1/lessons/02-attention-and-transformer.md:99` now uses:
  ```python
  keys = [row[:] for row in queries]
  ```
  This copies each row rather than aliasing `queries`. The same code is preserved in the HTML at `topics/llm-from-0-to-1/site/lessons/02-attention-and-transformer.html:51`.

- **Tied-maxima activity requirement:**  
  `topics/llm-from-0-to-1/lessons/02-attention-and-transformer.md:148` explicitly states: “A tie is possible, so report every key sharing the largest rounded weight.” The HTML publication preserves this at `topics/llm-from-0-to-1/site/lessons/02-attention-and-transformer.html:91`.

- **Python output remains exact:**  
  The runnable Python block from `topics/llm-from-0-to-1/lessons/02-attention-and-transformer.md:95-126` executes successfully under Python and produces exactly the documented output at `topics/llm-from-0-to-1/lessons/02-attention-and-transformer.md:132-138`.  
  The extracted HTML code block matches the Markdown source exactly.

- **Equations and explanatory details remain present:**  
  The dot-product equation, scaled score equation, softmax equation, and weighted-value equation remain at:
  - `topics/llm-from-0-to-1/lessons/02-attention-and-transformer.md:43`
  - `topics/llm-from-0-to-1/lessons/02-attention-and-transformer.md:49`
  - `topics/llm-from-0-to-1/lessons/02-attention-and-transformer.md:59`
  - `topics/llm-from-0-to-1/lessons/02-attention-and-transformer.md:69`

- **Visual and fallback remain aligned:**  
  The source embed and text alternative are at `topics/llm-from-0-to-1/lessons/02-attention-and-transformer.md:78-80`.  
  The HTML iframe, caption, and text alternative are at `topics/llm-from-0-to-1/site/lessons/02-attention-and-transformer.html:39-40`.  
  The visual itself has an accessible matrix description and a textual fallback at `topics/llm-from-0-to-1/site/visuals/causal-attention-heatmap.html:11`.

### Static review

No static defects found in the reviewed files:

- HTML has `lang="en"`, skip navigation, a main landmark, an `h1`, and no duplicate IDs: `topics/llm-from-0-to-1/site/lessons/02-attention-and-transformer.html:1-2`.
- The visual has a labeled main region, labeled panels, `role="img"` with an accessible description, and fallback text: `topics/llm-from-0-to-1/site/visuals/causal-attention-heatmap.html:11`.
- The bibliography link resolves to the existing `#2` anchor in `topics/llm-from-0-to-1/site/references/bibliography.html`.

### Remaining backlog

- Run a real browser review of:
  - MathJax equation rendering.
  - Responsive layout and iframe sizing.
  - Copy-button behavior and clipboard fallback.
  - Visual contrast and keyboard/focus behavior.
  - Lazy-loaded iframe presentation.

No remaining content or static remediation is indicated.

### Recommendation

**Approve the content and static publication.** The only outstanding verification is the real-browser pass, so the overall status should remain **PENDING_BROWSER** until that review is completed.