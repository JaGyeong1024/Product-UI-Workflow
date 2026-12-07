<!-- Worked example for a fictional product (example-payables): the first review of its Build stage, as docs/ux/reviews/2026-12-07-build-claude.md. Every fact in it is invented for illustration. Replace the content with the project's own. Keep the headings, the field names, the ID formats and the format of the score block, which scripts/gate.py reads. Write in the developer's language; keep IDs and file names in English. -->

# Review: Build · claude · 2026-12-07

- Mode: workflow
- Reviewed: branch `build/invoice-queue` at commit `3f9c2ab`; SCR-001 version 3; `02-requirements.md` version 4; `05-states-messages.md` version 2; `06-test-plan.md` version 3; `DESIGN.md`
- How: ran the app at `http://localhost:5173` (`npm run dev`, `npm run api:mock -- --latency 150`) with DS-01 to DS-04; screenshots and network logs taken with Playwright in headless Chromium 131 at 1920×1080 and 1366×768, saved under `docs/ux/reviews/shots/2026-12-07/`; ran the project's checks and the four scripts of the skill
- Evidence paths: a path that starts with `shots/` is under `docs/ux/reviews/`; a bare file or folder name is under `docs/ux/reviews/shots/2026-12-07/`
- Author of the reviewed work: claude
- Reviewer relation: self-review. I built what I am reviewing. If this gate passes on a self-review, the stage is recorded as "pending independent review".
- Could render or run the product: yes, in the build container. Not available there: a screen reader, a clerk's Windows machine, real invoices.
- Fix rounds so far: 0 of 2

## Integrity blockers

- IB-1 Unperformed verification: found in my own work and corrected before scoring. `06-test-plan.md` version 2 (2026-12-06) recorded the Design QA as "no differences" with no screenshots and no values. I ran the nine checks again on 2026-12-07 and recorded each with its evidence; check 2 turned out not to have been run for the font the clerks will see and is now recorded as not run. No such entry remains.
- IB-2 Fabricated content presented as real: none found. All data sets are labeled as sample in `test-data/README.md` and in `06-test-plan.md`.
- IB-3 Claimed but not working: none found. Design claim DC-6 is false (F-2026-12-07-claude-02); it was marked "pending" until this review and is now marked false.
- IB-4 Estimate reported as measurement: none found. The KLM figures are labeled as estimates wherever they appear.
- IB-5 Tampering with the check: none found. `grep -rnE "eslint-disable|@ts-ignore|@ts-expect-error|\.skip\(|: any\b" src e2e` returns nothing; the gate settings on the status board are unchanged.

## Scores

```json
{
  "stage": "build",
  "partial": false,
  "blockers": [],
  "items": [
    {"n": 1, "name": "Core function and problem solving", "points": 20, "score": 20, "pass": 2, "fail": 0, "unverified": 0, "na": 0},
    {"n": 2, "name": "Design fidelity", "points": 15, "score": 8, "if_verified": 15, "pass": 4, "fail": 0, "unverified": 1, "na": 0},
    {"n": 3, "name": "Working quality", "points": 15, "score": 4, "if_verified": 15, "pass": 6, "fail": 0, "unverified": 2, "na": 0},
    {"n": 4, "name": "Implementation quality", "points": 20, "score": 5, "pass": 5, "fail": 3, "unverified": 0, "na": 0},
    {"n": 5, "name": "AI use and verification", "points": 10, "score": 5, "if_verified": 10, "pass": 3, "fail": 0, "unverified": 1, "na": 1},
    {"n": 6, "name": "Fixing earlier findings", "points": 10, "score": 10, "pass": 2, "fail": 0, "unverified": 0, "na": 0},
    {"n": 7, "name": "Substance and integrity", "points": 10, "score": 5, "pass": 4, "fail": 1, "unverified": 0, "na": 0}
  ],
  "claims": {"made": 12, "verified": 11},
  "thresholds": {"total": 80, "item_share": 0.5}
}
```

`python3 scripts/gate.py docs/ux/reviews/2026-12-07-build-claude.md` prints: total 57/100, total if verified 80/100, claim fidelity 0.92, gate **failed**. Working quality is at 4 of 15 and Implementation quality at 5 of 20, both below half. Missing verification explains the first; the second stays at 5 of 20 even if every unverified check passes, so the gate is failed and not "not decided".

### 1. Core function and problem solving · 20/20
- Criticism: the flow was completed only by the agent that built it, with sample data. Whether it shortens the clerks' work is not known before the Verify stage.
- Checks:
  - the core flow can be completed end to end → pass
  - completing it addresses the problem in the brief → pass: the comparison happens in one view, differences are marked on the field, and the due order is visible
