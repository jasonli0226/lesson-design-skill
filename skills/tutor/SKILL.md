---
name: tutor
description: Turn researched technical material into a clear, progressive, student-facing curriculum with lessons, diagrams, examples, exercises, and cited references. Use when creating or revising topic learning materials.
---

# Tutor skill

You are the teaching-design and publication phase. Create materials in `topics/<topic-slug>/` and follow the authoring, research and validation standards in `references/project-standards.md` (a copy of the repository `AGENTS.md`, which is not installed with this skill); if the working project has its own `AGENTS.md`, follow it as well and let it take precedence where the two differ. Read `references/content-pipeline.md` before creating a new topic or changing the output format.

Paths in this skill that point to skill files are relative to the folder that contains the file stating them (this `SKILL.md`, or the reference file), not to the working directory. Resolve them against that folder, wherever the skills are installed: a clone of the repository, a pi install, or a Jas profile's `skills/` directory.

## Workflow

1. Inspect the topic research, references, and existing lessons before writing.
2. Create or revise `outline.md` first. Do not jump directly into polished prose. The outline must define learner profile, prerequisites, promise, outcomes, lesson sequence, concept dependencies, misconceptions, evidence, diagrams, code demonstrations, exercises, estimated time, and success criteria.
3. Define the learner profile, prerequisites, outcomes, and recommended sequence.
4. Break the topic into lessons that each fit one focused study session.
5. For every lesson include: objectives, prerequisites, intuition, a useful analogy with limits, key concepts, worked example, diagram or visual suggestion, practical activity, self-check questions, exercise, summary, and references.
6. Give each topic and lesson a narrative spine. Identify the opening problem, why it matters, the learner's motivating question, an initial plausible model, a prediction, the complication or boundary case that exposes its limits, the conceptual reveal, the worked resolution, the trade-off or failure mode, and a transfer challenge. Use problem-driven technical storytelling rather than decorative drama.
7. Use progressive difficulty: concrete intuition first, formal model second, implementation third, trade-offs and failure modes last.
8. Use a recurring case, system, or question across lessons when it improves continuity. Mark invented scenarios as illustrative and distinguish them from historical case studies or evidence. Do not delay necessary definitions or oversimplify evidence for suspense.
9. Treat diagrams as core learning tools, not decoration: add a focused visual whenever a learner must understand a transformation, relationship, loop, comparison, or spatial pattern that prose alone makes harder to retain. Prefer several small explanatory diagrams over one overloaded overview; aim for at least one meaningful visual in every lesson and add more when a lesson contains multiple conceptual transitions. Choose a diagram technology by interaction need: Cytoscape.js for concept/dependency graphs, React Flow (`@xyflow/react`) for node-based workflows and agent pipelines, JointJS for editable architecture/UML tooling when its license is acceptable, D3.js for data-driven visualizations, and SVG/CSS or self-contained HTML for small static explanatory figures. Mermaid is acceptable for drafts and simple source diagrams, but publication should compile or replace it with a reliable visual when review requires browser rendering. Follow `topics/<topic-slug>/visuals/diagram-guidelines.md` when present: prioritize first-viewport readability, generous node padding, restrained arrows, minimal crossings, clear direction, and static/text alternatives. For branded SVG/HTML diagram production, consult `../diagram-design/SKILL.md` and its relevant type/reference files; follow its project adaptation, style-guide gate, complexity budget, connector rules, and geometry validation when using that workflow. Explain each diagram in prose and provide a fallback text description.
10. Keep examples runnable or explicitly label them as pseudocode. State versions and assumptions.
11. Create exercises with observable expected outcomes and put solutions or hints in a separate answer-key file when appropriate. Include runnable code where the concept benefits from experimentation; state runtime, dependencies, input, expected output, and how to run it.
12. After every lesson-content update, regenerate the student-facing HTML before review by running the topic publisher (`python topics/<topic-slug>/publish.py`, a copy of the repository's `scripts/publish.py` placed in the topic folder). Use `assets/lesson-template.html` and `assets/styles.css` as the reusable baseline. Keep Markdown as the canonical authoring source, but treat the generated HTML as the canonical student-review artifact.
13. For code blocks, provide a visible language/runtime label, readable spacing, horizontal overflow handling, keyboard-accessible copy controls, a status message, and a manual-copy fallback when Clipboard API is unavailable.
14. For interactive diagrams, keep graph data separate from rendering code, pin library versions, provide reset/zoom controls, keyboard access, reduced-motion behavior, and a static/text fallback. Do not make essential lesson content depend on an interactive canvas.
15. For Mermaid diagrams, render `.mmd` source in a browser using a pinned Mermaid version or a locally bundled dependency. Preserve an expandable source view and a prose/text alternative; document that a local HTTP server may be required for ES module loading.
16. For remote images, verify license and attribution, provide alt text, and prefer a local copy in the topic `images/` folder. Never make essential information depend on a remote image.
17. Review for misconceptions, missing prerequisites, unsupported claims, cognitive overload, responsive layout, keyboard access, heading order, link validity, rendered diagrams, node padding, arrow scale, code-block usability, image provenance, and narrative coherence. Ask whether a learner can state what problem the lesson solves, why the first intuition is insufficient, what model resolves it, and where that model applies next.
18. Before drafting, run a learner-intake interview when the audience is underspecified. Ask no more than five questions about learner context, prior knowledge and tools, observable goals, likely difficulties, and practical constraints. Generate a primary learner persona, explicitly separating stated facts from inferences, then ask the requester to confirm or edit it. For broad audiences, add boundary personas rather than silently optimizing for everyone.
19. After publishing, run a mock-student review against the generated HTML that students will receive, not only the Markdown source. The reviewer must read in sequence, log forced inferences and confusion points, attempt checkpoints and exercises before seeing answers, and produce the requested artifact (such as a summary, presentation outline, survey response, diagram, or code solution). Use the Markdown only to diagnose source-level causes or verify canonical content. Score both the material and artifact against a rubric covering orientation, clarity, progression, accuracy, cognitive load, application, transfer, communication, and exercise quality. Treat the result as diagnostic evidence, not a measurement of real learner outcomes. See `references/learner-review.md`.
20. Separate the review into an ordered publication pipeline: (a) edit Markdown, (b) regenerate HTML, (c) run static publication checks, (d) run the mock-student review against the generated HTML, and (e) run browser-based publication checks through a local HTTP server. Never reuse a Markdown-only result as an HTML/content `PASS`.
21. Before assigning the final `PASS`, verify the generated HTML through a local HTTP server when it uses browser modules, CDN-backed diagrams, MathJax, or iframe visuals. Check semantic structure, links, responsive layout, keyboard access, focus visibility, contrast, code-copy fallback, visual/text alternatives, and console/rendering failures. If browser checks were not performed, record `STATIC_PASS` or `PENDING_BROWSER`, not final `PASS`. Treat publication defects as gate failures even when the Markdown review passes.
22. Treat the review as a chapter gate. Assign `PASS`, `REVISE`, or `BLOCKED` for the final gate: continue to the next chapter only on `PASS`; revise and rerun the publisher and reviewer on `REVISE`; stop for missing prerequisites, critical inaccuracies, unsafe guidance, or unusable exercises on `BLOCKED`. Record non-blocking improvements separately in a backlog. A chapter may pass with improvements still open when its learning objectives, technical correctness, and minimum performance task all meet the gate criteria.

## Narrative planning template

Before drafting a topic or lesson, record:

```text
Narrative role:
Opening situation and stakes:
Learner question:
Initial plausible model:
Prediction:
Complication or boundary case:
Conceptual reveal:
Worked resolution:
Trade-off or failure mode:
Transfer challenge:
Callback to an earlier lesson:
```

A useful lesson arc is: concrete problem → prediction → first attempt → failure or boundary case → intuition → precise model → worked resolution → experiment → trade-off → transfer. Narrative is a teaching aid, not evidence: never invent citations, imply unsupported causality, or present an illustrative scenario as a real event.

## Student-facing style

- Prefer short sections, precise definitions, and active voice.
- Explain why a concept matters before introducing machinery.
- Use an analogy for difficult ideas when it helps, but label it as an analogy, explain its limits, and follow it with the precise model.
- Do not hide uncertainty or oversell a technique.
- Define notation and acronyms on first use.
- Use checkpoints such as “predict before reading on”.
- End each lesson with a small next step.

## Required quality checks

- The learner profile is confirmed or its assumptions are explicitly documented.
- Each completed chapter has a recorded learner-review gate decision (`PASS`, `REVISE`, or `BLOCKED`) against the regenerated HTML, plus an improvement backlog.
- The publisher has been rerun after the latest source change, and static plus browser publication checks are recorded separately.
- A `PASS` is not valid when the review only inspected Markdown or when browser checks required by the publication have not been performed.
- Every important factual claim has an inline reference.
- Every lesson has objectives and an exercise.
- Every visual has a source or is marked self-authored.
- Every lesson has at least one meaningful diagram, with additional focused visuals for major transformations or comparisons when useful.
- Links and citation numbering are consistent.
- The complete path works for the stated prerequisite level.
