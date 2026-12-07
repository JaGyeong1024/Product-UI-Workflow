<!-- Worked example for a fictional product (example-payables). Every fact in it, including the sources, is invented for illustration. Replace the content with the project's own. Keep the headings, the field names and the ID formats. Write in the developer's language; keep IDs and file names in English. -->

# Planning brief: example-payables

Version 2 · 2026-11-26 · claude (version 1: 2026-11-24)

Every fact below is labeled **real** (with its source), **sample**, or **assumption** (with how it will be checked).

## Problem

### Target users
Three accounts-payable clerks at one company. Each has done this work for more than two years and knows the suppliers and the ERP system. A fourth person, the auditor, reads the records and changes nothing. (real · source: developer, 2026-11-24)

### When the problem occurs
Every working day, for every supplier invoice that arrives by email as a PDF: about 340 invoices a day for the team, about 110 per clerk. At month-end the queue reaches about 2,000 open invoices. (real · source: ERP export of October 2026, 7,140 invoices in 21 working days)

### Current method and its limits
1. The clerk opens the PDF from the shared mailbox.
2. The clerk reads the purchase order number on the invoice and types it into the ERP search.
3. The clerk compares supplier, lines, quantities, unit prices, tax and total between the PDF and the ERP screen, by eye, switching windows.
4. The clerk types the invoice number, date and total into the ERP approval form and approves, or writes an email to the buyer.

Limits: the comparison is done from memory across two windows; the typed values are a second source of error; nothing shows which invoices are due first. (real · source: observation of two clerks by the developer, 40 invoices, 2026-11-18)

### Evidence
- Median time per invoice: 3 min 40 s. (real · source: the observation above, stopwatch)
- Overpayments corrected afterwards: 14 in the third quarter of 2026, each one an invoice total above the purchase order that was approved. (real · source: finance correction log, Q3 2026)
- Invoices without a purchase order number: 8%. (real · source: the ERP export)
- "I lose my place every time the phone rings." (real · source: clerk, during the observation, quoted by the developer)

## Usage context

