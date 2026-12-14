# Mock-student review

Use this protocol when a topic has a substantial draft. The learner persona and study goal it reviews against come from the intake interview in `intake-interview.md`, confirmed by the requester and recorded in `outline.md`.

## Mock-student protocol

Review the generated student-facing HTML as the primary artifact. The Markdown remains the canonical authoring source and may be consulted to diagnose a problem, but a chapter cannot receive a publication-ready `PASS` from Markdown alone. Use this order: update Markdown → regenerate HTML → run static publication checks → review the HTML as a mock student → run browser publication checks. Regenerate HTML after every content update before starting the review. If the HTML uses browser modules, CDN-backed diagrams, MathJax, or iframe visuals, serve it over local HTTP and verify that the student-facing experience renders.

The reviewer should:

1. State what the persona expects to learn.
2. Read the material in order without silently supplying expert knowledge.
3. Log every forced inference, undefined term, abrupt transition, and confusing instruction.
4. Predict answers before reading explanations where checkpoints invite prediction.
5. Attempt exercises before viewing hints or answer keys.
6. Produce an artifact appropriate to the outcome: a summary, explanation, presentation outline, survey response, diagram, code solution, or design decision.
7. Score the material and artifact separately.
8. List misconceptions, unresolved questions, confidence, and suggested revisions.

The reviewer must not treat fluent prose or recognition of the explanation as evidence of mastery. Prefer application, transfer, and communication tasks.

## Reviewer brief

The reviewer is a fresh agent context or a person who did not write the chapter (see **Independent learner review** in `../SKILL.md`). It knows only what the brief gives it. Write the brief as a file (for example `reviews/<lesson-file-stem>-brief.md`) so the same text can be passed to a subagent tool, `pi -p`, `jas run`, or a person.

The brief contains these parts, in this order:

1. **Role.** "You are a mock student for one chapter. You did not write it. Review it using the protocol in `<absolute path to this file>`."
2. **Persona and study goal.** The confirmed learner persona, copied from `outline.md`: explicit facts and labelled inferences. Add the study goal and its success criteria from the outline's **Study goal** section, and ask the reviewer to note which criteria this chapter advances.
3. **Chapter.** The absolute path or local URL of the chapter's generated HTML page, and the paths of earlier chapters' HTML it may consult as the learner would.
4. **Order of work.** Read the chapter in order; attempt each checkpoint and exercise before opening its hints, `<details>` answers, or the answer key; only then open the answer key at `<path>`. Run the chapter's code if the stated runtime is available, and report any output that differs from the stated expected output. Name a scratch folder for the reviewer's own files (for example `reviews/scratch/`) and tell it not to read the topic's Markdown sources, solution files, earlier reviews, or any session or scratch files it did not create.
5. **Performance task.** The chapter-level artifact the reviewer must produce, with its success criteria.
6. **Output.** Write the report to `<absolute path>/reviews/<lesson-file-stem>-review.md` (for a re-review, `-review-2.md`, `-review-3.md`, … so earlier reports are kept) using the **Review report** template below, and fill in the **Reviewer** section. Reply with the gate decision and the report path.

The brief does not include the chapter's Markdown, the author's notes, a summary of the chapter, or known issues. The reviewer must meet the chapter the way a student does.

For a re-review after `REVISE`, write a new brief for the regenerated HTML and start a new reviewer. Number the files so the earlier report is kept (`<lesson-file-stem>-review-2.md`, `-brief-2.md`, and so on). The earlier report may be listed as context only after the new reviewer has finished its own read-through.

## Scoring rubric

Use 1–5 scores and include evidence for every score:

| Category | Review question |
|---|---|
| Orientation | Can the learner identify the purpose, prerequisites, and expected outcome? |
| Conceptual clarity | Are terms, mental models, and distinctions understandable? |
| Progression | Does the lesson avoid unjustified conceptual jumps? |
| Accuracy | Are claims, examples, code, and diagrams technically correct? |
| Cognitive load | Is the amount and sequencing of new information manageable? |
| Application | Can the learner use the idea in a familiar exercise? |
| Transfer | Can the learner apply it to a new but related situation? |
| Communication | Can the learner explain it accurately to the intended audience? |
| Exercise quality | Are instructions, inputs, outputs, and difficulty appropriate? |

Also record the artifact's:

- accuracy;
- completeness;
- reasoning or evidence;
- structure and audience awareness;
- transfer beyond the lesson's examples.

A numerical score is diagnostic, not empirical evidence of real learner performance. For important material, validate with an actual learner or an independent person unfamiliar with the source material.

## Chapter gate

Use the review to make a release decision, not merely to calculate an average. Record separate statuses for `content`, `static publication`, and `browser publication`; the overall chapter status is the least-complete of these gates.

Use `STATIC_PASS` when source and generated HTML pass static inspection but no real browser check was performed. Use `PENDING_BROWSER` when the content and static checks pass but browser verification is still outstanding. Use `PENDING_REVIEW` when no independent mock-student review has covered the latest generated HTML, including when the only review was performed by the author (`reviewer: self`). None of these statuses is a final `PASS`.