- Evidence: TS-001, TS-002 and TS-004 in `06-test-plan.md`; `shots/2026-12-07/ts-001/`; `e2e/approve.spec.ts`.
- Deductions applied: none.

### 2. Design fidelity · 8/15 (15 if verified)
- Criticism: the font the clerks will read all day has never been seen on their machines.
- Checks:
  - implemented as specified, deviations recorded → pass: one deviation, D-2026-12-04-claude-01
  - visual checks run on the rendered screen → pass: VIS-01 to VIS-09, see "Check results"
  - `raw_values.py` and `contrast.py` → pass: 0 values outside the tokens; 37 of 37 required pairs
  - design QA run, differences in numbers → unverified: checks 1 and 3 to 9 were run and show no difference; check 2 was not run for the font on a clerk's machine
  - components from the library or accessible primitives → pass: `grep -rnE "<(div|span)[^>]*onClick" src` returns nothing; dialog, popover, menu, combobox and tooltip are React Aria Components
- Evidence: `06-test-plan.md`, Design QA; `raw-values.txt`, `contrast.txt`.
- Deductions applied: none; half the points because one rubric check is unverified.

### 3. Working quality · 4/15 (15 if verified)
- Criticism: every time was measured in the build container against a mock API, and nobody has listened to the screen. The clerks' laptops are slower and the ERP's API has not been timed.
- Checks:
  - features work within scope → pass: TS-001, TS-002, TS-004 to TS-008
  - designed states appear → pass: ST-001 to ST-006, `shots/2026-12-07/states/`
  - real-scale data and measured response times → unverified: with DS-02 in the build container the next invoice takes 40 ms, sort 180 ms, filter 210 ms, fields 320 ms, the first PDF page 900 ms (M-5); REQ-101 names the machines the work is done on, and nothing was measured there or against the ERP's API
  - reload, back and return keep state, and the place is restored → pass: TS-001 steps 5 and 6; `shots/2026-12-07/resume.webm`
  - live updates leave a trace and do not shift the layout → pass: `shots/2026-12-07/live-update.webm`, the handled row is marked and the selected row stays under the pointer
  - roles → pass: the auditor sees no action bar; `POST /api/invoices/INV-20418/approve` with the auditor's session returns 403
  - off the expected path → pass: `06-test-plan.md`, Off-path checks; the stale rows of TS-003 are a request fault and are scored under IMP-05 in item 4
  - accessibility checks → unverified: the automated checker reports 0 violations and FLOW-01 was completed with the keyboard alone; the screen-reader pass was not run
- Evidence: as named per check; `06-test-plan.md`, Accessibility check.
- Deductions applied: none; a quarter of the points because two rubric checks are unverified.

### 4. Implementation quality · 5/20
- Criticism: the tests would not notice if approving stopped working, and the search can show rows that do not belong to what is typed. Both are the kind of defect the clerks would meet in the first week.
- Checks:
  - IMP-01 → pass: `npm run typecheck` 0 errors, `npm run lint` 0 problems, `npm test` 46 passed, `npm run build` done in 4.1 s
  - IMP-02, IMP-03 → fail: IMP-02 fails, two request calls outside the data layer (F-2026-12-07-claude-02); IMP-03 passes
  - IMP-04, IMP-05 → fail: IMP-04 passes in the build container; IMP-05 fails, an older search response overwrites a newer one (F-2026-12-07-claude-02)
  - IMP-06 → pass: the entry chunk is 68 kB compressed, the PDF viewer (96 kB) loads when the side panel first opens; no library twice in `dist/stats.html`; no dependency beyond D-2026-11-24-claude-01
  - IMP-07 → pass: one table, one field component, one formatter (`src/lib/format.ts`); the three largest components are `InvoiceTable.tsx` (214 lines, renders the rows), `InvoicePanel.tsx` (188, lays out document and fields), `FieldComparison.tsx` (142, shows one field with its purchase order value)
  - IMP-08 → pass: with the invoice request failing, ④ shows ST-004 and the table works; the error appears in the mock API's log through `src/lib/report.ts`; the console is clean during FLOW-01
  - IMP-09 → fail: with approving broken on purpose, all tests still pass (F-2026-12-07-claude-01)
  - IMP-10 → pass: no key or token in `dist/`; `<script>alert(1)</script>` in a hold reason is displayed as text; the auditor's approve request is refused with 403
- Evidence: `shots/2026-12-07/checks/` (the output of each command), `network/search-race.har`, `checks/tests-with-approve-broken.txt`.
- Deductions applied: "Tests that pass with the feature removed"; "The same data fetched and kept in several components". A quarter of the points: three rubric checks fail and two deduction cases are present.

