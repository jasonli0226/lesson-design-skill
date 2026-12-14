# Publication-focused gate report

## Publication gate decision: **PASS**

No critical publication defects were found in the regenerated Chapter 1 HTML.

## Scope inspected

- Generated HTML: `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html`
- Markdown source: `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\lessons\01-next-token-prediction-and-training.md`
- Publisher: `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\publish.py`
- Referenced local assets:
  - `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\styles.css`
  - `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\index.html`
  - `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\references\bibliography.html`
  - `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\visuals\scores-to-probabilities.html`
  - `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\visuals\next-token-training.html`

## Verification results

### Practical activity output

The practical activity now renders as a genuine `<pre><code>` block:

- `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:108-113`

The output includes the expected windowed sequence:

```text
[12] -> 5
[12, 5] -> 9
[12, 5, 9] -> 9
[5, 9, 9] -> 3
```

No literal Markdown fence markers were found in the generated HTML. The publisher’s indented-list fence handling is implemented at:

- `D:\Users\LI_JKH\Notes\techical-lesson-notes\publish.py:134-150`

### Citation links and bibliography anchors

The lesson citation resolves to:

```html
<a href="../references/bibliography.html#1">1</a>
```

Evidence:

- Citation link: `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:122`
- Matching anchor: `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\references\bibliography.html:3`

The link target exists and the `#1` fragment resolves correctly.

### Content and visual fallbacks

Both embedded visuals remain present with local iframe sources, descriptive titles, captions, and lesson-level text alternatives:

- Softmax visual and fallback:
  - `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:44-45`
  - Local asset: `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\visuals\scores-to-probabilities.html`
- Training-loop visual and fallback:
  - `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:104-105`
  - Local asset: `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\visuals\next-token-training.html`

The visual assets also contain their own text fallback paragraphs:

- `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\visuals\scores-to-probabilities.html:10`
- `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\visuals\next-token-training.html:10`

### Code blocks and copy targets

Static counts for the generated lesson:

- 9 generated code cards
- 9 copy buttons
- 9 corresponding `id="code-*"` targets
- 10 total `<pre><code>` blocks, including the practical activity’s non-copyable expected-output block
- No duplicate IDs
- No copy button targeting a missing element

The publisher creates matching code IDs and `data-copy` targets at:

- `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\publish.py:98`
- Copy-handler logic: `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\publish.py:165`

### Four Python examples

All four Python examples from the Markdown source compiled and executed successfully with Python 3.14 using only the standard library.

Source locations:

- Example 1: `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\lessons\01-next-token-prediction-and-training.md:54-64`
- Example 2: `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\lessons\01-next-token-prediction-and-training.md:84-94`
- Example 3: `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\lessons\01-next-token-prediction-and-training.md:121-129`
- Example 4: `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\lessons\01-next-token-prediction-and-training.md:141-153`

Observed outputs matched the documented expected outputs:

1. Shifted context–target pairs: matched.
2. Softmax probabilities: `[0.665, 0.245, 0.09]` and `1.0`; matched.
3. Negative log-likelihood values: `0.8 0.223` and `0.2 1.609`; matched.
4. Loss trajectory: all eight documented rows matched.

### HTML and local-link checks

The generated lesson and referenced local HTML assets were parsed statically.

Results:

- No unclosed or mismatched HTML elements detected.
- No duplicate IDs detected in the lesson.
- All local `href` and `src` references resolved to existing files.
- The bibliography fragment `#1` resolved.
- The two visual iframe sources resolved.
- The stylesheet and course-index links resolved.
- No obvious malformed HTML or broken local links found.

## Browser and assistive-technology testing

No real browser, visual-screen, keyboard, or screen-reader test was performed. This was a static inspection only.

## Non-blocking improvements

- `D:\Users\LI_JKH\Notes\techical-lesson-notes\topics\llm-from-0-to-1\site\lessons\01-next-token-prediction-and-training.html:122` includes a MathJax CDN dependency. The raw escaped equations remain present as a fallback, but offline publication would not receive rendered equation typography.
- A future validation pass could run the publication through a local HTTP server and perform browser-based responsive, keyboard, focus, iframe, and screen-reader-oriented checks.