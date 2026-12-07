<!-- Worked example for a fictional product (example-payables). Every fact in it is invented for illustration. Replace the content with the project's own. Keep the headings, the field names and the ID formats. Newest entry on top. Write in the developer's language; keep IDs and file names in English. -->

# Decisions and changes: example-payables

## D-2026-12-04-claude-01 At 1366×768 the purchase order values go under the invoice fields

- Date: 2026-12-04
- By: claude
- Status: tentative
- Decision: in the 560 px side panel at 1366×768, each field shows the invoice value with the purchase order value on the line below it, instead of in a third column.
- Options considered: A, keep three columns and cut values with an ellipsis; B, stack the two values per field; C, hide the document at this width.
- Reason: with three columns at 560 px the amount column is 96 px wide and an amount such as `12,345,678.90 EUR` (DS-03) needs 132 px. Amounts are never cut (`DESIGN.md`, Typography). C removes the thing the clerk checks against.
- Affects: SCR-001 ④, `DESIGN.md` Layout
- Changes from earlier stage: the Design stage specified three columns at both sizes. Design claim DC-2 is stated for 1920×1080 only and is not affected.

## D-2026-11-30-claude-02 DESIGN.md starts from the template's token set

- Date: 2026-11-30
- By: claude
- Status: confirmed by the developer on 2026-12-01
- Decision: the project had no visual values (case 3 in `references/design-system.md`), so `DESIGN.md` starts from the token set of the product-ui-workflow template. Kept as they are: the color tokens, the type scale, the spacing scale and the radii. Decided within it: the accent stays the template's blue; the typeface stays the system interface font; the density is compact, with 36 px rows.
- Options considered: accent A, the template's blue `#2F5BEA`; accent B, the company's brand orange `#E8590C`. Typeface A, the system font; typeface B, Inter loaded as a web font.
- Reason: on this screen `danger` carries the differences the clerk looks for (COG-03: one strong signal used for nothing else), and `warning` marks what else needs the clerk. An orange accent on the primary button would sit beside them with a second meaning. The system font needs no loading and is hinted for 13 px figures on the clerks' machines. Density follows the brief: a queue of 120 to 2,000 invoices that is scanned.
- Affects: `DESIGN.md` (all sections), SCR-001
- Changes from earlier stage: none

## D-2026-11-30-claude-01 The core screen is a queue with a side panel

- Date: 2026-11-30
- By: claude
- Status: confirmed by the developer on 2026-12-01
- Decision: one page with the invoice table on the left and a side panel with the document, the fields and the purchase order on the right. Decisions are made in the panel while the queue stays visible.
- Options considered, written before choosing, each with the dimension on which it differs:
  - A, queue with side panel. Unit of work: a row. The decision is made beside the list.
  - B, one invoice per page with previous and next. Unit of work: a page. Differs in the navigation model: the queue is not visible while working, and the document and lines get the full width.
  - C, two steps: a table in which invoices without a difference are approved in bulk, and a separate comparison page only for invoices with a difference. Differs in where the decision is made: most invoices are decided without opening the document.
- Reason: the brief gives about 110 invoices per clerk per day, a median of 4 lines per invoice, 1920×1080 monitors and frequent interruptions. A keeps the place in the queue visible when the clerk returns from a call (COG-08) and shows the compared values together (COG-02); at a median of 4 lines the full width of B is not needed, and B hides how much is left and what is due. C was rejected because a wrongly read total that equals the purchase order would be approved without anyone seeing the document (01-brief, AI role; COG-13).
- Affects: SCR-001, FLOW-01, `03-ia-flows.md`
- Changes from earlier stage: none; the brief's experience draft already named one main screen.

## D-2026-11-26-dev-01 Scope: desktop only, light theme only, bulk approval stays

- Date: 2026-11-26
- By: the developer
- Status: confirmed by the developer
- Decision: no phone or tablet layout and no dark theme. Bulk approval (REQ-006) stays in scope as "Should", limited to invoices without a marked difference.
- Options considered: bulk approval A, as decided; B, dropped; C, only after the document of each selected invoice was opened once.
- Reason: the clerks work at desks. On bulk approval, claude raised that it lets a wrongly read total pass without a look at the document (COG-13) and proposed C. The developer decided A: at month-end the clerks need it for recurring invoices, and the effect is watched through metrics M-2 and M-4.
- Affects: REQ-006, REQ-102, 01-brief (Scope), `DESIGN.md` (Colors, Layout)
- Changes from earlier stage: brief version 1 had listed a dark theme as "Could".

## D-2026-11-24-claude-01 Stack

- Date: 2026-11-24
- By: claude
- Status: confirmed by the developer on 2026-11-26
- Decision: TypeScript and React with Vite; TanStack Query for server data; TanStack Table for the table; React Aria Components for dialog, popover, menu, combobox and tooltip; pdf.js for the document, loaded only when the side panel first opens; Vitest and Testing Library for component tests, Playwright for end-to-end tests; ESLint and `tsc` as project checks.
- Options considered: A, as decided; B, the ERP vendor's own extension framework; C, a Python dashboard framework.
- Reason: the repository was empty. The work is done in a desktop browser; the developer maintains TypeScript; the ERP offers a REST API. A gives control over keyboard handling, URL state and loading states, which B and C limit (`references/stack-adaptation.md`). The table library is headless, so row height and columns follow `DESIGN.md`.
- Affects: all code; REQ-101, REQ-103
- Changes from earlier stage: none
