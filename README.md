# Lesson design skill

A skill and workflow for building research-backed lessons and lectures with an agent. It takes a topic from learner intake through an outline, research, lesson writing, visuals, HTML publication and a review gate, with Markdown kept as the canonical source. It is built to work with both the pi coding agent and the Jas agent.

This repository is **private for now** and will be made public when it is ready.

## Workflow

1. **Learner intake.** When the audience is underspecified, run a short interview (at most five questions) and confirm a learner persona before planning.
2. **Outline gate.** Write `outline.md` (learner profile, prerequisites, outcomes, lesson sequence, misconceptions, planned evidence, exercises, success criteria) and agree it before drafting lesson prose.
3. **Ontology and sources.** Build a lightweight ontology (`ontology.yml`, concept map) with the researcher skill, then research claims from primary sources and record them in `references/bibliography.md` and `references/research-log.md`.
4. **Lesson writing.** The tutor skill writes numbered Markdown lessons: objectives, intuition, worked examples, activities, self-checks, exercises, summaries and references.
5. **Visuals.** Add diagrams (Mermaid, SVG, or self-contained HTML visuals), using the vendored `diagram-design` skill for branded diagrams.
6. **Publish HTML.** Regenerate the student-facing HTML site from the Markdown after every content change.
7. **Review gate.** Check the generated HTML: static publication checks, a mock-student review, and browser checks through a local HTTP server. A chapter moves on only on `PASS`; if browser checks were not run, the result is `STATIC_PASS` or `PENDING_BROWSER`, not `PASS`.

## Layout

```
AGENTS.md                 project instructions and standards
skills/tutor/             teaching design, lesson writing, publication and review
skills/researcher/        research, ontology and sources
skills/diagram-design/    vendored diagram skill (upstream: cathrynlavery/diagram-design, MIT)
.agents/skills/           symlinks to skills/*, so pi and Jas find them as project skills
package.json              pi package manifest ("pi": {"skills": ["./skills"]})
references/               background research on skills and learning output
scripts/publish.py        topic publisher (Markdown -> HTML)
examples/llm-from-0-to-1/ sample output from testing the workflow
```

`skills/` is the single source for both agents. Nothing under `.agents/skills/` is a copy; each entry is a symlink into `skills/`. The skill names are `tutor`, `researcher` and `diagram-design`.

## Use with pi

- **As a pi package:** `pi install git:github.com/jasonli0226/lesson-design-skill`, or from a local clone `pi install ./lesson-design-skill`. `package.json` declares `"pi": { "skills": ["./skills"] }`, the same packaging as `pi-slides-skill`. While the repo is private, the git install needs GitHub credentials that can read it.
- **As project skills:** when pi runs inside a clone of this repo, it also scans `.agents/skills/`, which links to the same `skills/`.
- **Manually:** copy `skills/tutor`, `skills/researcher` and `skills/diagram-design` into `~/.pi/agent/skills/`.
- Then ask for a lesson, or force one with `/skill:tutor`; run `/reload` after edits.

## Use with Jas

Jas reads project skills from `.agents/skills/` (and `.claude/skills/`) from the start folder up to the repo root, and user skills from the active profile's `~/.jas/profiles/<profile>/skills/`. It does not install pi packages and, in current versions, no longer reads `~/.agents/skills/`.

- **In this repo:** start Jas in a clone. It finds `tutor`, `researcher` and `diagram-design` through `.agents/skills/`, once the project is trusted.
- **In another project:** link or copy the three skill folders into that project's `.agents/skills/`:
  ```bash
  git clone https://github.com/jasonli0226/lesson-design-skill ~/lesson-design-skill
  mkdir -p .agents/skills
  for s in tutor researcher diagram-design; do ln -s ~/lesson-design-skill/skills/$s .agents/skills/$s; done
  ```
- **For every project:** do the same into `~/.jas/profiles/<profile>/skills/` (copies rather than links avoid Jas's warning about a user skill that resolves outside the Jas home).
- Then ask for a lesson, or run `/skill:tutor`. Run `/reload` after edits.

## Sample output

`examples/llm-from-0-to-1/` is sample output from testing this workflow, not part of the skill itself. It contains lessons 00 to 02, the outline, ontology, diagrams, visuals, references, reviews and the generated `site/`. It is kept as it came out of testing, including known issues, which will be handled during co-development.

## Known limitations

- `scripts/publish.py` is copied unchanged from the sample topic. It treats the folder it sits in as the topic root (`ROOT = Path(__file__).parent`) and reads the stylesheet from `Path(__file__).parents[2] / ".agents" / "skills" / "tutor" / "assets" / "styles.css"`. Run from `scripts/`, it looks for the stylesheet outside the repo and fails, and it would write `scripts/site/` rather than a topic's site. The sample's own copy, `examples/llm-from-0-to-1/publish.py`, does run in this layout: it finds the stylesheet through the `.agents/skills/tutor` symlink and regenerates the example's `site/`. Its output matched the committed sample pages apart from line endings (the committed HTML uses CRLF) and added `site/reviews/chapter-02-html-review.html`, which the committed site does not have. Making the publisher topic-agnostic is left for later co-development.
- The skills still refer to the original paths (`.agents/skills/...`, `topics/<topic-slug>/`). They were copied unchanged. The stylesheet path `.agents/skills/tutor/assets/styles.css` does resolve inside a clone of this repo, because `.agents/skills/tutor` links to `skills/tutor`.
- `skills/diagram-design/` declares `license: MIT` in its `SKILL.md` and names the upstream project `cathrynlavery/diagram-design`, but the snapshot has no LICENSE file for it. The upstream MIT license text and copyright notice should be added before this repo is made public.
