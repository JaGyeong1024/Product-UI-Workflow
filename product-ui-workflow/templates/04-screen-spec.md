<!-- Worked example for a fictional product (example-payables). Every fact in it is invented for illustration. Replace the content with the project's own. Keep the headings, the field names and the ID formats. One file per screen, as docs/ux/04-screens/SCR-nnn.md. Write in the developer's language; keep IDs and file names in English. -->

# SCR-001 Invoice queue

Version 3 · 2026-12-07 · claude · Status: built, with open findings F-2026-12-07-claude-01 and F-2026-12-07-claude-02

## Overview

- Purpose: the clerk goes through the invoices waiting for review, compares each with its purchase order, and approves, holds or rejects it.
- Route: `/invoices?view=review|hold|approved&q=&supplier=&diff=&sort=&selected=`
- Entry points: the product's start page; a link to one invoice from an email (`/invoices?selected=INV-20418`).
- Roles: clerk (all actions); auditor (the same view without ⑤, read-only).
- Requirements: REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-101, REQ-102, REQ-103
- Flows: FLOW-01 steps 1 to 4

## Layout

The numbers mark the elements described below. Names, numbers and counts in the sketch and in quoted texts are sample values.

```
+----------------------------------------------------------------------------------------------+
| ① Invoices   [To review 118 | On hold 7 | Approved today 64]      updated 10:42   (i)  (k)   |
+----------------------------------------------------------------------------------------------+
| ② [/ Search invoice, PO or supplier]  [Supplier ▾]  [Difference: all | with | without]       |
+--------------------------------------------------+-------------------------------------------+
| ③ ! Supplier   Invoice no.  PO no.   Due   Amount | ④ INV-20418 · Halden Fasteners Ltd        |
|   ▲ Halden…    INV-20418    PO-7731  9 Dec  4,980 |   +-----------------+-------------------+ |
|     Brightwel… INV-20419    PO-7702  9 Dec    612 |   | invoice PDF     | fields | PO value | |
|     …                                             |   |                 | lines  | PO lines | |
|                                                   |   +-----------------+-------------------+ |
|                                                   | ⑤ [Approve A] [Put on hold H] [Reject R]  |
+--------------------------------------------------+-------------------------------------------+
  ⑥ snackbar and toast, bottom left
```

Target screens: 1920×1080 (window height 960 px): 22 rows visible, table 1200 px, side panel 720 px. 1366×768 (window height 650 px): 14 rows visible, table 806 px with the columns "PO no." and "Invoice date" hidden, side panel 560 px with the purchase order values under the invoice fields instead of beside them (D-2026-12-04-claude-01).

What is seen first: the selected row and the marked differences in the side panel. Primary action: "Approve" in ⑤, the only filled button on the page. Exceptions: rows with a difference carry the triangle marker in `danger` in the first column; no other element on the page uses `danger`.

## Elements

### ① Page header
- Component: page title; segmented control (three views of the same table); caption for data age; two icon buttons with tooltips.
- Content: the count per view is the number of invoices in it; "updated 10:42" is the time of the last successful load.
- Behavior: choosing a segment changes `view` in the URL and keeps the other filters. `(i)` opens a popover: "Fields are read from the document by software and can be wrong. In the last 30 days clerks corrected 3.1% of them." `(k)`, the keyboard icon, opens the keyboard list; the key `?` does the same.
- Permission: clerk, auditor.
- States: ST-001.

### ② Filter bar
- Component: search input; combobox (supplier); segmented control (difference).
- Content: search matches invoice number, purchase order number and supplier name. The placeholder is one of the two places where "PO" stands for "purchase order" (`DESIGN.md`, Voice and terms).
- Behavior: typing searches after 250 ms without a key press; the result count replaces the view's count while a filter is set; every filter is written to the URL; `/` moves focus here; `Esc` clears the search.
- Default: no filter; difference "all".
- States: ST-003.
- Messages: MSG-002.

### ③ Invoice table
- Component: data table (TanStack Table), virtualized rows, sticky header, first two columns sticky.
- Content: one row per invoice; see "Data".
- Behavior: a click or `J`/`K` selects a row and shows it in ④; the checkbox column selects for the bulk action, which then appears above the table with the count ("Approve 18 · 2 with a difference are left out"); a click on a header sorts.
- Permission: the checkbox column is not shown to the auditor.
- States: ST-001, ST-002, ST-003, ST-004, ST-006.
- Messages: MSG-001, MSG-002, MSG-003, MSG-006.

### ④ Side panel
- Component: side panel beside the table (not a modal); PDF viewer; field list with three columns (label, invoice value, purchase order value); line table.
- Content: header fields (supplier, invoice no., invoice date, due date, PO no., tax, total), then the lines (description, quantity, unit price, line total), each beside the purchase order's value.
- Behavior: focusing a field outlines the place in the PDF it was read from; `E` edits the focused field, `Enter` saves, `Esc` cancels; a field with a difference shows the triangle icon in `danger`, the word "Difference", both values and the signed difference; a corrected field shows the pencil icon and "Corrected by" with the clerk's name.
- Validation: amounts accept digits, one decimal separator and a minus sign; dates accept `7 Dec 2026` and `2026-12-07`.
- Permission: the auditor cannot edit.
- States: ST-004, ST-005.
- Messages: MSG-003, MSG-005, MSG-007.