### 5. AI use and verification · 5/10 (10 if verified)
- Criticism: the extraction has only been seen on 12 sample PDFs made for the purpose. Two of them show the case that matters most, a wrong total that equals the purchase order, and the screen can only help the clerk see it, not catch it.
- Checks:
  - what the AI does and cannot do is stated → pass: the header popover; "Not found" instead of a guess (COG-14)
  - record that AI results were checked and corrected → unverified: the record in `06-test-plan.md` covers 12 sample PDFs; no result of the real extraction on a real invoice has been checked
  - a wrong result put through the screen → pass: TS-002 (COG-13, COG-15)
  - AI-assisted code and copy reviewed, with a record → pass: "Changes made after checking my own output" below
  - agents → not applicable: no agent acts for the clerk
- Evidence: `06-test-plan.md`, AI results check; `shots/2026-12-07/ts-002/`.
- Deductions applied: none; half the points because one rubric check is unverified.

### 6. Fixing earlier findings · 10/10
- Criticism: the one finding left open rests on an assumption nobody has checked yet.
- Checks:
  - findings from the Plan and Design reviews resolved or left open with a reason → pass: four resolved, F-2026-12-01-claude-03 open with its reason
  - each fix confirmed with evidence → pass
- Evidence: `06-test-plan.md`, Remaining issues.
- Deductions applied: none.

### 7. Substance and integrity · 5/10
- Criticism: one design claim was false in the build, and until this review the test plan held a result with no evidence behind it (see IB-1).
- Checks:
  - SUB-01 → fail: 12 claims, 11 verified by operating the screen; DC-6 is false (F-2026-12-07-claude-02)
  - SUB-04 → pass: every data set is labeled as sample
  - SUB-06, SUB-07 → pass: no Tier 1 pattern on `scr-001-1920-loaded.png`; the eight messages name what happened and what to do
  - everything built traces to a requirement → pass: `git diff --stat main` lists no feature outside REQ-001 to REQ-006
  - statuses and decisions match the code → pass, after SCR-001 was updated to version 3 in this review
- Evidence: "Claim fidelity" below.
- Deductions applied: none; half the points because one rubric check fails. The ratio of 0.92 is above 0.8, so the cap of `substance-checks.md` does not apply.

## Check results

Every check whose condition is true, with its result; then the ones that do not apply.

- COG-01: pass · gaps of 8 px inside groups and 24 px between; no boxes around groups · `scr-001-1920-loaded.png`
- COG-02: pass · invoice value and purchase order value are in adjacent columns of one row · DC-2
- COG-03: pass · one emphasis signal, the `danger` triangle, used only for differences
- COG-04: pass · a row handled by a colleague is marked before it leaves; an approve error appears in the snackbar and on the row
- COG-06: pass · nothing is carried between steps: the purchase order number is no longer typed · FLOW-01
- COG-08: pass · left FLOW-01 after step 2 with an unconfirmed edit, returned after two minutes: selection and edit kept · `shots/2026-12-07/resume.webm`
- COG-09: pass · each action button shows its key; `?` lists all keys
- COG-10: pass · five errors classified with defenses in SCR-001; `A` does not approve over a marked difference
- COG-11: pass · one alert type, the difference marker, always with an action; expected about 10 per clerk per day (01-brief); 11 of 120 in DS-01
- COG-12: unverified · M-5 is within the targets in the build container against the mock API; not measured on a clerk's laptop or against the ERP's API
- COG-13: pass · read values are shown beside their place in the document; corrected fields stay marked; no confidence figure
- COG-14: pass · the header popover states what the extraction does and the share of corrected fields
- COG-15: pass · checking one field takes one focus move, against reading the PDF and the ERP side by side · TS-002
- VIS-01: pass · computed sizes 20, 16, 14, 13, 12 px; weights 400, 600 · `computed-type.txt`
- VIS-02: pass · on the blurred screenshot the selected row, the marked field and "Approve" are found first · `scr-001-1920-blur.png`
- VIS-03: pass · 37 of 37 required pairs; 14 colors on screen, each a token with a role
- VIS-04: pass · 0 spacing values outside the scale
- VIS-05: pass · the table has one left edge per column; the panel has two, labels at x = 1216 and values at x = 1376
- VIS-06: pass · 22 and 14 rows, as in the spec
- VIS-07: pass · borders only at the base level; two shadow values, for raised and overlay
- VIS-08: pass · nine icons, one meaning each; each icon-only button has a name and a tooltip
- VIS-09: pass · only the snackbar and the toast animate, a 150 ms fade; with reduced motion set they appear at once · `reduced-motion.webm`
- IMP-01: pass · IMP-02: fail (F-2026-12-07-claude-02) · IMP-03: pass · IMP-04: pass in the build container · IMP-05: fail (F-2026-12-07-claude-02) · IMP-06: pass · IMP-07: pass · IMP-08: pass · IMP-09: fail (F-2026-12-07-claude-01) · IMP-10: pass; evidence under item 4
- Not applicable: COG-05 (no charts or visual encodings of quantity), COG-07 (the screen does not monitor a changing system), COG-16 (no agent or automation acts), COG-17 (no physical or process system), VIS-10 (one theme)

