# Interactive visuals

The course uses a diagram library according to the visual need rather than forcing every diagram into one format. See [diagram-guidelines.md](diagram-guidelines.md) for the research-backed layout, scaling, accessibility, and review rules.

| Visual | Current implementation | Reason |
|---|---|---|
| `concept-map.html` | Cytoscape.js 3.35.1 via pinned CDN URL | Graph relationships, selection, zoom, and reset |
| `tokenization-pipeline.html` | Interactive-friendly HTML/CSS prototype | Retained as a prototype; the chapters publish the more stable `images/tokenization-pipeline.svg` |
| Future agent workflows | React Flow / `@xyflow/react` | Interactive node-and-edge workflows |
| Future architecture editors | JointJS | Editable architecture/UML tooling, subject to license review |
| Future charts and attention views | D3.js | Data-driven custom visualizations |

Every interactive visual must provide a text alternative and must not contain essential lesson information that is unavailable in the lesson Markdown.

For local review, use:

```bash
python -m http.server 8000 --directory topics/llm-from-0-to-1/site
```