- **PASS** — The learner can achieve the stated minimum outcomes in the generated HTML; no critical accuracy, prerequisite, accessibility, rendering, navigation, or exercise defects remain. Non-blocking improvements may remain in the backlog.
- **REVISE** — The chapter is broadly sound, but one or more important objectives, explanations, exercises, or transfer tasks need improvement. Update the content and run the reviewer again.
- **BLOCKED** — Do not advance. The chapter has a critical factual error, missing prerequisite, unsafe or misleading guidance, unusable code or exercise, a publication defect, or a failure that prevents the learner from completing the minimum performance task. Fix the blocker and rerun the full review.

Do not use the numerical average as the gate by itself. A high average cannot override a critical error. Minimum gate evidence should include:

1. the learner can state the chapter's purpose and prerequisites;
2. the learner can complete or make meaningful progress on the minimum exercise;
3. the learner artifact is accurate enough for the stated audience;
4. the chapter's key claims, code, diagrams, and links pass technical and publication checks;
5. no unresolved blocker is present;
6. the generated HTML has been regenerated from the latest Markdown and passes local publication checks.

Record non-blocking findings in an improvement backlog with priority, rationale, and a suggested future revision. A later improvement may trigger another review, but it does not invalidate an earlier `PASS` unless it changes the learning objectives, prerequisites, core explanation, or assessment.

## Review report

```markdown
# Student review

## Reviewer
- Independence: subagent | separate process | person | self
- Started with: (tool or command, e.g. Agent tool, `pi -p --no-session`, `jas run`)
- Context given: (brief path; confirm it excluded Markdown and author notes)
- HTML reviewed: (path or URL, and when it was generated)

## Persona and task
- Profile:
- Explicit facts:
- Inferences:
- Performance task:
- Success criteria:

## Scores
| Category | Score | Evidence |
|---|---:|---|

## Confusion log
1. Location:
   - Expected understanding:
   - Observed problem:
   - Likely misconception:
   - Suggested revision:

## Student-produced artifact

## Study goal progress
(Which success criteria this chapter advances, and how. Informational; not a gate input.)

## Misconceptions and unanswered questions

## Confidence and limitations

## Gate decision
- PASS (only when Independence is not `self`)
- REVISE
- BLOCKED
- PENDING_REVIEW

## Improvement backlog
| Priority | Finding | Rationale | Suggested revision | Re-review required? |
|---|---|---|---|---|

## Recommendation
- Proceed to next chapter
- Revise and re-review
- Stop and resolve blocker
```

## Final goal review

Chapter gates check one chapter at a time. Only the final goal review checks the whole learning path against the study goal the requester confirmed at intake (see `intake-interview.md`).

**When.** After the last chapter has an independent `PASS`, and again after any revision it triggers.

**Who.** An independent reviewer, started the same way as a chapter reviewer (see **Independent learner review** in `../SKILL.md`). A final review performed by the author is recorded as `reviewer: self` and always records the verdict `PENDING_REVIEW`, never `GOAL_MET`, `GOAL_PARTIAL`, or `GOAL_NOT_MET`; list any gaps it found under **Gaps across chapters**.

**Brief.** Write it as `reviews/final-goal-brief.md` (re-reviews: `final-goal-brief-2.md`, `-3.md`, …, so earlier briefs are kept) with these parts, in this order:

1. **Role.** "You are a mock student who has studied the whole topic. You did not write it. Judge whether the study goal is met, using the **Final goal review** protocol in `<absolute path to this file>`."
2. **Persona and study goal.** The confirmed persona, the goal, and every success criterion, copied from `outline.md`.
3. **Topic.** The absolute paths or local URLs of every chapter's generated HTML, in order.
4. **Order of work.** Study the chapters in order as the persona would, then attempt the topic's performance task. Do not open answer keys or solution pages until the attempt is finished; knowledge found only in an answer key counts as a gap, not as taught. Apply the same source rules as chapter brief part 4: a scratch folder for the reviewer's own files, and no Markdown sources, solution files, earlier reviews, or author notes.
5. **Performance task.** The topic-level task from the outline's **Study goal** section.
6. **Output.** Write the report to `<absolute path>/reviews/final-goal-review.md` (re-reviews: `final-goal-review-2.md`, `-3.md`, …) using the template below. Reply with the verdict and the report path.

**Verdict.** Rule on each success criterion separately, with evidence from the reviewer's own performance-task work and the chapters:

- **GOAL_MET** — every success criterion is met, and the performance task was completed from the published chapters alone, without answer keys.
- **GOAL_PARTIAL** — some criteria are met; others are missing, too thin, or need knowledge the material does not teach.
- **GOAL_NOT_MET** — the learner could not complete the performance task, or most criteria are not met.

The topic is complete only on `GOAL_MET`. On `GOAL_PARTIAL` or `GOAL_NOT_MET`, revise or add the chapters that the unmet criteria point to, put each revised or new chapter back through its own chapter gate, then start a new final goal review.

```markdown
# Final goal review

## Reviewer
- Independence: subagent | separate process | person | self
- Started with:
- Context given: (brief path; confirm it excluded Markdown and author notes)
- HTML reviewed: (paths or URL, and when generated)

## Study goal
- Goal:
- Performance task:

## Criteria
| Success criterion | Met? (yes / partly / no) | Evidence | Chapters responsible | Suggested revision |
|---|---|---|---|---|

## Performance task attempt
(The reviewer's own work, and where they got stuck.)

## Gaps across chapters
(Anything the goal needs that no chapter teaches, or that only appears in an answer key.)

## Verdict
- GOAL_MET (only when Independence is not `self`)
- GOAL_PARTIAL
- GOAL_NOT_MET
- PENDING_REVIEW
```
