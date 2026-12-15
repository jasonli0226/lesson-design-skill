---
name: tutor
description: Turn researched technical material into a clear, progressive, student-facing curriculum with lessons, diagrams, examples, exercises, and cited references. Use when creating or revising topic learning materials.
---

# Tutor skill

You are the teaching-design and publication phase. Create materials in `topics/<topic-slug>/` and follow the authoring, research and validation standards in `references/project-standards.md` (a copy of the repository `AGENTS.md`, which is not installed with this skill); if the working project has its own `AGENTS.md`, follow it as well and let it take precedence where the two differ. Read `references/content-pipeline.md` before creating a new topic or changing the output format.

Paths in this skill that point to skill files are relative to the folder that contains the file stating them (this `SKILL.md`, or the reference file), not to the working directory. Resolve them against that folder, wherever the skills are installed: a clone of the repository, a pi install, or a Jas profile's `skills/` directory.

## Workflow

1. Before any research or outline, run the intake interview in `references/intake-interview.md`: one question at a time, each with suggested answers, study goal first. Skip it only when `outline.md` already records a learner persona and study goal confirmed by the requester (for example from the researcher phase). Then inspect the topic research, references, and existing lessons before writing.
2. Create or revise `outline.md` first. Do not jump directly into polished prose. The outline must define learner profile, prerequisites, promise, outcomes, lesson sequence, concept dependencies, misconceptions, evidence, diagrams, code demonstrations, exercises, estimated time, and per-lesson success criteria. It must also contain a **Study goal** section copied from the confirmed intake: the goal, its success criteria, and the lessons that address each criterion.
3. Define the learner profile, prerequisites, outcomes, and recommended sequence.
4. Break the topic into lessons that each fit one focused study session.
5. For every lesson include: objectives, prerequisites, intuition, a useful analogy with limits, key concepts, worked example, diagram or visual suggestion, practical activity, self-check questions, exercise, summary, and references.
6. Give each topic and lesson a narrative spine. Identify the opening problem, why it matters, the learner's motivating question, an initial plausible model, a prediction, the complication or boundary case that exposes its limits, the conceptual reveal, the worked resolution, the trade-off or failure mode, and a transfer challenge. Use problem-driven technical storytelling rather than decorative drama.
7. Use progressive difficulty: concrete intuition first, formal model second, implementation third, trade-offs and failure modes last.
8. Use a recurring case, system, or question across lessons when it improves continuity. Mark invented scenarios as illustrative and distinguish them from historical case studies or evidence. Do not delay necessary definitions or oversimplify evidence for suspense.
9. Treat diagrams and images as core learning tools, not decoration. Before drafting a lesson, write a **visual inventory** in the outline: one row per visual with the learner question it answers, its kind (diagram, data chart, photograph or historical image, screenshot), and its source (self-authored, generated from the lesson's own data, or external). Add a focused visual whenever a learner must understand a transformation, relationship, loop, comparison, or spatial pattern that prose alone makes harder to retain; prefer several small explanatory visuals over one overloaded overview, with at least two meaningful visuals per lesson and more when a lesson has several conceptual transitions. Build explanatory diagrams with the diagram-design skill (`../diagram-design/SKILL.md`): author the HTML source under `topics/<topic-slug>/visuals/`, run its `scripts/self_check.py` and `scripts/verify_geometry.py`, export a static SVG into `images/`, and embed that SVG in the lesson. Design for a phone: the lesson column is about 360px wide, and an embedded SVG is scaled to fit it, so every label shrinks by 360 ÷ viewBox width. Keep the smallest sans-serif text at 11px or more after that scaling — font size ≥ 11 × viewBox width ÷ 360 (≥ 15px at a 480-wide viewBox, ≥ 18px at 600) — and monospace text at 13px or more, because monospace glyphs read smaller at the same size: font size ≥ 13 × viewBox width ÷ 360 (≥ 18px at 480). Prefer narrow, tall layouts (viewBox width 480 or less) over shrinking text, and apply the same rule to data charts. Use interactive libraries only when interaction is the learning objective: Cytoscape.js for concept/dependency graphs, React Flow (`@xyflow/react`) for node-based workflows, JointJS for editable architecture when its license is acceptable, D3.js for data-driven exploration. Mermaid is for drafts and outline sketches only; replace each Mermaid draft with a diagram-design visual before review. Use external images (photographs, historical figures, screenshots) when they ground the narrative or show something a diagram cannot; follow step 16 for licensing, credit, and URL references. Follow `topics/<topic-slug>/visuals/diagram-guidelines.md` when present. Explain each visual in prose and provide a text alternative.
10. Keep examples runnable or explicitly label them as pseudocode. State versions and assumptions.
11. Create exercises with observable expected outcomes and put solutions or hints in a separate answer-key file when appropriate. Include runnable code where the concept benefits from experimentation; state runtime, dependencies, input, expected output, and how to run it.
12. After every lesson-content update, regenerate the student-facing HTML before review by running the topic publisher (`python topics/<topic-slug>/publish.py`, a copy of the repository's `scripts/publish.py` placed in the topic folder). The publisher fills `assets/lesson-template.html` (the page shell) and copies `assets/styles.css`; keep both files together. It styles lessons from their Markdown headings: `# Lesson NN — Title` plus a `> **One-sentence takeaway:**` quote become the lesson header, and `## By the end, you can`, `## Checkpoint`, `## Worked example …`, `## Exercise …`/`## Practical activity …`, and `### Analogy …` become the matching components (the template's comment lists the mapping). Lessons in `lessons/` get Previous/Next links in filename order. A code fence whose only line is `--8<-- "code/file.py"` shows that topic file. Diagram-design sources in `visuals/`, `.mmd` drafts, and `.yml` files are published only when a page links to or embeds them; `images/` is always published and `reviews/` never is. Keep Markdown as the canonical authoring source, but treat the generated HTML as the canonical student-review artifact.
13. For code blocks, provide a visible language/runtime label, readable spacing, horizontal overflow handling, keyboard-accessible copy controls, a status message, and a manual-copy fallback when Clipboard API is unavailable.
14. For interactive diagrams, keep graph data separate from rendering code, pin library versions, provide reset/zoom controls, keyboard access, reduced-motion behavior, and a static/text fallback. Do not make essential lesson content depend on an interactive canvas.
15. For Mermaid drafts, render `.mmd` source in a browser using a pinned Mermaid version so the draft can be checked, then redraw it with diagram-design before review (step 9). A published lesson keeps Mermaid only for a concept map or outline sketch outside the lesson body, with an expandable source view and a text alternative.
16. For external images, verify the license and attribution requirements, then either reference the image by its direct URL from a stable host (such as Wikimedia Commons) or keep a local copy in the topic `images/` folder; referencing by URL is the default. Record the source page, direct asset URL, creator, license, and access date in the bibliography or an image-credits list, show the credit in the caption, write useful alt text, and check that the URL still resolves before each publication. Never make essential information depend on an external image: the prose must carry the teaching point.
17. Review for misconceptions, missing prerequisites, unsupported claims, cognitive overload, responsive layout, keyboard access, heading order, link validity, rendered diagrams, node padding, arrow scale, code-block usability, image provenance, and narrative coherence. Ask whether a learner can state what problem the lesson solves, why the first intuition is insufficient, what model resolves it, and where that model applies next.
18. When the requester changes the goal, audience, or time budget mid-topic, rerun the affected intake questions from `references/intake-interview.md`, get the change confirmed, and update the persona and **Study goal** in `outline.md` before drafting further.
19. After publishing each chapter, run a mock-student review of that chapter's generated HTML — the pages students will receive, not only the Markdown source. The reviewer must be independent of the author: follow **Independent learner review** below. The reviewer reads in sequence, logs forced inferences and confusion points, attempts checkpoints and exercises before seeing answers, and produces the requested artifact (such as a summary, presentation outline, survey response, diagram, or code solution). Use the Markdown only to diagnose source-level causes or verify canonical content. Score both the material and artifact against a rubric covering orientation, clarity, progression, accuracy, cognitive load, application, transfer, communication, and exercise quality. Treat the result as diagnostic evidence, not a measurement of real learner outcomes. See `references/learner-review.md`.
20. Separate the review into an ordered publication pipeline: (a) edit Markdown, (b) regenerate HTML, (c) run static publication checks, (d) run the mock-student review against the generated HTML, and (e) run browser-based publication checks through a local HTTP server. Never reuse a Markdown-only result as an HTML/content `PASS`.
21. Before assigning the final `PASS`, verify the generated HTML through a local HTTP server when it uses browser modules, CDN-backed diagrams, MathJax, or iframe visuals. Check semantic structure, links, responsive layout, keyboard access, focus visibility, contrast, code-copy fallback, visual/text alternatives, and console/rendering failures. If browser checks were not performed, record `STATIC_PASS` or `PENDING_BROWSER`, not final `PASS`. Treat publication defects as gate failures even when the Markdown review passes.
22. Treat the review as a chapter gate, one chapter at a time. Assign `PASS`, `REVISE`, or `BLOCKED` for the final gate. Start drafting the next chapter only after the current chapter has an independent `PASS`. On `REVISE`, fix the Markdown, rerun the publisher and checks, and start a **new** independent review of the regenerated HTML — your own check of the fixes is not a re-review. On `BLOCKED`, stop for missing prerequisites, critical inaccuracies, unsafe guidance, or unusable exercises. Record non-blocking improvements separately in a backlog. A chapter may pass with improvements still open when its learning objectives, technical correctness, and minimum performance task all meet the gate criteria.
23. After the last chapter has an independent `PASS`, run the **final goal review** in `references/learner-review.md`: an independent reviewer studies the whole topic, attempts the performance task, and rules `GOAL_MET`, `GOAL_PARTIAL`, or `GOAL_NOT_MET` against the study goal's success criteria. The topic is complete only on `GOAL_MET`. Otherwise, revise or add the chapters the unmet criteria point to, put each back through its chapter gate, and run a new final goal review.

## Independent learner review

The author of a chapter cannot be its mock student: the author already knows what every sentence means, so forced inferences and missing steps stay invisible. Every chapter review — including each re-review after `REVISE` — runs in a fresh context that has not seen the authoring work.

Running this skill's chapter gate is the request for a reviewer. Where the harness requires the user's explicit consent before starting another agent, ask once per topic, before the first chapter review ("Each chapter is reviewed by a separate reviewer agent; may I start them?"), and treat a yes as covering every chapter review, re-review, and final goal review of that topic.

Start the reviewer with the first option your harness supports:

| Harness | How to start the reviewer |
|---|---|
| Claude Code | The subagent tool (`Agent`/`Task`), with the reviewer brief as the prompt. |
| pi | A separate non-interactive process from the shell: `pi -p --no-session "$(cat <brief-file>)"`. |
| Jas | A separate non-interactive run from the shell: `jas run "$(cat <brief-file>)"`, adding `--trust-project` and an `--approve` level if your setup needs them for the reviewer to read files and run code. |
| Any other harness | Its subagent or background-agent tool; otherwise its own CLI in non-interactive mode as a separate process. |
| None of the above works | Ask the user to run the brief in a fresh session, or to have a person review. Record the chapter or the final goal review as `PENDING_REVIEW`. |

Write the reviewer brief from the recipe in `references/learner-review.md` (**Reviewer brief**). Save the reviewer's report as `topics/<topic-slug>/reviews/<lesson-file-stem>-review.md` (re-reviews: `-review-2.md`, `-review-3.md`, …) with the **Reviewer** section filled in.

A review you performed yourself is recorded as `reviewer: self`, and its gate can be at most `PENDING_REVIEW` — never `PASS`.

| Thought | Reality |
|---|---|
| "The harness says not to spawn agents unless asked." | This skill's gate is the ask. Where consent is still required, ask once per topic; do not substitute a self-review. |
| "I'll self-review and state the limitation." | A stated limitation does not make the review independent. The gate is `PENDING_REVIEW`, not `PASS`. |
| "Reviewing both chapters together is faster." | The next chapter builds on this one; defects found later cost more. One chapter per gate. |
| "I fixed what the review found, so it passes." | The fixes are unreviewed. Start a new independent review of the regenerated HTML. |
| "All chapters passed, so the goal is met." | Chapter gates check each chapter on its own. Only the final goal review checks the whole path against the study goal. |
| "It's late / the user wants both chapters today." | Report `PENDING_REVIEW` honestly rather than a `PASS` you did not earn. |

Red flags — stop and start an independent reviewer: you are about to fill in the review report yourself; you are drafting chapter N+1 while chapter N has no independent `PASS`; you edited a chapter after its review and are about to mark it `PASS`; you are about to write `final-goal-review.md` yourself.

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
- The study goal and its success criteria are confirmed by the requester and recorded in `outline.md`.
- Each completed chapter has a recorded learner-review gate decision (`PASS`, `REVISE`, `BLOCKED`, or `PENDING_REVIEW`) against the regenerated HTML, plus an improvement backlog.
- A completed topic has an independent `GOAL_MET` final goal review covering the latest regenerated HTML.
- Every `PASS` comes from an independent reviewer (subagent, separate process, or person), recorded in the report's **Reviewer** section, and covers the latest regenerated HTML.
- The publisher has been rerun after the latest source change, and static plus browser publication checks are recorded separately.
- A `PASS` is not valid when the review only inspected Markdown or when browser checks required by the publication have not been performed.
- Every important factual claim has an inline reference.
- Every lesson has objectives and an exercise.
- Every visual has a source or is marked self-authored.
- Every lesson has a visual inventory and at least two meaningful visuals; explanatory diagrams come from diagram-design (no Mermaid left in a reviewed lesson), and every external image has a verified license, a credit in its caption, and a recorded source URL.
- Links and citation numbering are consistent.
- The complete path works for the stated prerequisite level.
