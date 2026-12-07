<!-- Worked example for a fictional product (example-payables), as docs/ux/README.md after the first review of the Build stage. Every fact in it is invented for illustration. Replace the content with the project's own. Keep the headings, the field names and the ID formats. Write in the developer's language; keep IDs and file names in English. -->

# UX status board: example-payables

Updated: 2026-12-07 by claude

## Product

- One-line description: a queue in which accounts-payable clerks check supplier invoices against purchase orders and approve, hold or reject them.
- Users: three clerks, about 110 invoices each per day; one auditor, read-only.
- Stack: TypeScript, React, Vite, TanStack Query and Table, React Aria Components, pdf.js; Vitest, Testing Library, Playwright (D-2026-11-24-claude-01)
- Component library: React Aria Components 1.x, TanStack Table 8
- UI rules: `DESIGN.md` at the repository root (origin: D-2026-11-30-claude-02)
- Agent instruction files that point here: `AGENTS.md`, `CLAUDE.md` (two lines each, added on 2026-11-24 after the developer agreed)

## Gate settings

- Pass: no integrity blocker, total at least 80, and every item at least half its points. These are the skill's defaults; the developer has not changed them.
- Only the developer changes the two thresholds, with an entry in `decisions.md`. The integrity blockers are not adjustable.
- Reporting: review at every stage, report at the end of the run; report at once what the skill lists under "Reporting".

## Stages

- Plan: passed · 86/100 · self-review, pending independent review · [reviews/2026-11-25-plan-claude.md](reviews/2026-11-25-plan-claude.md)
- Design: passed · 84/100 · self-review, pending independent review · [reviews/2026-12-01-design-claude.md](reviews/2026-12-01-design-claude.md)
- Build: failed · 57/100, 80 if the unverified checks pass · Working quality 4 of 15, Implementation quality 5 of 20 · fix round 0 of 2 · self-review · [reviews/2026-12-07-build-claude.md](reviews/2026-12-07-build-claude.md)
- Verify: not started

Current stage: Build, fix round 1 next. The Verify stage does not start before the Build gate passes.

## Open findings

- F-2026-12-07-claude-01 · major · the tests pass with approving broken (IMP-09) · [review](reviews/2026-12-07-build-claude.md) · owner claude
- F-2026-12-07-claude-02 · major · two requests outside the data layer (IMP-02); an older search response overwrites a newer one (IMP-05); DC-6 false · [review](reviews/2026-12-07-build-claude.md) · owner claude
- F-2026-12-01-claude-03 · minor · no density setting for the 1366×768 laptops · [review](reviews/2026-12-01-design-claude.md) · owner: the developer, who checks how often the laptops are used

## Waiting for a check that cannot be run here

- The font on a clerk's machine (Design QA 2) · one screenshot · the developer
- The screen-reader pass through FLOW-01 (REQ-103) · NVDA on Windows · the developer, before the Verify gate
- Response times on a clerk's laptop and against the ERP's API (REQ-101) · the developer
- The AI results check with 60 real invoices · inside the finance network · the developer

## Decisions waiting for the developer

- Who runs the screen-reader pass and the font check, and when? · options: now, on a clerk's machine / after fix round 1 · raised by claude on 2026-12-07
- How long may an invoice stay on hold before the buyer is reminded? · options: no reminder in this version / after three working days · raised by claude on 2026-11-30

## Agents working on this

- claude: wrote the documents, builds the frontend, reviews its own stages
- No second agent yet. An independent review of the Plan, Design and Build stages by another agent or by the developer is still to be done.
