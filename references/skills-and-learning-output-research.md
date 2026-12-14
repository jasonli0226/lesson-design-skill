# Research notes: skills and learning-output design

Date: 2026-12-14

## Findings

### 1. Skills should be progressive and resource-backed

The Agent Skills specification defines a skill as a directory containing `SKILL.md`, with optional `references/`, `assets/`, and `scripts/` directories. It recommends keeping the main instruction file concise and loading detailed resources only when needed. This supports a small researcher/tutor workflow plus reusable templates rather than one very large skill.

Sources:

- [Agent Skills specification](https://agentskills.io/specification)
- [Claude Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)

### 2. Outline-first is a useful quality gate

The specification recommends beginning with a one-sentence task and a definition of a good result. For teaching content, this generalizes into an outline containing audience, outcomes, dependency order, evidence, and validation criteria before prose is drafted. The project now treats this as a required workflow gate.

### 3. Markdown source plus HTML publication is preferable to choosing only one

Markdown is easier to diff, review, cite, and maintain. HTML is better for the learner-facing presentation: semantic landmarks, responsive layout, figures, disclosure panels, accessible code blocks, navigation, and optional interaction. Therefore this project keeps Markdown canonical and publishes HTML when a polished interface is useful.

### 4. Reuse semantic HTML primitives before adding JavaScript

MDN documents `details` and `summary` as native disclosure widgets, useful for hints and answer keys. MDN documents `pre` and `code` as the semantic combination for code blocks. It also warns that preformatted visual diagrams need a text alternative. The template uses these primitives and treats JavaScript copy-to-clipboard as an enhancement rather than a requirement.

Sources:

- [MDN: details element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details)
- [MDN: pre element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/pre)
- [MDN: HTML accessibility basics](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/HTML)
- [WHATWG HTML Standard: grouping content](https://html.spec.whatwg.org/multipage/grouping-content.html)

## Decisions recorded

- Add an outline gate to both research and tutor workflows.
- Keep Markdown as canonical source and provide a reusable HTML template and stylesheet.
- Include code, expected output, practical exercises, hints, and answer disclosures in the lesson structure.
- Prefer self-authored Mermaid/SVG diagrams; use external images only with verified reuse rights, attribution, local fallback, and alt text.
