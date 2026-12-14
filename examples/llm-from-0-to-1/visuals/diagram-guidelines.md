# Guidelines for readable learning diagrams

These guidelines are for student-facing diagrams in this course. They apply whether the final visual is static SVG, Cytoscape.js, React Flow, JointJS, or D3.js.

## 1. Design the explanation before the canvas

- Write the one-sentence takeaway first: what should the learner notice?
- Include only the nodes and edges needed for that takeaway.
- Choose a layout that matches the relationship: left-to-right for a process, top-to-bottom for hierarchy, radial only for a genuine hub-and-spoke structure.
- Split a dense graph into multiple views instead of shrinking one graph until labels are unreadable.
- Keep the lesson prose authoritative; the diagram is a compact aid, not the only explanation.

Microsoft's architecture guidance recommends choosing diagrams according to audience, purpose, and lifecycle stage rather than using one diagram for every question: [Create architecture design diagrams](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/design-diagrams).

## 2. Optimize for the first viewport

The default view should be understandable without zooming.

- Use a predictable canvas aspect ratio and a responsive `viewBox` for static SVG.
- Fit content with generous but consistent padding.
- Keep the primary labels large enough at the published width; do not rely on zoom to repair a cramped layout.
- Use a minimum container height for interactive diagrams.
- Re-fit after an iframe resize, font load, or orientation change.
- Disable wheel zoom for read-only diagrams unless exploration is itself a learning objective.
- If zoom exists, bound it and provide a visible reset/fit control.

Cytoscape.js provides `fit()` for fitting graph content and `resize()` for redrawing after a container changes size. React Flow provides `fitView`, `minZoom`, and `maxZoom`. JointJS provides `transformToFitContent` and `fitToContent`.

## 3. Use a clean graph grammar

- One node shape should have one meaning.
- Use color as a secondary cue; add labels, shape, or grouping so meaning is not color-only.
- Use arrows only when direction matters.
- Keep edges behind nodes and visually quieter than nodes.
- Minimize edge crossings; crossings make relationships harder to follow.
- Prefer horizontal or vertical edges for process diagrams.
- Use consistent node widths, corner radii, padding, and alignment.
- Keep labels inside nodes when short; move long explanations into captions or prose.
- Label relationship types only when the edge meaning is not obvious.

The node-link visualization literature identifies edge intersections, label overlap, and irregular routing as major readability problems. The FMC visualization guidance recommends horizontal/vertical edges and spacing that prevents overlap: [A Guide to Visualization Guidelines for Node-Link](https://cs.au.dk/~hjschulz/pdfs/ballweg16.pdf) and [FMC Visualization Guidelines](https://www.fmc-modeling.org/visualization_guidelines).

## 4. Make hierarchy and flow obvious

- Put prerequisites or inputs before dependent concepts.
- Use lanes or grouped regions for separate phases such as data, model, training, and inference.
- Reserve the strongest color for the current teaching focus.
- Use whitespace to separate conceptual groups instead of adding decorative borders everywhere.
- Give the reader a clear start point and end point.
- Avoid a layout that forces the eye to travel right-to-left without a strong reason.

## 5. Typography and accessibility

- Use short labels and define unfamiliar terms in nearby prose.
- Keep text horizontal whenever possible.
- Aim for at least 4.5:1 contrast for normal text and 3:1 for meaningful graphical objects.
- Do not communicate a category through color alone.
- Add an accessible title and description to SVG.
- Add a concise alt text plus a longer text alternative for complex graphs.
- Keep essential information outside hover states and canvas-only interactions.
- Test at narrow mobile width, normal desktop width, high zoom, and with reduced motion.

Accessibility references: [Harvard data visualization guidance](https://accessibility.huit.harvard.edu/data-viz-charts-graphs) and [Arizona accessible charts](https://accessibility.arizona.edu/documents-media/data-visualizations).

## 6. Library-specific defaults

### Static SVG / HTML

Use for small explanatory pipelines and overview maps. Prefer a responsive `viewBox`, explicit `max-width: 100%`, and a stable aspect ratio. This is the default for the first two chapters.

### Cytoscape.js

Use for concept, dependency, and relationship graphs. Start with a deterministic layout, call `fit()` after layout, observe container resize, bound or disable user zoom, and provide a list/table fallback.

### React Flow

Use for workflows and agent systems. Use `fitView`, set `minZoom`/`maxZoom`, avoid accidental wheel zoom, keep nodes large enough for labels, and expose reset/fit controls.

### JointJS

Use when users need editable architecture/UML behavior. Use fit-to-content methods, orthogonal or deliberately routed connectors, and review the MPL 2.0 community license versus JointJS+ licensing before shipping.

### D3.js

Use for data-driven charts, trees, attention maps, and custom layouts. Separate data, scales, layout, and rendering. Use responsive SVG and provide a table or prose summary for exact values.

## 7. Review checklist

Before publication, ask:

- Can a first-time learner state the diagram's takeaway in one sentence?
- Can all primary labels be read at the default viewport without zoom?
- Is the reading direction unambiguous?
- Are there unnecessary nodes, edges, colors, or decorations?
- Are crossings and label collisions absent?
- Does the layout work at 320px, 768px, and wide desktop widths?
- Does resizing preserve fit and readability?
- Is there a static or text fallback?
- Does the diagram still communicate with JavaScript disabled?
- Are source, license, and version recorded?
