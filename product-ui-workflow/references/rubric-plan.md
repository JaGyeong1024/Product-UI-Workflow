# Stage 1 rubric: Plan (100 points)

The Plan stage decides whose problem is being solved, which features and which AI role solve it, and how success will be checked. Everything later is judged against these decisions, so vagueness here costs the most.

Artifacts checked: `docs/ux/01-brief.md`, `docs/ux/02-requirements.md`.

Results, evidence, scores and integrity blockers are defined in SKILL.md under "Acceptance".

## 1. Problem definition and evidence (25)

Check:
- The target users are specific: role, context, level of experience.
- The situation in which the problem occurs is specific: when, how often, under what conditions.
- The current way of handling it is described step by step, along with its limits.
- Each of the above has evidence: observation, interview, data, logs, comparison with existing tools. The source is named, and anything assumed is labeled as an assumption with how it will be checked (SUB-04).

You cannot interview users. When the developer has not supplied evidence, ask for it before writing the brief: who does the task, how often, how it is done today and with which tools, what goes wrong and what that costs, which data, logs or records exist. Anything still missing is written as an assumption with how it will be checked.

Deductions:
- Target is "all users" or "anyone who…".
- "It is inconvenient" with no evidence.
- The current method was not looked at, so the improvement has no baseline.
- User research, quotes or numbers with no source (if presented as real: blocker IB-2).

## 2. Solution and AI role (20)

Check:
- Each core feature is mapped to the part of the problem it addresses (requirement → problem statement).
- For every AI function: the task it does, its input, its output, and where a person checks or corrects the result.
- A reason for using AI at all: why rules or ordinary features are not enough.
- What happens when the AI is wrong or unavailable, and what a wrong result costs the user (this decides how much verification support the design needs: COG-13, COG-15).
- What the product will tell the user about the AI's capability and limits (COG-14).
- If an agent acts on the user's behalf: what it may do without asking, which actions need approval, how the user takes over (COG-16), and any usage limits or costs the user should see (see `agentic-interfaces.md`).

Deductions:
- A feature that maps to no part of the problem.
- "AI recommends…" with no input or output defined.
- No point where a person can see, correct or override the AI result.
- The cost of a wrong AI result is not considered.

## 3. User experience draft (20)

Check:
- A core flow: the steps a user goes through to reach the goal.
- A list of the main screens and what information each one shows.
- Usage context: frequency (per day or week), device and screen size, other tools used alongside, how often the user is interrupted (COG-08).
- Data the screens handle: number of items, text length, how often values are missing, how often data changes on its own (COG-04).
- If the product monitors a changing system: the operator's goals and the decisions the screen must support (COG-07).
- If there are several roles, what each role can do.
- The errors that matter in this work and what each one costs (input for COG-10).

Deductions:
- A feature list with no order of use.
- Unknown frequency or data volume, so density and efficiency cannot be designed later.

## 4. Scope and plan (10)

Check:
- What is in scope now and what is explicitly out of scope.
- Tools, stack (or the tentative stack choice and its reasons), data sources and how data will be obtained.
- Non-functional requirements that can be checked: response time for the frequent actions at real data scale, the screen sizes supported, the accessibility level.
- A schedule that fits the scope.
- Risks that could affect the schedule, with a response for each.

Deductions:
- Broad scope with no schedule or no way of getting the data.
- Stack chosen with no reason recorded.

## 5. Success metrics and verification plan (15)

Check:
- Metrics that show the improvement: task time, number of steps, error rate, success rate, satisfaction score. Where relevant, the measures tied to the cognitive checks in `evaluation.md` (memory load, resumption, alert quality, response time at real scale, reliance on AI).
- For each metric: a baseline (or how the baseline will be measured), a target, and a measurement method.
- Which of these you can measure yourself (estimates, reviews without users, measurements in the running app) and which need real users.

Deductions:
- Only unmeasurable effects such as "more convenient" or "better experience".
- A target with no baseline.

## 6. Substance and integrity (10)

Scored from `substance-checks.md`.

Check:
- SUB-01: every statement that something is known, decided or supported can be traced to evidence or a decision entry; report claims verified / claims made.
- SUB-02: the brief could not be reused for a different product by swapping the name.
- SUB-03: no filler sections; template fields with nothing to say are removed or marked not applicable with a reason.
- SUB-04: real, sample and assumed content are labeled.
- SUB-05: every requirement has acceptance criteria another agent could check.

Deductions:
- Problem statements that fit any product.
- Requirements such as "intuitive UI" or "fast performance" with no criterion.
