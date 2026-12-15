# Lesson design skill

A skill and workflow for building research-backed lessons and lectures with an agent. It takes a topic from learner intake through an outline, research, lesson writing, visuals, HTML publication and a review gate, with Markdown kept as the canonical source. It is built to work with the pi coding agent, the Jas agent and Claude Code.

## Workflow

1. **Intake interview.** Before research or planning, the agent interviews the requester one question at a time, and every question comes with suggested answers to pick from (one recommended) or answer freely. The study goal comes first, then lesson level, study time, prior knowledge, learner context, depth, final project and practical constraints. There is no fixed number of questions, and anything the request already says is not asked again. The requester confirms a learner persona and a study goal with observable success criteria.
2. **Outline gate.** Write `outline.md` (learner profile, study goal and success criteria, prerequisites, outcomes, lesson sequence, misconceptions, planned evidence, exercises, per-lesson success criteria) and agree it before drafting lesson prose.
3. **Ontology and sources.** Build a lightweight ontology (`ontology.yml`, concept map) with the researcher skill, then research claims from primary sources and record them in `references/bibliography.md` and `references/research-log.md`.
4. **Lesson writing.** The tutor skill writes numbered Markdown lessons: objectives, intuition, worked examples, activities, self-checks, exercises, summaries and references.
5. **Visuals.** Plan a visual inventory per lesson and build explanatory diagrams with the vendored `diagram-design` skill (static SVG in the lesson skin, readable on a phone), plus generated charts and credited external images. Mermaid is for drafts only.
6. **Publish HTML.** Regenerate the student-facing HTML site from the Markdown after every content change.
7. **Review gate.** Check each chapter's generated HTML before drafting the next one: static publication checks, browser checks through a local HTTP server, and a mock-student review by an **independent reviewer**: a subagent in Claude Code, a separate `pi -p` or `jas run` process in pi and Jas, or a person. A chapter moves on only on `PASS`. If browser checks were not run, the result is `STATIC_PASS` or `PENDING_BROWSER`; if no independent review covered the latest HTML (including when the author reviewed it), the result is `PENDING_REVIEW`. None of these is `PASS`. After the last chapter passes, an independent **final goal review** studies the whole topic, attempts the performance task and rules `GOAL_MET`, `GOAL_PARTIAL` or `GOAL_NOT_MET` against the study goal; the topic is complete only on `GOAL_MET`.

## Layout

```
AGENTS.md                 project instructions and standards
skills/tutor/             teaching design, lesson writing, publication and review
skills/researcher/        research, ontology and sources
skills/diagram-design/    vendored diagram skill (upstream: cathrynlavery/diagram-design, MIT, see its LICENSE)
.agents/skills/           symlinks to skills/*, so pi and Jas find them as project skills
package.json              pi package manifest ("pi": {"skills": ["./skills"]})
.claude-plugin/            Claude Code plugin and marketplace manifests
references/               background research on skills and learning output
scripts/publish.py        topic publisher (Markdown -> HTML)
scripts/test_publish.py   regression tests for the publisher
```

`skills/` is the single source for both agents. Nothing under `.agents/skills/` is a copy; each entry is a symlink into `skills/`. The skill names are `tutor`, `researcher` and `diagram-design`.

## Use with pi

- **As a pi package:** `pi install git:github.com/jasonli0226/lesson-design-skill`, or from a local clone `pi install ./lesson-design-skill`. `package.json` declares `"pi": { "skills": ["./skills"] }`, the same packaging as `pi-slides-skill`.
- **As project skills:** when pi runs inside a clone of this repo, it also scans `.agents/skills/`, which links to the same `skills/`.
- **Manually:** copy `skills/tutor`, `skills/researcher` and `skills/diagram-design` into `~/.pi/agent/skills/`.
- Then ask for a lesson, or force one with `/skill:tutor`; run `/reload` after edits.

## Use with Claude Code

The repository is a Claude Code plugin (`lesson-design`) and its own marketplace (`lesson-design-skill`), defined in `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`. The plugin picks up the three skills from `skills/`.

- **Install:** inside Claude Code run
  ```
  /plugin marketplace add jasonli0226/lesson-design-skill
  /plugin install lesson-design@lesson-design-skill
  ```
  or from a shell: `claude plugin marketplace add jasonli0226/lesson-design-skill && claude plugin install lesson-design@lesson-design-skill`. From a local clone, pass the clone's path to `marketplace add` instead.
- **Use:** ask for a lesson, or invoke a skill directly with `/lesson-design:tutor`, `/lesson-design:researcher` or `/lesson-design:diagram-design`.
- **Update:** `/plugin marketplace update lesson-design-skill`. Bump `version` in both `.claude-plugin/plugin.json` and the plugin entry in `.claude-plugin/marketplace.json` when releasing, or Claude Code keeps the cached copy.
- **Try without installing:** `claude --plugin-dir /path/to/lesson-design-skill`.
- **Publishing a topic outside a clone:** the installed stylesheet lives in Claude Code's plugin cache, which the publisher does not search, so pass it explicitly with `--stylesheet` or `LESSON_STYLESHEET` (see Publishing). The tutor skill's folder is shown to the agent when the skill loads, and the stylesheet is `assets/styles.css` inside it.

