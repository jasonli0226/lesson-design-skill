# Diagram toolkit research and design rules

## Goal

These diagrams are for reading and learning, not editing. The default experience is **fit-to-content, readable at page width, and low interaction**. Users should not need to zoom to understand the primary components.

## Library selection

| Need | Library | Publication policy |
|---|---|---|
| Concept, prerequisite, and dependency graphs | Cytoscape.js | Fit on load; bounded or disabled user zoom; select/highlight only; provide list fallback |
| AI-agent workflows and node-edge processes | React Flow / `@xyflow/react` | Use `fitView`; set `minZoom`/`maxZoom`; disable wheel zoom unless exploration is the lesson objective |
| Editable system architecture/UML | JointJS | Use `transformToFitContent`/`fitToContent`; review MPL 2.0 versus JointJS+ licensing before adoption |
| Charts, trees, attention maps, and custom data visuals | D3.js | Prefer responsive SVG `viewBox`; use explicit scale/layout; add labels and a table/text alternative |
| Small static pipeline | Semantic HTML/SVG | Prefer when interaction adds no learning value |

## Read-only viewport policy

1. Establish a responsive container with a minimum usable height.
2. Compute layout before the first paint when possible.
3. Fit all content with consistent padding.
4. Keep primary labels readable at the initial viewport.
5. Disable wheel zoom by default for instructional diagrams.
6. If zoom is needed, bound it and provide visible reset/fit controls.
7. Re-run resize/fit after a container resize, orientation change, or font load.
8. Never hide essential explanation in hover, selection, or a canvas-only label.

## Current Cytoscape implementation

`concept-map.html` uses Cytoscape.js 3.35.1. It should use `cy.fit()` after layout, `userZoomingEnabled: false`, a `ResizeObserver`, and selection highlighting. The text list below the graph is the non-canvas alternative.

Cytoscape references:

- https://js.cytoscape.org/
- https://github.com/cytoscape/cytoscape.js/blob/master/documentation/md/core/fit.md
- https://github.com/cytoscape/cytoscape.js/blob/master/documentation/md/core/resize.md

## Review checklist

- Can a learner identify every primary node at the default viewport?
- Does the diagram remain legible at 320px, 768px, and wide desktop widths?
- Does resizing the iframe preserve the fit?
- Is there a visible text/list alternative?
- Does keyboard focus work for buttons and links?
- Is zoom disabled or bounded according to the lesson purpose?
- Is the library version pinned and its license recorded?
- Does the lesson still work when JavaScript or the CDN is unavailable?
