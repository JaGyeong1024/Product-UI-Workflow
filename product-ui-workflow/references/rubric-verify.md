# Stage 4 rubric: Verify (100 points)

The Verify stage checks whether the product reduced the problem defined in the Plan stage, and explains how it got there with evidence.

Artifacts checked: `docs/ux/06-test-plan.md` with results, review files, the running app.

Review this stage like a QA lead who can block the release: test as a first-time user who makes mistakes, not only the happy path, and do not conclude "no problems" without test evidence.

Before scoring: check the integrity blockers in SKILL.md. A blocker fails the gate whatever the total. At this stage the common ones are IB-1 (verification reported but not performed) and IB-4 (an estimate reported as a measurement). `COG-nn` checks are in the `cog-*.md` file whose range contains the number.

## 1. Effect on the problem (25)

Check:
- The Plan stage's metrics were measured with the planned method.
- Results are compared with the current method: task time, steps, errors, success rate.
- Each target is marked met or not met; for misses, the reason is given.
- Every result is labeled "measured with users", "measured in app" or "expert estimate".
- If only estimates are available (no users, no baseline measurement), this item scores at most three quarters, and the report states that the effect has not been validated with users. This cap is a tentative default.

Deductions:
- "Improved" with no measurement.
- Metrics swapped for different ones without a reason.

## 2. Core flow demonstration (15)

Check:
- A record of performing the core flow from start to finish: screenshots or a screen recording, step by step.
- The data used is close to real usage in scale and shape.
- Implemented and not-implemented scope are stated separately.

Deductions:
- Only the screens that work well are shown.
- Unimplemented features described as if they work (blocker IB-3).

## 3. Usability and cognitive checks (20)

Check:
- The first-time user's view: where do they get stuck? (cognitive walkthrough, or tests with new users)
- The experienced user's view: time and steps for repeating the frequent task (measured, or KLM estimate labeled as an estimate).
- The method is stated: user testing, heuristic evaluation (Nielsen's 10 heuristics), cognitive walkthrough.
- The applicable cognitive checks were verified on the built product, using the cognitive measures in `hci-principles.md`: items carried in memory (COG-06), freeze-probe questions on monitoring screens (COG-07), leave-and-return (COG-08), share of actionable alerts (COG-11), response time at real scale (COG-12), and for AI features the share of wrong results accepted in a test set (COG-13, COG-15).
- Problems found are listed with severity.
- Accessibility checks from `accessibility.md` were run and results recorded: an automated checker, then a keyboard-only pass and a screen-reader pass through the core flow (automated tools find only part of the problems).

Deductions:
- Checked only from the builder's point of view.
- Repeated-use friction never examined.
- AI features tested only with correct outputs.

## 4. Explaining how it was made (15)

Check:
- Reasons for feature and design choices, from the user's point of view, including the alternatives that were rejected.
- How AI was used, how it was implemented, which errors were fixed and how, and how results were verified, each with evidence.
- Current limitations and their causes.

Deductions:
- The result exists but nobody can say why it was built that way.

## 5. Remaining issues and improvement (15)

Check:
- Issues found during verification are split into fixed and left open.
- Each open issue has a reason for leaving it.
- Fixed issues were rechecked and shown to be better.

Deductions:
- Found issues dropped from the report.
- "All resolved" with no evidence.

## 6. Substance and integrity (10)

Scored from `substance-checks.md`.

Check:
- SUB-01 across the whole project: every claim still standing in the brief, specs, decisions and earlier reviews is true of the final product; report claims verified / claims made.
- Every reported test has reproducible evidence: command or URL, data set, what was observed, artifact path.
- SUB-04: real, sample and estimated results are labeled.
- SUB-05: the final report lets the user decide what to do next without asking for clarification.
- If all earlier gates were passed by self-review, this is stated, and an independent review by another agent or the user is recommended.

Deductions:
- Results with no way to reproduce them.
- A report that restates the documents instead of reporting what was found.
