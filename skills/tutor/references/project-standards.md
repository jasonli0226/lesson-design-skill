<!-- Copied from the repository AGENTS.md so the standards travel with the skill
     when it is installed outside the repository (for example in a Jas profile).
     Keep this file in sync with AGENTS.md. -->

# Project instructions

## Purpose

This repository contains research-backed learning materials. Each topic should help a student move from first principles to practical competence.

## Directory conventions

- `skills/` — project-local Pi skills.
- `topics/<topic-slug>/` — one self-contained learning topic.
- `topics/<topic-slug>/lessons/` — numbered lessons in learning order.
- `topics/<topic-slug>/visuals/` — diagram-design HTML sources for lesson diagrams.
- `topics/<topic-slug>/diagrams/` — concept-map and draft sources (Mermaid allowed here).
- `topics/<topic-slug>/images/` — exported diagram SVGs, generated charts, and local copies of external images with attribution or license notes.
- `topics/<topic-slug>/references/` — bibliography, source notes, and research log.
- `topics/<topic-slug>/exercises/` — exercises, projects, and answer keys.
- `topics/<topic-slug>/code/` — runnable lesson code and data scripts.
- `topics/<topic-slug>/reviews/` — reviewer briefs, independent review reports, and reviewer scratch work (author-only; not published to the student site).

## Research standards

1. Prefer primary sources: original papers, official documentation, standards, and authoritative technical reports.
2. Every non-obvious factual claim must have an inline reference such as `[1]` linked to `references/bibliography.md`.
3. Record title, author or organization, publication date, URL, and access date for web sources.
4. Distinguish established facts, interpretations, and open questions.
5. Do not invent citations, statistics, quotations, or diagrams.
6. Cite image sources and licenses. Prefer self-authored diagrams built with the diagram-design skill and published as static SVG; use Mermaid only for drafts.
7. For external images, verify reuse rights, record the source page, direct asset URL, and access date, include attribution in the caption, and write useful alt text. Referencing the direct URL from a stable host is the default; keep a local copy when the host is unstable or offline material is required.
8. When sources disagree, explain the disagreement rather than silently choosing one.

## Authoring and output standards

- Before research or planning, run the intake interview (the tutor skill's `references/intake-interview.md`): every question offers suggested answers, the study goal comes first, and the requester confirms the persona and study goal.
- Create and review `outline.md` before drafting full lesson prose.
- Keep Markdown as the canonical, reviewable source; publish HTML for the student-facing experience when requested.
- Reuse the tutor skill template and stylesheet rather than inventing one-off UI components.
- Provide runnable code and practical exercises when they improve understanding; state runtime, dependencies, inputs, and expected outputs.

## Teaching standards

- State learning objectives and prerequisites at the start of each lesson.
- Introduce intuition before notation and implementation details.
- Use a concrete analogy when it reduces cognitive load, then state where the analogy breaks and replace it with the precise technical model.
- Use concrete examples, small experiments, diagrams, and checkpoints.
- Define new terms on first use.
- End lessons with a summary, self-check questions, and an exercise.
- Keep lessons independently readable, while linking forward and backward.
- Label generated or illustrative content clearly.

## Validation checklist

Before considering a topic complete:

- Check links and citation numbering.
- Check that diagrams render and have a text explanation. For branded SVG/HTML diagrams, consult `../../diagram-design/SKILL.md` (relative to this file) and apply its style-guide, complexity-budget, connector, and geometry-validation rules.
- Check that code examples are syntactically plausible and explain required versions.
- Check that exercises have observable expected outcomes.
- Check that the learning path has a sensible prerequisite order.
- If HTML is published, check semantic landmarks, heading order, keyboard access, focus visibility, responsive layout, contrast, image alt text, code-block copy fallback, and Mermaid rendering plus source/text fallback.
- Review the publication through a local HTTP server when browser modules or CDN-backed diagram rendering are used; do not validate only with `file://`.
- Have each chapter's generated HTML reviewed by an independent mock student (a fresh agent context or a person, never the author) before drafting the next chapter, and again after every revision. See the tutor skill's "Independent learner review".
- Check the study goal's success criteria with an independent final goal review after the last chapter passes; the topic is complete only on `GOAL_MET`. See **Final goal review** in the tutor skill's `references/learner-review.md`.