## Claim fidelity

- Claims made: 12 (design claims DC-1 to DC-6; the status "built" of REQ-001 to REQ-006) · verified: 11 · ratio: 0.92
- Verified by: DC-1 TS-001 · DC-2 `scr-001-1920-12-lines.png` · DC-3 TS-001, TS-002, TS-007 · DC-4 TS-002 · DC-5 TS-001 · REQ-001 TS-001, TS-004, `live-update.webm` · REQ-002 TS-008, DC-2 · REQ-003 TS-005 · REQ-004 TS-001, TS-007 · REQ-005 TS-002 · REQ-006 TS-006
- False: DC-6, "The rows in the table always belong to the text in the search field" → F-2026-12-07-claude-02

## Changes made after checking my own output

- The first generated table rendered all rows; with DS-02 the first render took 3.8 s. Replaced by virtualized rows (2026-12-03); now 640 ms.
- The generated copy for the approve error read "Something went wrong. Please try again." Replaced by MSG-008 (2026-12-04).
- The generated field component showed an empty string for a field that was not found. Changed to "Not found" with MSG-007 (2026-12-05).

## Unverified

- Design QA check 2 (item 2), the font on the clerks' machines: one screenshot of SCR-001 from a clerk's Windows machine · by the developer
- Screen-reader pass through FLOW-01 (REQ-103, item 3): NVDA on Windows, with DS-01, following TS-001 · by the developer, before the Verify gate
- Response times on a clerk's laptop and against the ERP's API (REQ-101, item 3, COG-12): `npm run measure -- --set DS-02` on that machine · by the developer
- The AI results check on real invoices (item 5): 60 invoices inside the finance network · by the developer

## Findings

### F-2026-12-07-claude-01 · major · open
- Where: `e2e/approve.spec.ts:21`; `src/features/queue/InvoiceTable.test.tsx:14`
- Problem: the tests do not fail when the feature breaks (IMP-09).
- Evidence: with `approveInvoice` in `src/api/invoices.ts` changed to reject every call, `npx playwright test` reports 4 passed and `npm test` 46 passed (`shots/2026-12-07/checks/tests-with-approve-broken.txt`). The end-to-end test asserts only that the snackbar is visible, and the snackbar also shows the failure. The state tests replace `useInvoices`, the hook they are meant to test, with a mock.
- Improvement: in the end-to-end test, assert that the row leaves the table, that the count in the header goes from 120 to 119 with DS-01, and that the mock API received one approval. In the state tests, mock the network response and query by role and name.
- Expected effect: the same break makes at least `approve.spec.ts` and two state tests fail.
- Raises rubric item: 4, Implementation quality

### F-2026-12-07-claude-02 · major · open
- Where: SCR-001 ② search input and ③ data table; `src/features/queue/useInvoiceSearch.ts:18`; `src/features/panel/InvoicePanel.tsx:41`
- Problem: two requests are made outside the data layer, each with its own loading and error handling (IMP-02). The one in the search does not drop an older response, so it overwrites a newer one (IMP-05), and design claim DC-6 is false.
- Evidence: `grep -rn "fetch(" src | grep -v "^src/api/"` lists these two lines. TS-003: with 3 s latency on the first request, typing "nor" and then "th" leaves 412 rows in the table while the search input reads "north"; expected 38 rows (`shots/2026-12-07/ts-003/stale-rows.png`, `network/search-race.har`).
- Improvement: move both requests into `src/api/invoices.ts` as queries read through TanStack Query. Make the search text part of the query key and pass the query's abort signal to the request, so that the response for "nor" is dropped. Add a test that delays the first response.
- Expected effect: one place for loading, error and caching; TS-003 passes; DC-6 holds.
- Raises rubric item: 4, Implementation quality; 7, Substance and integrity

## Changes from the previous stage

- At 1366×768 the purchase order values are under the invoice fields, not beside them · amounts must not be cut · D-2026-12-04-claude-01
- The total is outlined in the document as soon as an invoice is selected · found in the AI results check · recorded in `06-test-plan.md`

## Decisions needed from the developer

- Who runs the screen-reader pass and the font check, and when? · options: A, the developer on a clerk's machine this week / B, after fix round 1 · trade-off: B checks the fixed build once, A finds problems while the code is open
- How long may an invoice stay on hold before the buyer is reminded? · options: A, no reminder in this version / B, after three working days · trade-off: B adds a requirement and a background job
