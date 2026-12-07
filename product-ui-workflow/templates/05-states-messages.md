<!-- Worked example for a fictional product (example-payables). Every fact in it is invented for illustration. Replace the content with the project's own. Keep the headings, the field names and the ID formats. Write in the developer's language; keep IDs and file names in English. -->

# States and messages: example-payables

Version 2 · 2026-12-04 · claude (version 1: 2026-11-30)

## States

### ST-001 Queue: first load
- Applies to: SCR-001 ①, ③
- Trigger: the page is opened and the first page of rows has not arrived.
- Shown: the page frame, the header without counts, the table header and 22 skeleton rows. The side panel is empty.
- Message: none
- Actions: none
- Recovery: ends in rows, in ST-002 or in ST-004.

### ST-002 Queue: all done
- Applies to: SCR-001 ③
- Trigger: the "To review" view has no invoice and no filter is set.
- Shown: the table header stays; the message replaces the rows; the side panel is empty.
- Message: MSG-001
- Actions: "Show invoices on hold"
- Recovery: a new invoice appears as a row without a reload.

### ST-003 Queue: no results for the filters
- Applies to: SCR-001 ②, ③
- Trigger: filters or a search exclude every invoice.
- Shown: the filter bar stays as set; the message replaces the rows.
- Message: MSG-002
- Actions: "Clear filters"
- Recovery: clearing or changing a filter.

### ST-004 Queue or invoice failed to load
- Applies to: SCR-001 ③ and ④, each on its own
- Trigger: the request for the rows, or for the selected invoice, fails or takes longer than 10 s.
- Shown: the failed region shows the message; the other region keeps working. Rows already loaded stay visible.
- Message: MSG-003
- Actions: "Try again"
- Recovery: a successful retry replaces the message with the content.

### ST-005 Extraction running, and field not found
- Applies to: SCR-001 ④
- Trigger: the invoice arrived and its extraction has not finished; or it finished without finding a field.
- Shown: while running, the document is shown and the fields are skeletons under the caption "Reading the document…". Afterwards a field that was not found shows the question-mark icon and "Not found".
- Message: MSG-007 on a field that was not found
- Actions: `E` to enter the value; approve, hold and reject work as soon as the document is shown.
- Recovery: if the extraction fails or takes longer than 30 s, all fields show "Not found" and the clerk enters what is needed.

### ST-006 Invoice already handled
- Applies to: SCR-001 ③, ⑤
- Trigger: the clerk decides on an invoice that another clerk decided on since it was loaded (the server answers with a conflict).
- Shown: nothing is changed; the row shows who decided; the next invoice is selected.
- Message: MSG-006
- Actions: none
- Recovery: the row leaves the queue at the next action.

## Messages

Invoice numbers, names, times and filter values inside the texts are sample values that stand for the variable part.

### MSG-001
- Used in: ST-002, SCR-001 ③
- Type: empty-state text
- Text: "No invoices to review. New invoices appear here as they arrive."
- Button labels: "Show invoices on hold"
- Technical detail shown: none

### MSG-002
- Used in: ST-003, SCR-001 ③
- Type: empty-state text
- Text: "No invoice matches supplier 'Halden' and 'with difference'."
- Button labels: "Clear filters"
- Technical detail shown: none

### MSG-003
- Used in: ST-004, SCR-001 ③ and ④
- Type: inline error in the region
- Text: "The invoices could not be loaded because the server did not answer. Nothing was changed."
- Button labels: "Try again"
- Technical detail shown: request ID, behind "Details"

### MSG-004
- Used in: SCR-001 ⑥
- Type: snackbar with one action
- Text: "INV-20418 approved."
- Button labels: "Undo"
- Technical detail shown: none

### MSG-005
- Used in: SCR-001 ⑤ (hold popover, reject dialog, approve with difference)
- Type: inline error under the reason field
- Text: "Enter a reason. The buyer sees it with the invoice."
- Button labels: none
- Technical detail shown: none

### MSG-006
- Used in: ST-006, SCR-001 ⑥
- Type: toast
- Text: "INV-20418 was already approved by M. Okafor at 10:42. Nothing was changed."
- Button labels: none
- Technical detail shown: none

### MSG-007
- Used in: ST-005, SCR-001 ④
- Type: inline text on the field
- Text: "Not found in the document. Enter the value from the document."
- Button labels: none
- Technical detail shown: none

### MSG-008
- Used in: SCR-001 ⑥
- Type: snackbar with one action
- Text: "INV-20418 could not be approved because the connection was lost. It is still in your queue."
- Button labels: "Try again"
- Technical detail shown: request ID, behind "Details"
