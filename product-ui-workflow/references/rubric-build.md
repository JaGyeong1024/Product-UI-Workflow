# Stage 3 rubric: Build (100 points)

The Build stage is judged by whether a user can complete the core task from start to finish with real data, not by whether the screens exist.

Evidence: the running app (render it and use it whenever you can), the code, and `04-screens/` status and deviations. Compare against the Plan and Design artifacts.

Before scoring: check the integrity blockers in SKILL.md. A blocker fails the gate whatever the total. At this stage the common ones are IB-1 (a test reported but not run) and IB-3 (a feature described as working that does not work). `COG-nn` checks are in the `cog-*.md` file whose range contains the number.

## 1. Core function and problem solving (25)

Check:
- The core flow defined in the Plan stage can be completed end to end in the running app.
- Completing it actually addresses the defined problem.

Deductions:
- Screens exist but buttons do nothing, or fixed sample values are shown.
- A manual step outside the app is needed in the middle of the core flow.

## 2. Design fidelity (20)

Check:
- The designed flows and screens are implemented as specified.
- Where the implementation differs from the design, the reason is recorded and holds up.
- The UI rules (color, spacing, buttons, type sizes) are applied on every screen, using only values defined in `DESIGN.md`.
- The design QA checklist in `design-system.md` was run, and differences are reported with numbers (design value ↔ actual value).
- Components come from the project's library or accessible primitives, not hand-built look-alikes.

Deductions:
- Layout changed from the design with no reason recorded.
- Rules applied on some screens but not others.
- Hard-coded colors or spacing that are not tokens.
- A clickable `div` or custom control where the library has a real component.

## 3. Working quality (20)

Check:
- Within the stated scope, features, data and state changes work reliably.
- The designed empty, loading, completed and error states actually appear.
- Tested with real-scale data: hundreds of items or more, long text, empty values, invalid input. Response times for frequent actions were measured at that scale (COG-12).
- Refresh, back navigation and returning to the page keep input and state where expected (filters in the URL, drafts preserved). Leaving the core flow midway and coming back restores the place (COG-08).
- Live updates leave a trace and do not shift the layout under the pointer (COG-04).
- If there are roles, each role sees the right screens and can do only the allowed actions.
- Off-path behavior: double-clicking submit sends one request; an invalid URL shows a useful not-found screen; slow network and API failures show the designed states; the browser console has no errors; no secrets or personal data are exposed in the client.

Deductions:
- Looks right only with sample data.
- Slows down or breaks layout as data grows.
- An error leaves a blank screen.

## 4. AI use and verification (15)

Check:
- The scope of what AI does inside the product is clear in the UI and in the docs, including what it cannot do (COG-14).
- There is evidence that AI results were checked and corrected: inputs tried, outputs observed, wrong cases and how they were handled.
- A deliberately wrong or low-quality AI result was put through the screen: it is distinguishable from verified data, and the user has a cheap way to check and correct it (COG-13, COG-15).
- Code or copy written with AI assistance was reviewed and fixed where needed, with a record.
- If the product contains agents: approval gates, stop, activity visibility and undo work as designed; stopping midway leaves the user able to finish by hand (COG-16).

If the product has no AI features, score this item on the third and fourth checks as they apply to AI-assisted code and copy, and say so.

Deductions:
- AI output shown to users with no review.
- No way for the user to notice or correct a wrong AI result.
- Only correct AI results were tried.

## 5. Fixing earlier findings (10)

Check:
- Findings from the Plan and Design reviews have been addressed or explicitly deferred with a reason.
- Fixes were confirmed after the change, with evidence, and the checks for everything the fix touched were re-run.

Deductions:
- Open findings left untouched.
- "Fixed" with no confirmation.
- A fix that rewrote unrelated parts without re-checking them.

## 6. Substance and integrity (10)

Scored from `substance-checks.md`.

Check:
- SUB-01: the design claims listed in each screen spec were verified by operating the built screen; report claims verified / claims made, with the false ones as findings.
- SUB-04: sample data is labeled; nothing invented is presented as real in the UI or the docs.
- SUB-06, SUB-07: no Tier 1 pattern from `ai-default-patterns.md` and no generic copy were introduced during the build.
- Everything built traces to a requirement ID; nothing extra was added.
- Screen spec statuses and `decisions.md` match the code as it is now.

Deductions:
- Claim fidelity below 0.8 (the item cannot score more than half; tentative threshold).
- Placeholder text, lorem ipsum or invented metrics in shipped views.
- Docs say "built" for screens that are partial.
