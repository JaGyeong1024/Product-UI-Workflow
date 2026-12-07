<!-- Worked example for a fictional product (example-payables). Every fact in it is invented for illustration. Replace the content with the project's own. Keep the headings, the field names and the ID formats. Write in the developer's language; keep IDs and file names in English. -->

# Requirements: example-payables

Version 4 · 2026-12-07 · claude (version 1: 2026-11-24; version 2: 2026-11-26, REQ-006 rewritten after F-2026-11-25-claude-02; version 3: 2026-12-01, the density setting recorded as out of scope; version 4: statuses set to "built")

Priority uses MoSCoW: Must, Should, Could, Won't (this time). A status of "built" is a claim that every acceptance criterion holds in the running app; the Build review checks it.

## Functional requirements

### REQ-001 Queue ordered by due date
- Priority: Must
- Description: the clerk sees the invoices waiting for review, the one due first on top.
- Addresses: nothing shows which invoices are due first (01-brief, Current method)
- Source: observation of two clerks, 2026-11-18
- Acceptance criteria:
  - Given 120 invoices waiting, when the clerk opens the queue, then they are sorted by due date ascending and the first is selected.
  - Given filters, a sort and a selected invoice, when the clerk reloads the page or opens its URL in a second window, then the same filters, sort and selection appear.
  - Given another clerk handles an invoice in this queue, then its row is marked with that clerk's name within 5 s and leaves the queue at the next action.
- Screens: SCR-001
- Status: built

### REQ-002 Document, fields and purchase order side by side
- Priority: Must
- Description: for the selected invoice the clerk sees the PDF, the extracted fields and the values of the matching purchase order in one view.
- Addresses: comparison from memory across two windows
- Source: observation; quote in 01-brief
- Acceptance criteria:
  - Given an invoice of up to 12 lines at 1920×1080, then every header field, every line and the purchase order values are visible without scrolling the panel.
  - Given the clerk focuses a field, then the place in the PDF it was read from is outlined and scrolled into view.
  - Given an invoice without a purchase order number, then the panel says so and offers a search for the purchase order by supplier.
- Screens: SCR-001
- Status: built

### REQ-003 Differences marked on the field
- Priority: Must
- Description: a value on the invoice that differs from the purchase order is marked where it stands, with both values and the difference.
- Addresses: overpayments (14 in Q3 2026)
- Source: finance correction log; the tolerance of 1% or 5.00 EUR is the finance department's approval policy, section 4 (01-brief, AI role)
- Acceptance criteria:
  - Given a total, unit price or quantity that differs from the purchase order by more than 1% or more than 5.00 EUR, then the field shows the icon, the word "Difference", both values and the signed difference.
  - Given at least one difference, then the row in the queue shows the difference marker, and the queue can be filtered to rows with or without one.
  - Given a difference within the tolerance, then both values are shown and the field is not marked.
- Screens: SCR-001
- Status: built

### REQ-004 Decide from the queue with one key
- Priority: Must
- Description: the clerk approves, holds or rejects the selected invoice without leaving the queue; the next invoice is then selected.
- Addresses: time per invoice (3 min 40 s)
- Source: observation
- Acceptance criteria:
  - Given an invoice without a marked difference, when the clerk presses `A`, then one approval is sent, the row leaves the queue, the next row is selected, and a snackbar offers "Undo" for 10 s.
  - Given an invoice with a marked difference, when the clerk presses `A`, then nothing is approved and the first marked field receives focus; approving it needs a reason.
  - Given `H` or `R`, then the clerk is asked for a reason, and the decision is sent only with one.
  - Given the approval fails, then the row stays, and the message says that the invoice is still in the queue.
  - Given an approved invoice, then the clerk can return it to the queue from "Approved today" until the payment batch is created at 17:00 (real · source: developer, 2026-11-24).
- Screens: SCR-001
- Status: built

### REQ-005 Correct an extracted field
- Priority: Must
- Description: the clerk replaces a value the extraction read wrongly or did not find.
- Addresses: wrong extractions (01-brief, AI role)
- Source: AI role analysis
- Acceptance criteria:
  - Given the clerk edits a field and confirms, then the new value is saved, the differences are computed again, and the field is marked "Corrected" with the clerk's name.
  - Given a corrected field, then the value the extraction read is one step away (tooltip and field history).
  - Given a field the extraction did not find, then it shows "Not found" and never a value.
- Screens: SCR-001
- Status: built

### REQ-006 Approve several invoices at once
- Priority: Should
- Description: the clerk selects several invoices without a marked difference and approves them together.
- Addresses: time per invoice
- Source: developer, 2026-11-24
- Acceptance criteria:
  - Given a selection that contains an invoice with a marked difference, then the bulk action says how many will be approved and how many are left out, before it runs.
  - Given 20 selected invoices of which 2 fail on the server, then the result names the 18 approved and the 2 that failed, and the 2 stay selected.
- Screens: SCR-001
- Status: built

## Non-functional requirements

### REQ-101 Response time at the maximum queue
- Priority: Must
- Description: with 2,000 invoices in the queue, the frequent actions stay within the limits that keep the clerk's flow of thought.
- How it is checked: measured in the running app with DS-02, naming machine and browser: moving to the next invoice within 0.1 s; sorting, filtering and opening an invoice's fields within 1 s; the first page of the PDF within 2 s.

### REQ-102 Screens supported
- Priority: Must
- Description: the queue works at 1920×1080 and at 1366×768 in current Chrome and Edge on desktop.
- How it is checked: screenshots at both sizes with DS-02 and DS-03; 22 and 14 rows visible, as the screen spec says.

### REQ-103 Accessibility
- Priority: Must
- Description: the core flow meets WCAG 2.2 AA.
- How it is checked: an automated checker on every state of SCR-001, a keyboard-only pass through FLOW-01, and a screen-reader pass through FLOW-01 (`references/accessibility.md`).

## Out of scope

- Phones and tablets · the work is done at a desk (D-2026-11-26-dev-01)
- Dark theme · not asked for by the clerks (D-2026-11-26-dev-01)
- Editing purchase orders · belongs to the buyers' tool
- A density setting · all clerks use the same monitors (open finding F-2026-12-01-claude-03)
