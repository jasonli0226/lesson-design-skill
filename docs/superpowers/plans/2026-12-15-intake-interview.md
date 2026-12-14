# Intake Interview and Goal Gate Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the duplicated five-question intake with one shared interview protocol that offers suggested answers for every question, records a study goal in the outline, and checks that goal in an independent final topic review.

**Architecture:** Documentation-only change to the skills. A new reference file `skills/tutor/references/intake-interview.md` holds the interview. Researcher and tutor point to it. `learner-review.md` gains goal criteria in the chapter brief and a new final goal review.

**Tech Stack:** Markdown skill files (pi, Jas, Claude Code). No code changes.

**Spec:** `docs/superpowers/specs/2026-12-15-intake-interview-design.md`

## Global Constraints

- Skills must work in pi, Jas and Claude Code: Claude Code uses `AskUserQuestion`; other harnesses print a numbered list and accept a number or free text.
- Each question: 3–4 options written for the topic, one-line trade-off each, recommended option first and labelled "(Recommended)", plus "other".
- No fixed cap on interview questions. Skip questions the request already answers and state the assumed answer.
- Study goal is asked first and has 3–5 observable success criteria.
- Final verdicts are exactly `GOAL_MET`, `GOAL_PARTIAL`, `GOAL_NOT_MET`; report at `reviews/final-goal-review.md`. Topic complete only on `GOAL_MET`.
- Chapter gate statuses are unchanged; goal notes in chapter reviews are informational.
- `skills/tutor/references/project-standards.md` stays in sync with `AGENTS.md` (only its header comment and the diagram-design path differ).
- Write in plain, full sentences; match the existing tone of the skill files.

## Review Focus

- Request already states goal, level, or time: interview must skip those and state the assumed answer, not re-ask.
- Harness without a choice tool (pi, Jas): the numbered-list fallback must be described clearly enough to follow.
- Requester answers "other" or free text: follow-up questions must be allowed.
- Final review run by the author: must be capped like chapter reviews (`PENDING_REVIEW`), never `GOAL_MET`.
- `GOAL_PARTIAL` / `GOAL_NOT_MET`: revised chapters must go back through their chapter gate before the final review reruns.

Task 4's behaviour test checks the first and third; the grep checks in Tasks 1–3 check the others.

---

### Task 1: Interview protocol file

**Files:**
- Create: `skills/tutor/references/intake-interview.md`
- Modify: `skills/tutor/references/learner-review.md:1-25` (title and intake section)