## Use with Jas

Jas reads project skills from `.agents/skills/` (and `.claude/skills/`) from the start folder up to the repo root, and user skills from the active profile's `~/.jas/profiles/<profile>/skills/`. It does not install pi packages and, in current versions, no longer reads `~/.agents/skills/`.

- **In this repo:** start Jas in a clone. It finds `tutor`, `researcher` and `diagram-design` through `.agents/skills/`, once the project is trusted.
- **In another project (recommended for diagrams):** copy the three skill folders into that project's `.agents/skills/` with the installer:
  ```bash
  git clone https://github.com/jasonli0226/lesson-design-skill ~/lesson-design-skill
  ~/lesson-design-skill/scripts/install-jas.sh --project ~/projects/my-course
  ```
  Jas refuses every shell command that mentions a `~/.jas` path, so a skill installed in a profile cannot run its bundled scripts — diagram-design's `self_check.py`, `verify_geometry.py` and exporters among them. Project skills run normally. The installer marks each folder it writes, refuses to replace a skill folder it did not install, and needs no `jas` on `PATH`. Re-run it after `git pull` to update.
- **As a Jas profile (every project):** run the installer from a clone. Skills work this way, but their scripts cannot run (see above), so diagram checks and exports need the project install. Jas has no command that installs skills from a repository yet (`jas skill install` only handles the bundled `jas-run`; see [jas-agent#429](https://github.com/jasonli0226/jas-agent/issues/429)), so this repository ships one:
  ```bash
  git clone https://github.com/jasonli0226/lesson-design-skill ~/lesson-design-skill
  ~/lesson-design-skill/scripts/install-jas.sh
  jas profile use lesson-design
  ```
  It creates a standalone profile named `lesson-design` if it does not exist (pass `--profile NAME` to choose another), copies `tutor`, `researcher` and `diagram-design` into its `skills/` folder, and writes the project standards as the profile's `AGENTS.md`. It leaves other skills in the profile alone and refuses to overwrite an `AGENTS.md` it did not write. To use the profile for one session only, run `jas --profile lesson-design`. To update, `git pull` and run the installer again.

  The installer copies rather than symlinks, because a linked profile skill makes Jas warn that it "resolves outside your home". The three folders stay together in the same `skills/` directory, because the skills refer to each other and to their own files with paths relative to their own folder (for example `../diagram-design/SKILL.md` or `references/ontology-method.md`).
- Then ask for a lesson, or run `/skill:tutor`. Run `/reload` after edits.

### Skill file paths

References inside the skills to skill files are relative to the folder that contains the file stating them, so they resolve the same way in a clone, a pi install and a Jas profile. The repository `AGENTS.md` is not copied with a profile install, so its standards are also kept as `skills/tutor/references/project-standards.md`; the tutor and researcher skills point there, and `scripts/install-jas.sh` writes it as the Jas profile's `AGENTS.md`. Keep that copy in sync with `AGENTS.md`.

### Publishing

The publisher treats the folder it sits in as the topic root. It looks for the tutor stylesheet in this order:

1. `--stylesheet PATH`, or the `LESSON_STYLESHEET` environment variable (a CSS file, or a skills folder that contains `tutor/assets/styles.css`);
2. `styles.css` or `assets/styles.css` next to the publisher, if a stylesheet is bundled with it;
3. `skills/tutor/assets/styles.css` (or `.agents/skills/tutor/assets/styles.css`) in the publisher's folder or any folder above it, which covers a topic inside a clone;
4. the active Jas profile: `$JAS_HOME/profiles/<profile>/skills/tutor/assets/styles.css` (`JAS_HOME` defaults to `~/.jas`), then the profiles it extends. The profile is `JAS_PROFILE`, else the `profile` key in the global Jas config, else `default`.

If none is found it stops with a list of the paths it tried.

## Testing

To try the workflow end to end, ask the agent for a topic such as:

> A research-backed learning path from the foundations of language modeling to building and evaluating a small language model.

Output goes to `topics/<topic-slug>/` (see `AGENTS.md`). Generated topics are not committed to this repository.

The publisher and the Jas installer have regression tests (Python 3.10+, standard library only; the installer tests also need bash and use a stub `jas`, never your real `~/.jas`):

```bash
python3 -m unittest scripts/test_publish.py scripts/test_install_jas.py
```

## Known limitations

- `scripts/publish.py` treats the folder it sits in as the topic root (`ROOT = Path(__file__).parent`). Run in place, it would write `scripts/site/`, so copy it into the topic folder and publish with that copy. Making the publisher topic-agnostic is left for later co-development.
- `skills/diagram-design/references/onboarding.md` is upstream vendored text and still lists `.agents/skills/<skill-name>/` among the generic install locations of various agents. Those are install locations, not references to this repository's files, so they were left unchanged.

## License

MIT, see [LICENSE](LICENSE). The vendored `skills/diagram-design/` is also MIT, copyright Cathryn Lavery; its license is in [skills/diagram-design/LICENSE](skills/diagram-design/LICENSE).