### ⑤ Action bar
- Component: one primary button ("Approve A"), two secondary buttons ("Put on hold H", "Reject R"); a popover with a reason field for hold; a dialog for reject.
- Behavior: `A` approves when no difference is marked; with a marked difference it moves focus to the first marked field and the button reads "Approve with difference…", which asks for a reason. After any decision the next row is selected.
- Permission: clerk only.
- Messages: MSG-004, MSG-005, MSG-008.

### ⑥ Snackbar and toast
- Component: snackbar with one action, bottom left, 10 s; toast without an action, in the same place, 6 s.
- Behavior: "Undo" returns the invoice to the queue and selects it; `Z` does the same. "Try again" sends the approval again.
- Messages: MSG-004 and MSG-008 (snackbar), MSG-006 (toast).

## Data

- Difference: marker, sortable, filterable (② difference), source `hasDifference`
- Supplier: text, left, cut with an ellipsis after one line, sortable, filterable (② supplier), source `supplier.name`
- Invoice no.: text with tabular numerals, left, sortable, source `number`
- PO no.: text, left, "Not found" when missing, source `purchaseOrder.number`
- Invoice date: date `7 Dec 2026`, left, sortable, source `issuedOn`
- Due date: date `7 Dec 2026`, left, sortable, source `dueOn`; overdue dates carry the word "overdue"
- Amount: number `12,345.60 EUR`, right, sortable, source `total` and `currency`
- Default sort: due date ascending, then invoice number.
- Paging: virtualized; the server returns pages of 200 rows.
- Scale assumptions: typical 120 rows, maximum 2,000; supplier name up to 74 characters; up to 60 lines per invoice.

## Events

- Another clerk handles an invoice in this queue: server event → the row shows "Approved by M. Okafor" in `text-tertiary` and is removed at this clerk's next action; the count in ① changes at once.
- A new invoice arrives: server event → the count in ① changes; the row is added at its place in the sort order without moving the selected row on screen.
- The extraction of a selected invoice finishes: server event → ST-005 ends and the fields appear.

## States

- Loading, first load: ST-001
- Empty, all done: ST-002
- Empty, no results for the filters: ST-003
- Error, the queue or the invoice failed to load: ST-004
- AI states, extraction running and field not found: ST-005
- Conflict, the invoice was already handled: ST-006

## Keyboard

As in `DESIGN.md`, "Keyboard": `J`/`K` or the arrow keys, `A`, `H`, `R`, `E`, `Z`, `/`, `?`, `Esc`, `Enter`. Single-key shortcuts act only while the table or the side panel has focus.

## Design claims

Each claim is tested by operating the built screen (SUB-01).

- DC-1: A clerk approves an invoice that has no marked difference with one key press, without using the mouse. · basis: REQ-004, COG-09 · verified in build: yes (TS-001)
- DC-2: For an invoice of up to 12 lines at 1920×1080, every value the clerk compares, on the invoice and on the purchase order, is visible without scrolling. · basis: REQ-002, COG-02 · verified in build: yes (screenshot `scr-001-1920-12-lines.png`)
- DC-3: After approve, hold or reject, the next invoice is selected and shown; the clerk never selects a row by hand to continue. · basis: REQ-004, COG-08 · verified in build: yes (TS-001 for approve, TS-002 for hold, TS-007 for reject)
- DC-4: A field corrected by a clerk stays marked as corrected, and the value the extraction read is one step away. · basis: REQ-005, COG-13 · verified in build: yes (TS-002)
- DC-5: After a reload, and in a second window opened from the URL, the same filters, sort and selected invoice appear. · basis: REQ-001, COG-08 · verified in build: yes (TS-001, step 6)
- DC-6: The rows in the table always belong to the text in the search field. · basis: REQ-101, COG-12 · verified in build: no, false on a slow network (TS-003, F-2026-12-07-claude-02)

## Errors and defenses

- Approving the wrong row · slip · the selected row is marked in the table and named in the side panel's title; "Undo" for 10 s and from "Approved today" until 17:00
- Approving without reading a difference · lapse · `A` does not approve while a difference is marked; it moves focus to the first marked field
- Accepting a wrongly read total · mistake · the total sits beside its outlined place in the document; a corrected field stays marked; no confidence figure is shown that could be taken for certainty
- Believing that a small difference is within the rule · mistake · the field shows both values and the rule ("more than 1% or 5.00 EUR")
- Deciding on an invoice a colleague already handled · slip · ST-006: nothing is changed, and the message names who decided and when

## Exceptions and open questions

- How long may an invoice stay on hold before the buyer is reminded? · raised by claude · 2026-11-30 · waits for the developer

## Change history

- v3 2026-12-07 claude: DC-6 marked false after the Build review; status and open findings added.
- v2 2026-12-04 claude: the side panel widened from 640 to 720 px (F-2026-12-01-claude-02); at 1366×768 the purchase order values are shown under the invoice fields (D-2026-12-04-claude-01).
- v1 2026-11-30 claude: first version (D-2026-11-30-claude-01).