- [ ] **Step 1: Write `intake-interview.md`** with sections: `# Intake interview`, `## When to run`, `## How to ask` (one question at a time; options rule; `AskUserQuestion` vs numbered list, with a short example of the numbered-list form for a sample topic), `## Question bank` (the eight questions in the spec's order, each with what the options should vary and one topic-specific example of good options for the level question), `## Follow-ups and stopping` (follow-ups allowed; stop when every answer that would change the outline is known), `## Output` (persona fields moved verbatim from `learner-review.md`, boundary-persona paragraph, plus the **Study goal** block: goal statement, 3–5 observable success criteria; requester confirms both before research).

- [ ] **Step 2: Edit `learner-review.md`.** Retitle to `# Mock-student review`. Replace the intake section with one line pointing to `intake-interview.md` for the interview and persona.

- [ ] **Step 3: Verify**

Run: `grep -c "AskUserQuestion\|(Recommended)\|Study goal" skills/tutor/references/intake-interview.md; grep -n "no more than five" skills/ -r`
Expected: first count ≥ 3; second grep has no output.

- [ ] **Step 4: Commit**

```bash
git add skills/tutor/references/
git commit -m "feat: shared intake interview with suggested answers"
```

### Task 2: Point both skills at the interview

**Files:**
- Modify: `skills/researcher/SKILL.md:12` (step 1), Deliverable list
- Modify: `skills/tutor/SKILL.md:15` (outline step), `:31` (step 18), Required quality checks
- Modify: `README.md` workflow step 1

- [ ] **Step 1: Researcher step 1** becomes: run the intake interview in `../tutor/references/intake-interview.md` before research, unless already done for this topic; use its confirmed persona and study goal. Deliverable list: "Learner persona, study goal and success criteria, assumptions, performance task".
- [ ] **Step 2: Tutor step 2** adds "study goal with success criteria mapped to lessons" to the outline fields. **Step 18** becomes: run the interview in `references/intake-interview.md` before the outline unless the researcher phase already did; move step 18's position note so it is clear it happens first. Required quality checks: "The study goal and success criteria are confirmed by the requester and recorded in `outline.md`."
- [ ] **Step 3: README step 1** rewritten: interview with suggested answers, goal first, no fixed question limit, persona and study goal confirmed before planning.
- [ ] **Step 4: Verify**

Run: `grep -n "intake-interview.md" skills/researcher/SKILL.md skills/tutor/SKILL.md; grep -n "at most five" README.md`
Expected: one or more hits in each SKILL.md; no README hit.

- [ ] **Step 5: Commit** `feat: researcher and tutor use the shared intake interview`

### Task 3: Goal criteria in reviews and the final goal review

**Files:**
- Modify: `skills/tutor/references/learner-review.md` (Reviewer brief, Review report, new section)
- Modify: `skills/tutor/SKILL.md` (new step after step 22, Required quality checks, red-flag table)
- Modify: `AGENTS.md` and `skills/tutor/references/project-standards.md` validation checklist
- Modify: `README.md` workflow step 7

- [ ] **Step 1: Chapter brief and report.** Brief part 2 adds the study goal and success criteria. Report template gains `## Study goal progress` (which criteria this chapter advances; informational, not a gate input).
- [ ] **Step 2: Add `## Final goal review`** to `learner-review.md`: when (after the last chapter's independent `PASS`), who (independent, same harness table as chapter reviews), brief contents (role, persona, study goal and criteria, all chapter HTML paths, the topic performance task, forbidden sources as in chapter brief part 4, output path `reviews/final-goal-review.md`, re-reviews `-2`, `-3`), verdict definitions for `GOAL_MET` / `GOAL_PARTIAL` / `GOAL_NOT_MET` with per-criterion evidence, and a short report template. Self-review caps at `PENDING_REVIEW`.
- [ ] **Step 3: Tutor SKILL.md.** New step 23: run the final goal review; topic complete only on `GOAL_MET`; otherwise revise affected chapters, put each back through its chapter gate, then rerun. Required quality checks: "A completed topic has an independent `GOAL_MET` final goal review covering the latest HTML." Red-flag table row: "All chapters passed, so the goal is met." → "Chapter passes check each chapter; only the final goal review checks the whole path against the goal."
- [ ] **Step 4: Checklists.** Add to `AGENTS.md` and `project-standards.md` validation checklist: "Check the study goal's success criteria with an independent final goal review; the topic is complete only on `GOAL_MET`." README step 7 gets one sentence on the final goal review.
- [ ] **Step 5: Verify**

Run: `grep -c "GOAL_MET" skills/tutor/SKILL.md skills/tutor/references/learner-review.md AGENTS.md README.md; diff AGENTS.md skills/tutor/references/project-standards.md`
Expected: every count ≥ 1; diff shows only the header comment and diagram-design path lines.

- [ ] **Step 6: Commit** `feat: final goal review checks the study goal`

### Task 4: Behaviour test and version bump

**Files:**
- Modify: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `package.json` (version `0.4.0`)

- [ ] **Step 1: Behaviour test.** Start 2 fresh subagents with the tutor skill path and the request "Make lessons teaching Git to my team." (one variant adds "They are designers, about 6 hours total"). Tell each to output only its first two interview turns as text, not to call tools beyond reading files. Pass if each: asks the study goal first, gives 3–4 topic-specific options with one marked recommended plus "other", and the second variant does not re-ask total time or learner context but states the assumed answers.
- [ ] **Step 2:** If a check fails, tighten the wording in `intake-interview.md` and rerun Step 1.
- [ ] **Step 3: Bump version** to `0.4.0` in all three manifests.

Run: `grep -n '"version"' .claude-plugin/*.json package.json`
Expected: all show `0.4.0`.

- [ ] **Step 4: Commit** `chore: bump version to 0.4.0`
