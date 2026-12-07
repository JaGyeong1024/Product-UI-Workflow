<!-- Worked example for a fictional product (example-payables). Every fact in it is invented for illustration. Replace the content with the project's own. Keep the headings, the field names and the ID formats. Write in the developer's language; keep IDs and file names in English. -->

# Information architecture and flows: example-payables

Version 1 · 2026-11-30 · claude

## Menu structure

The product has one page. Its three views are a segmented control in the page header, not menu entries, because they show the same table with a different filter.

- Invoices · SCR-001 · clerk, auditor
  - To review (default)
  - On hold
  - Approved today

## Roles and access

- Clerk: can see all three views; can approve, put on hold, reject, correct fields, undo.
- Auditor: can see all three views and every field history; cannot change anything. The action bar is not shown to the auditor; the server refuses the actions as well.

## Navigation rules

- Location indicator: the page title "Invoices" and the selected segment.
- Kept in the URL: view, search text, supplier filter, difference filter, sort, selected invoice. Example: `/invoices?view=review&supplier=Halden&diff=none&sort=due&selected=INV-20418`.
- Back behavior: the browser's back button returns to the previous view with its filters, sort, scroll position and selection.

## User flows

### FLOW-01 Review and approve invoices from the queue
- Trigger: the clerk starts a session of invoice work.
- Frequency: about 110 invoices per clerk per day (01-brief).
- Steps:
  1. SCR-001: the clerk opens `/invoices` → the "To review" view, sorted by due date; the first invoice is selected and shown in the side panel.
  2. SCR-001 ④: the clerk reads the marked fields and compares them with the outlined place in the document.
  3. SCR-001 ⑤: the clerk presses `A` → the approval is sent, the row leaves the queue, the next invoice is selected, the snackbar offers "Undo".
  4. Repeat from step 2.
- Branches and failures:
  - at step 2, the extraction read a field wrongly → `E`, correct it, `Enter`; the differences are computed again (REQ-005)
  - at step 2, a real difference → `H` with a reason, or `R` with a reason (REQ-004)
  - at step 3, the invoice was handled by another clerk meanwhile → ST-006; nothing is changed; the next invoice is selected
  - at step 3, the approval fails → the row stays; MSG-008 with "Try again"
  - the clerk is interrupted → on return, the same invoice is selected and an unconfirmed edit is still in its field
- End state: the queue is empty (ST-002) or the clerk stops; every decision is in the ERP with the clerk's name and time.
- KLM estimate for step 3, the operating time after the comparison (an estimate for a skilled user making no errors, not a measurement; computed with `scripts/klm.py`):
  - current method in the ERP, `M P BB H 10K K H M P BB M P BB` (point to the search field and click, move the hand to the keyboard, type a ten-character purchase order number, Enter, move the hand to the mouse, point to "Approve" and click, point to the confirmation and click): 10.95 s
  - new, with the key, `M K` (the hand is on the keyboard): 1.55 s
  - new, with the mouse, `M P BB` (the hand is on the mouse): 2.65 s

```mermaid
flowchart LR
  A[Open queue] --> B[Read marked fields]
  B -->|no difference| C[Approve: A]
  B -->|extraction wrong| D[Correct field: E]
  D --> B
  B -->|real difference| E[Hold: H or Reject: R, with reason]
  C --> F[Next invoice selected]
  E --> F
  F --> B
```