- Frequency: about 110 invoices per clerk per day, in sessions of one to two hours. (real · ERP export)
- Device and screen: desktop monitors at 1920×1080 in the office (real · developer); laptops at 1366×768 on days at home, about one day a week (assumption · to be checked by asking the clerks before the Verify stage).
- Tools used alongside: the ERP system, the shared mailbox, the phone. (real · observation, 2026-11-18)
- Data per screen: a typical queue of 120 invoices and a maximum of 2,000 (real · ERP export). Longest supplier name 74 characters (real · supplier master data). Lines per invoice: median 4, maximum 60 (real · ERP export). 8% of invoices have no purchase order number (real · ERP export).
- Invoices with a difference above the tolerance: about 9%, so about 10 marked invoices per clerk per day. (real · ERP export: 643 of 7,140 invoices were approved with a note about a difference)
- Roles: clerk → sees the queue, approves, holds, rejects, corrects fields. Auditor → sees everything, changes nothing. (real · developer, 2026-11-24)
- Interruptions: phone calls from suppliers and buyers, about six a day per clerk (assumption · to be checked with the clerks' call log before the Verify stage).
- Data that changes on its own: new invoices arrive during the day; another clerk may handle an invoice that is in this clerk's queue; the extraction of a new invoice finishes some seconds after it arrives. (real · developer, 2026-11-24; the extraction time is an assumption · to be measured with the document service in the Build stage)
- Monitoring goals: not applicable. The screen is a work queue, not a display of a changing system.
- Errors that matter (the first is real · finance correction log, Q3 2026; the other three are assumptions · to be checked with the clerks and the correction log before the Design gate):
  - approving an invoice whose total is above the purchase order → an overpayment that finance has to recover from the supplier
  - approving the wrong row → the same, plus a payment to the wrong document
  - paying the same invoice twice → recovery, and a strained supplier relationship
  - holding an invoice past its due date → late fees

## Solution

### Core features
- A queue of the invoices waiting for review, ordered by due date → addresses "nothing shows which invoices are due first" · REQ-001
- The invoice document beside its extracted fields and the matching purchase order → addresses "comparison from memory across two windows" · REQ-002
- Differences between invoice and purchase order marked on the field → addresses the overpayments · REQ-003
- Approve, hold and reject from the queue with one key → addresses the time per invoice · REQ-004
- Correcting an extracted field → addresses wrong extractions · REQ-005
- Approving several invoices without differences at once → addresses the time per invoice · REQ-006

### AI role
One AI function: reading the invoice.
- Task: extract supplier, invoice number, invoice date, due date, purchase order number, lines, tax and total from the PDF.
- Input: the PDF.
- Output: the fields, each with the place in the PDF it was read from, or "not found".
- Where a person checks or corrects it: in the side panel, every extracted field sits beside the place in the document it came from; the clerk can correct any field before deciding (REQ-005).
- Why AI and not rules: the invoices come from about 900 suppliers in their own layouts (real · supplier master data); templates per supplier would have to be maintained by hand.
- Why the comparison is not AI: comparing an extracted value with the purchase order is arithmetic. It is done by rule (a difference above 1% or 5.00 EUR is marked), so that the clerk can predict it. (the tolerance is real · source: the finance department's approval policy, section 4, supplied by the developer on 2026-11-24)
- When it is wrong or unavailable: a field that was not found is shown as "Not found" and the clerk types it. If the extraction service is down, the invoice appears with all fields "Not found" and the document beside them, and the manual path works.
- What a wrong result costs, and how the clerk would notice: a wrongly read total that happens to equal the purchase order hides an overpayment. The clerk notices only by reading the document, so the total is always shown beside its place in the PDF, and corrected fields stay marked.
- What the product tells the clerk about its capability and limits: the side panel says that the fields were read from the document by software and can be wrong. The extraction service returns no calibrated confidence, so none is shown. The share of fields corrected in the last 30 days is shown in the header's information popover.
- An agent acting for the user: not applicable. Nothing is approved without a clerk's key press.

## Experience draft

### Core flow
1. The clerk opens the queue. The invoice due first is selected and shown in the side panel.
2. The clerk reads the marked differences and checks those fields against the document.
3. No difference: the clerk approves. The next invoice is selected.
4. A difference: the clerk corrects the field if the extraction was wrong, or puts the invoice on hold with a reason, or rejects it with a reason.

### Main screens
- Invoice queue (SCR-001): filters, the table of invoices, the side panel with the document, the fields and the purchase order.

## Scope and plan

- In scope: the queue, the side panel, approve, hold, reject, correction, bulk approval, the auditor's read-only view.
- Out of scope: phones and tablets, a dark theme, supplier master data, the payment run itself (D-2026-11-26-dev-01).
- Stack: TypeScript, React, TanStack Query and Table, React Aria Components, Vite; Vitest, Testing Library and Playwright for tests (D-2026-11-24-claude-01, confirmed by the developer).
- Data sources and how they are obtained: invoices, purchase orders and decisions through the ERP's REST API (existing); extraction through the company's document service (existing). During the build, a mock API with sample data: `npm run api:mock`.
- Schedule: Plan to 25 Nov, Design to 1 Dec, Build to 9 Dec, Verify to 18 Dec 2026. Metrics M-1 and M-4 are measured within the Verify stage; M-2 needs a full quarter of use and is reported after it.
- Risks and responses:
  - Real invoices cannot leave the finance network → the build uses sample PDFs; the developer runs the AI check on real invoices inside the network before the Verify gate.
  - The clerks are busy at month-end → user sessions are planned for 14 to 16 Dec, after the close.

## Success metrics

- M-1 Time per invoice (median): baseline 3 min 40 s (real · observation, 2026-11-18) → target 2 min or less · method: the same observation, two clerks, 40 invoices, in the sessions of 14 to 16 Dec · needs real users: yes
- M-2 Overpayments corrected afterwards: baseline 14 per quarter (real · finance correction log) → target 5 or fewer in the first full quarter · method: the same log · needs real users: yes, and a quarter of use
- M-3 Operating time to approve an invoice that has no difference, after the comparison: baseline 10.95 s (expert estimate, KLM) → target 2 s or less · method: KLM estimate with `scripts/klm.py` (see FLOW-01) · needs real users: no · this is an estimate, not a measurement
- M-4 Wrong extracted fields accepted by the clerk: baseline none, the function is new → target 2% or less of the wrong fields in a test set with known answers · method: 60 invoices, 12 of them with wrong fields, two clerks · needs real users: yes
- M-5 Response time at the maximum queue: target as in REQ-101 · method: measured in the running app with DS-02 · needs real users: no
