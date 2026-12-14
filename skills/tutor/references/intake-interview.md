# Intake interview

Interview the requester before any research, ontology, or `outline.md`. The interview decides what the topic is for, so research and planning can be checked against it. The study goal is the anchor: it is asked first, recorded in the outline with observable success criteria, and checked by the final goal review (see **Final goal review** in `learner-review.md`, in the same folder as this file).

## When to run

- Run it at the start of every new topic, in whichever skill starts the topic (researcher or tutor). The other skill reuses the confirmed result from `outline.md` and does not interview again.
- Rerun only the affected questions when the requester changes the goal, audience, or time budget mid-topic.
- Never ask what the request, the project, or an earlier answer already settles. State the assumed answer in one line instead ("Assuming about 6 hours in total, as you said."), so the requester can correct it.

## How to ask

Ask one question at a time, and build each question on the previous answers.

Every question comes with suggested answers you write for this topic and this requester:

- Give 3–4 options. Each is concrete enough to picture and has a one-line trade-off: what the learner gains and what it costs.
- Put the option you recommend first and add "(Recommended)" to its label. Recommend from what you know so far, and say why in its trade-off line.
- Always allow a free-text answer ("other"). Options steer; the requester's own words may carry intent your options missed.
- Write options for this topic, not generic ones. "Beginner / intermediate / advanced" says nothing; "Can write a commit and push, has never resolved a merge conflict" does.

How to present the choices depends on the harness:

- **Claude Code:** use the `AskUserQuestion` tool, one question per call, with the options as its choices. The tool adds "Other" itself.
- **pi, Jas, or any harness without a choice tool:** print a numbered list and accept a number or free text. For example, for a Git topic:

  ```
  What should your team be able to do when they finish?

  1. (Recommended) Work on a shared repo day to day: branch, commit, open a pull request, resolve a simple merge conflict. Covers most daily work; no history rewriting.
  2. Only save and share their own files with Git. Fastest; they will still need help when two people edit the same file.
  3. Recover from mistakes as well: revert, reset, reflog. Most self-sufficient; roughly doubles the time.
  4. Other — describe it in your own words.

  Reply with a number or your own answer.
  ```

## Question bank

Ask in this order. Adapt the wording to the topic, and skip any question that is already answered or whose answer would not change the outline.

1. **Study goal.** What the learner should be able to do when they finish, as an observable action. Options vary the end capability (understand and explain, use day to day, build something, teach others, pass a named exam). Ask this first. If the request already states the goal, do not ask it again: state the assumed goal in one line, then ask about what the goal leaves open, such as its scope, or go on to the next question.
2. **Lesson level.** Where the lessons start and how hard they get. Describe each option by what the learner can already do in this topic, not by a label.
3. **Time.** Total study hours, and the length of one sitting. Options pair a total with a matching scope (for example "about 6 hours over two weeks, 45-minute sessions: core workflow only").
4. **Prior knowledge, tools, and likely difficulties.** Concepts, languages, mathematics, and software the learner already has, and where they are likely to struggle (prerequisites, terminology, abstraction, mathematics, implementation, or motivation). Options name the likely starting points for this topic and the difficulty each brings. The answer feeds the persona's likely misconceptions.
5. **Learner context.** Who the learner is and where they will use this (self-study, a team, a class, a job task).
6. **Depth versus breadth.** A few ideas in depth, or a wide survey. Options name what each choice keeps and drops for this topic.
7. **Final project or performance task.** What the learner produces to show the goal is met (a working program, an explanation to a peer, a presentation, a solved set of problems). Options must test application, transfer, or communication, not only recognition.
8. **Practical constraints.** Runtime and hardware, spoken language, accessibility needs, delivery format (HTML site, slides, print).

## Follow-ups and stopping

- Ask a follow-up whenever an answer opens a decision that would change the outline: an "other" answer, an answer that conflicts with an earlier one, or a goal that does not fit the time budget. Give options for follow-ups too.
- There is no fixed number of questions. Stop when every answer that would change the outline is known, and do not ask questions whose answers would change nothing.
- If the requester says "you decide" or "just pick", take your recommended option, say so, and move on.

## Output

Write up the result for the requester to confirm before research starts. It has two parts.

**Learner persona**, with these fields:

- background and context;
- explicit prior knowledge;
- inferred assumptions, clearly labeled;
- goal and observable outcome;
- constraints;
- likely misconceptions (from question 4; label any you inferred);
- review task and success criteria.

Separate what the requester said from what you inferred. If the audience is broad, add a boundary persona below and above the target level. Do not optimize for multiple audiences by making the lesson vague.

**Study goal**, with these fields:

- **Goal:** one sentence stating what the learner can do at the end.
- **Success criteria:** 3–5 observable criteria, each something a reviewer can check from the learner's work (for example "Resolves a merge conflict between two branches and explains which change was kept and why").
- **Performance task:** the final project or task from question 7, which exercises the criteria.

Ask the requester to confirm or edit both parts. Once confirmed, copy them into `outline.md` (the study goal goes in its own **Study goal** section, with each criterion mapped to the lessons that address it). They are the basis for the chapter reviews and the final goal review.
