# Intake interview with suggested answers and a goal gate

Date: 2026-12-15. Status: draft, awaiting approval.

## Intent

Before any research or outline, the agent interviews the requester in depth. Every question comes with agent-suggested answers the requester can pick from. The study goal is the anchor: it is asked first, recorded in the outline with checkable criteria, and verified by an independent final review once the topic is complete.

Why: the current intake allows at most five open questions, so decisions such as study length, lesson level and the study goal get made by the agent instead of the requester. The intake is also written twice (researcher and tutor), which made the handoff between the two skills unclear in the 2026-12-15 test run.

## Goals

- One shared interview protocol in `skills/tutor/references/intake-interview.md`, used by both researcher and tutor.
- Every interview question offers 3–4 concrete options tailored to the topic, one marked recommended, plus a free-text "other".
- No fixed cap on the number of questions. The interview ends when every answer that would change the outline is known.
- Study goal recorded in `outline.md` with observable success criteria.
- An independent final topic review that rules on whether the goal was achieved.

## Non-goals

- No new skill. The interview is a reference file, not callable on its own.
- No change to the chapter gate statuses (`PASS`, `REVISE`, `BLOCKED`, `PENDING_*`).

## Anti-goals

- An interview that asks what the request or the project already answers.
- Generic options that ignore the topic (for example "beginner / intermediate / advanced" with no description of what each means for this topic).
- A final review performed by the author.

## Approaches considered

- **A. Shared reference file (chosen).** One protocol, both skills point to it. Removes the duplication.
- B. Separate `intake` skill. Callable alone, but adds a fourth skill and another inter-skill handoff, which is where the last test run broke down.
- C. Patch both SKILL.md files. Quickest, but keeps two copies that will drift.

## Design

### `skills/tutor/references/intake-interview.md` (new)

- **When:** at the start of a new topic, before research or `outline.md`. Skip questions the request already answers and state the assumed answer instead.
- **How to ask:** one question at a time. Each question has 3–4 options written for this topic, with a one-line trade-off each, the recommended one first and labelled, plus "other". In Claude Code use `AskUserQuestion`. In pi, Jas, or any harness without a choice tool, print a numbered list and accept a number or free text.
- **Question bank, in order** (adapt wording to the topic; skip any already answered):
  1. Study goal: what the learner should be able to do when finished (observable action). Asked first.
  2. Lesson level: options described concretely for this topic.
  3. Time: total study hours, and session length.
  4. Prior knowledge and tools.
  5. Learner context: who and where the material is used.
  6. Depth vs breadth.
  7. Final project or performance task shape.
  8. Practical constraints: runtime, hardware, language, accessibility, delivery format.
  Follow-up questions are allowed when an answer opens a new decision.
- **Output:** the persona (moved from `learner-review.md`, fields unchanged, stated facts separate from inferences) plus a **Study goal** block: the goal statement and 3–5 observable success criteria. The requester confirms both before research starts.

### `outline.md`

Gains a required **Study goal** section copied from the confirmed intake: goal, success criteria, and which lessons address each criterion.

### Chapter reviews

The reviewer brief adds the study-goal criteria. Each chapter report notes which criteria the chapter advances. This is informational and does not change the chapter gate.

### Final topic review (new)

After the last chapter passes, start one more independent reviewer (same harness rules as chapter reviews). It reads the whole published topic, attempts the performance task, and rules on each success criterion. Verdict: `GOAL_MET`, `GOAL_PARTIAL`, or `GOAL_NOT_MET`, saved as `reviews/final-goal-review.md`. A topic is complete only on `GOAL_MET`. On the other verdicts, revise the affected chapters (each revised chapter goes back through its chapter gate), then rerun the final review.

### File changes

- New: `skills/tutor/references/intake-interview.md`.
- `skills/tutor/references/learner-review.md`: remove the intake section (point to the new file), add goal criteria to the reviewer brief and report, add the final goal review brief and template.
- `skills/tutor/SKILL.md`: step 18 points to the interview file; step 15 lists Study goal in the outline; add the final topic review step.
- `skills/researcher/SKILL.md`: step 1 points to the interview file; deliverable lists the study goal.
- `README.md`: workflow steps 1 and 7 updated.
- `skills/tutor/references/project-standards.md` and `AGENTS.md`: add the final goal check to the validation checklist.

## Left to the builder

Exact option wording examples in the interview file, and the final review report layout.
