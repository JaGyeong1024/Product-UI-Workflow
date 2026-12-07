# Stage 3 rubric: Build (100 points)

The Build stage is judged by whether a user can complete the core task from start to finish with real data, and by whether the code will still hold after the next change. That the screens exist is not the measure.

Evidence: the running app (render it and use it whenever you can), the code, the project's own checks, and the statuses and deviations in `04-screens/`. Compare against the Plan and Design artifacts.

Results, evidence, scores and integrity blockers are defined in SKILL.md under "Acceptance". At this stage the common blockers are IB-1 (a test reported but not run), IB-3 (a feature described as working that does not work) and IB-5 (a rule or test disabled to get a clean run).

## 1. Core function and problem solving (20)

Check:
- The core flow defined in the Plan stage can be completed end to end in the running app.
- Completing it addresses the problem the brief defines.

Deductions:
- Screens exist but buttons do nothing, or fixed sample values are shown.
- A manual step outside the app is needed in the middle of the core flow.

## 2. Design fidelity (15)

Check:
- The designed flows and screens are implemented as specified. Where the implementation differs, the reason is recorded in `decisions.md` and holds up.
- The visual checks pass on the rendered screen, run as `visual.md` describes: VIS-01 to VIS-07 on every built screen, VIS-08 to VIS-10 where they apply.
- `scripts/raw_values.py <source dir> --design DESIGN.md` reports no value outside the tokens, and `scripts/contrast.py --design DESIGN.md` reports no failing pair.
- The design QA checklist in `design-system.md` was run and shows no difference that is left unexplained; differences are reported with numbers (design value ↔ actual value).
- Components come from the project's library or from accessible primitives, not from hand-built look-alikes.

Deductions:
- Layout changed from the design with no reason recorded.
- Rules applied on some screens and not on others.
- Colors or spacing written as raw values in the code.
- A clickable `div` or custom control where the library has a real component.

See `visual.md`, `design-system.md`.

## 3. Working quality (15)

Check:
- Within the stated scope, features, data and state changes work reliably.
- The designed empty, loading, completed and error states appear when their conditions occur.
- The screens were used with real-scale data: hundreds of items or more, long text, empty values, invalid input. Response times for the frequent actions were measured at that scale (COG-12, measured as IMP-04 describes).
- Refresh, back navigation and returning to the page keep input and state where expected. Leaving the core flow midway and coming back restores the place (COG-08).
- Live updates leave a trace and do not shift the layout under the pointer (COG-04).
- If there are roles, each role sees the right screens and can do only the allowed actions.
- Off the expected path: an invalid URL shows a useful not-found screen, and a slow network and failed requests show the designed states.
- The accessibility checks in `accessibility.md` were run on the built screens: an automated checker, then the core flow with the keyboard alone, then with a screen reader. A pass that could not be run is unverified.

Deductions:
- Looks right only with sample data.
- Slows down or breaks the layout as data grows.
- An error leaves a blank screen.

See `states.md`, `work-screens-data.md`, `accessibility.md`.

## 4. Implementation quality (20)

Check:
- IMP-01: the type check, the linter, the tests and the production build pass, with nothing disabled to get there.
- IMP-02, IMP-03: server data goes through one layer, and each piece of state lives in one place; the view survives a reload and opens the same from its URL.
- IMP-04, IMP-05: lists hold with the maximum data set, and requests behave under fast input, double clicks and a slow network.
- IMP-06: only what a screen needs is loaded; no library is duplicated; new dependencies have a recorded reason.
- IMP-07: components have one job each, and tables, forms, formatting and fetching are not written twice.
- IMP-08: one failed region does not blank the screen, errors reach the log, and the console is clean during the core flow.
- IMP-09: the core flow has an end-to-end test, the core screen's states have tests, and the tests fail when the feature is broken on purpose.
- IMP-10: no secret reaches the client, supplied text is rendered as text, and permissions are enforced on the server.

Deductions:
- A clean run obtained by an ignore comment, a skipped test or a loosened type (blocker IB-5).
- The same data fetched and kept in several components.
- Tests that pass with the feature removed.
- A filter, tab or selection lost on reload.

See `implementation.md`, `stack-adaptation.md`.

## 5. AI use and verification (10)

Check:
- What AI does inside the product, and what it cannot do, is clear in the interface and in the documents (COG-14).
- There is a record that AI results were checked and corrected: the inputs tried, the outputs observed, the wrong cases and how they were handled.
- A deliberately wrong or low-quality AI result was put through the screen: it can be told apart from verified data, and the user has a cheap way to check and correct it (COG-13, COG-15).
- Code and copy written with AI assistance were reviewed and fixed where needed, with a record.
- If the product contains agents: approval, stop, the activity record and undo work as designed, and stopping midway leaves the user able to finish by hand (COG-16).

If the product has no AI features, only the fourth rubric check applies; the others are not applicable, and the review says so.

Deductions:
- AI output shown to users with no review.
- No way for the user to notice or correct a wrong AI result.
- Only correct AI results were tried.

See `agentic-interfaces.md`.

## 6. Fixing earlier findings (10)

Check:
- Findings from the Plan and Design reviews have been resolved, or left open with a reason.
- Each fix was confirmed after the change, with evidence, and the checks for everything the fix touched were run again.

Deductions:
- Open findings left untouched.
- "Fixed" with no confirmation.
- A fix that rewrote unrelated parts without checking them again.

## 7. Substance and integrity (10)

Scored from `substance-checks.md`.

Check:
- SUB-01: the design claims listed in each screen spec were verified by operating the built screen; report claims verified / claims made, with the false ones as findings.
- SUB-04: sample data is labeled; nothing invented is presented as real in the interface or the documents.
- SUB-06, SUB-07: no Tier 1 pattern from `ai-default-patterns.md` and no generic copy were introduced during the build.
- Everything built traces to a requirement ID; nothing extra was added.
- The statuses in the screen specs and the entries in `decisions.md` match the code as it is now.

Deductions:
- Claim fidelity below 0.8 (the cap is in `substance-checks.md`).
- Placeholder text or invented metrics in shipped views.
- Documents that say "built" for screens that are partial.
