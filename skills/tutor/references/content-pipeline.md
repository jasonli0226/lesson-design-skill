# Research-to-lesson-to-HTML pipeline

## Recommendation

Keep Markdown as the canonical authoring format and publish HTML as the student-facing format.

Markdown is easier to diff, review, cite, and edit. HTML is better for a polished learning experience because it supports semantic structure, responsive layout, disclosure panels, figures, accessible code blocks, navigation, and optional interactive exercises. Do not make HTML the only source: generated HTML is harder to review and maintain.

## Required phases

### Phase 1 — Outline gate

Before research or prose, write `outline.md` containing:

- learner profile and prerequisites;
- one-sentence promise;
- learning outcomes;
- lesson sequence and dependency order;
- key concepts and misconceptions;
- planned evidence, diagrams, code demonstrations, and exercises;
- estimated time and success criteria;
- a lightweight ontology listing concepts, aliases, definitions, prerequisites, relationships, misconceptions, sources, and lesson coverage.

Do not draft the full lesson until the outline and ontology are coherent. If research changes the teaching sequence, revise the outline and record why.

### Phase 2 — Research gate

Research claims, diagrams, code APIs, and external images. Prefer primary and official sources. Record source URL, creator, publication date, access date, license, and the claim or asset supported. Never use an image merely because its URL is reachable; verify permission or use a clearly licensed source.

For external images, preserve the source page URL, direct asset URL, attribution, license, access date, and an alt-text description. Reference the direct URL from a stable host by default; keep a local copy in `images/` only when the host is unstable or offline material is required. Recheck external URLs before each publication.

### Phase 3 — Teaching draft

Write Markdown first. Every lesson should include objectives, prerequisites, intuition, formal or technical explanation, worked example, diagram, practical activity, self-check, exercise, summary, and references. Code must state language/runtime/version, dependencies, input, expected output, and how to run it.

### Phase 4 — HTML publication

Render Markdown into semantic HTML using the reusable template and stylesheet. For a reviewable local publication, keep the renderer dependency-light and document the exact runtime and regeneration command. Use:

- `main`, `article`, `nav`, `header`, and `footer` landmarks;
- real headings in a logical hierarchy;
- `figure` and `figcaption` for images and diagrams;
- `pre > code` for code, with a visible language/runtime label, readable overflow behavior, a keyboard-accessible copy affordance, a live status message, and a manual-copy fallback;
- `details > summary` for optional hints and answer keys;
- text alternatives for every visual;
- explanatory diagrams built with the diagram-design skill and embedded as static SVG sized so that, scaled to a 360px-wide column, sans-serif labels stay at least 11px and monospace labels at least 13px, with alt text and a prose explanation; Mermaid only in drafts, replaced before review;
- Interactive Cytoscape.js, React Flow, JointJS, or D3 visuals only when interaction adds learning value; keep graph/data input separate, pin versions, and provide static and text fallbacks;
- Apply the topic's `visuals/diagram-guidelines.md` when available: check first-viewport readability, generous node padding, restrained arrowheads, minimal crossings, and unambiguous reading direction;
- For branded SVG/HTML diagrams, consult `../../diagram-design/SKILL.md` (relative to this file) and its relevant type references; preserve its style-guide gate, complexity budget, orthogonal connector rules, and geometry validation requirements;
- visible focus styles and sufficient color contrast.

Do not put essential teaching content only inside JavaScript widgets or hover states.

### Phase 5 — Validation

Check Markdown links, citation numbering, image licenses, alt text, code syntax, responsive layout, keyboard navigation, heading order, contrast, and external URLs. Open the HTML through a local HTTP server (rather than relying only on `file://`) at narrow and wide widths. Verify Mermaid rendering with JavaScript enabled and verify the source/text fallback with JavaScript disabled. For interactive diagrams, verify zoom/reset, keyboard access, reduced motion, and fallback content. If HTML generation is unavailable, deliver valid Markdown and state that publication remains pending.
