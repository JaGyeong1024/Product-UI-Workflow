# Stage 2 rubric: Design (100 points)

The Design stage turns the planned problem into flows and screens. The comparison question for any two designs is: which one lets the user reach the goal more easily and more clearly? On work screens, also ask: which one is faster once the user is used to it?

Artifacts checked: `docs/ux/03-ia-flows.md`, `docs/ux/04-screens/`, `docs/ux/05-states-messages.md`, `DESIGN.md` at the repository root. Compare against `01-brief.md` and `02-requirements.md`.

Results, evidence, scores and integrity blockers are defined in SKILL.md under "Acceptance". List in the review the result of every `COG-nn` and `VIS-nn` check the items below name. At this stage a `VIS` check is run on `DESIGN.md` and the screen specs, as `visual.md` says under "When each check is run".

## 1. Fit with the plan (15)

Check:
- Every screen and feature traces to a requirement ID, and every must-have requirement appears on some screen.
- No screen or feature that serves nothing in the plan.

Deductions:
- Extra features not in the plan take up screen space.
- One core function is spread across several screens without a reason.

## 2. User flow and information structure (20)

Check:
- The number of steps to finish the core task is justified; no step exists only for the system's convenience.
- Moving between screens is predictable, and the user can always tell where they are (title, navigation highlight, breadcrumb).
- Information is placed where the user looks for it, in order of importance for the task; related things are grouped and unrelated things are separated (COG-01).
- What the user compares or combines is visible together (COG-02), and nothing has to be remembered from one screen to the next (COG-06).
- Back, cancel and edit are possible at each step; work in progress is not lost, and the user can leave and resume where they were (COG-08).
- The core flow was walked through before building: a cognitive walkthrough of the specs at minimum (see `evaluation.md`), and a paper or clickable prototype test with users when users are available. Problems found are recorded as findings.

Deductions:
- The user has to visit several screens to see information needed together.
- The user must copy or remember an ID, number or setting between screens.
- Dead-end screens with no way forward or back.

See `work-screens-structure.md`.

## 3. Work efficiency and data presentation (20)

Check:
- Frequent tasks take few clicks and little movement: bulk actions, keyboard shortcuts, recent items, remembered defaults. The faster method is shown where the slower one is used (COG-09). Alternatives for the frequent task were compared with a KLM estimate (`evaluation.md`).
- Density fits the task: information that must be compared or scanned is visible together without scrolling.
- Large data sets are manageable: sorting, filtering, search, pagination or virtualization, column selection.
- Numbers and data are presented correctly: units, decimal places, alignment, sort direction. Quantities that need accurate comparison are encoded by position or length (COG-05).
- Exceptions stand out by one strong signal that is used for nothing else (COG-03).
- Monitoring screens show the current state, its meaning against target or limit, and its trend (COG-07; for process systems also COG-17).
- Designs assume real data scale: hundreds or thousands of items, long text, empty values, very large numbers. Response-time targets are set for frequent actions at that scale (COG-12).

Deductions:
- Screens drawn with three sample rows.
- Wide margins and large cards leave room for only a few items per screen, when the brief says users scan or compare many items. (For occasional use by untrained users, a sparser layout can be the right choice; the brief decides.)
- The same settings must be re-entered every time the task is repeated.
- Key indicators shown as bare numbers with no target, range or trend.

See `work-screens-data.md`.

## 4. Visual rules and consistency (15)

Check:
- `DESIGN.md` exists, was obtained as `design-system.md` describes, and defines the type scale, the color roles, the spacing scale, the depth strategy and the density (VIS-01, VIS-03, VIS-04, VIS-06, VIS-07; VIS-10 when there is more than one theme).
- `scripts/contrast.py --design DESIGN.md` reports no failing pair (VIS-03).
- Each screen spec says what is seen first, which action is primary and how exceptions stand out (VIS-02), and how many rows or items are visible at the target screen size (VIS-06).
- Components are named by their standard names and chosen by behavior (see "Choosing between similar components").
- Voice and terms are fixed (one sentence style, one name per concept) and used on every screen.
- No Tier 1 pattern from `ai-default-patterns.md` remains, and the Tier 2 items (typeface, library defaults, theme, accent) are recorded as choices (SUB-06); copy is free of generic language (SUB-07).
- Basic accessibility is designed in: adequate target size, and color is never the only signal.

Deductions:
- Button shape or color varies between screens.
- Primary and secondary actions look the same.
- The same concept has different names on different screens.
- Gradients, heavy shadows or a color per category on working views.
- Everything is boxed or emphasized, so nothing stands out.
- Colors chosen with no contrast check.

See `visual.md`, `design-system.md`, `accessibility.md`, `ai-default-patterns.md`, and "Choosing between similar components" in `work-screens-actions.md`.

## 5. State, error and alert design (15)

Check:
- For each screen: empty, input, loading, success, error, and other relevant states have defined visuals and messages.
- Loading indicators chosen by expected wait time; every interactive element has its full state set.
- Updates the user did not trigger leave a visible trace, and errors appear where the user is looking (COG-04).
- The errors identified in the brief are classified as slip, lapse or mistake, and each has a fitting defense (COG-10).
- Alerts and notifications are inventoried with trigger, severity, required action and expected volume (COG-11).
- AI-specific states: slow processing, failure, uncertain result, user correction; AI output is distinct from verified data; verification is cheap where a wrong result is costly (COG-13, COG-15). For agents also step progress, activity log, approval gates, stop and handover (COG-16; see `agentic-interfaces.md`).
- After an error, the user knows what happened and what to do next.

Deductions:
- Only the happy path is designed.
- Error copy is "An error occurred."
- Every risky action is guarded by the same confirmation dialog.
- Alerts with no required action, or no estimate of how many a user will see.

See `states.md`, and "Actions" and "Feedback and notifications" in `work-screens-actions.md`.

## 6. Rationale, alternatives and substance (15)

Scored from `substance-checks.md`.

Check:
- Major design choices have a recorded reason in `decisions.md`, and differences from the plan are listed with reasons.
- SUB-08: for the core screen and core flow, at least two structurally different alternatives were recorded before choosing, and the choice follows from the brief's usage context.
- SUB-09: every cited principle or cognitive check names what on the screen is different because of it; research numbers are used only within their stated conditions.
- SUB-01: each screen spec lists its design claims in a form that can be checked in the build ("a clerk can approve an invoice from the list without opening the record"), and claims about earlier artifacts are true; report claims verified / claims made.
- SUB-02, SUB-03, SUB-05: specs are specific to this product, without filler, and precise enough to build without questions.

Deductions:
- The design departs from the plan with no explanation.
- A single layout presented with no alternative considered for the core screen.
- Rationales that name a principle but no consequence ("follows Fitts's law").
- "Seven plus or minus two", "four items" or "400 ms" used as a design rule.
