---
# Worked example for a fictional product (example-payables). Every fact in it is invented for illustration.
# Replace the content with the project's own. Keep the keys, the section headings and their order.
# Keep keys and token names in English; write the prose in the developer's language.
# The front matter follows the Google Stitch DESIGN.md format (labeled alpha): check the current
# specification before running that format's own tools on this file.
# This token set is also the starting set for a project that has no visual values yet
# (references/design-system.md, "Where DESIGN.md comes from", case 3).
version: alpha
name: "example-payables"
description: "Invoice queue for accounts-payable clerks who check supplier invoices against purchase orders all day"
colors:
  primary: "#2F5BEA"
  on-primary: "#FFFFFF"
  background: "#FFFFFF"
  surface: "#F7F8FA"
  surface-raised: "#FFFFFF"
  surface-selected: "#EEF3FE"
  border: "#E3E6EB"
  border-strong: "#7C8594"
  text-primary: "#111827"
  text-secondary: "#4B5563"
  text-tertiary: "#626B7A"
  success: "#127A43"
  warning: "#8F5A00"
  danger: "#C62828"
  info: "#1D63C9"
  shadow-raised: "#1118271F"
  shadow-overlay: "#11182729"
  backdrop: "#11182766"
typography:
  page-title:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
  section-title:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  body:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    fontFeature: "tnum"
  table:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18px
    fontFeature: "tnum"
  caption:
    fontFamily: "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
rounded:
  sm: 4px
  md: 6px
  lg: 8px
spacing:
  "1": 4px
  "2": 8px
  "3": 12px
  "4": 16px
  "6": 24px
  "8": 32px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    height: 32px
    padding: 0 12px
  button-secondary:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text-primary}"
    rounded: "{rounded.md}"
    height: 32px
    padding: 0 12px
  input:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text-primary}"
    rounded: "{rounded.md}"
    height: 32px
    padding: 0 8px
  table-header:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-secondary}"
    height: 36px
    padding: 0 12px
  table-row:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text-primary}"
    height: 36px
    padding: 0 12px
    selectedBarWidth: 2px
  page-header:
    backgroundColor: "{colors.background}"
    height: 56px
    padding: 0 16px
  filter-bar:
    backgroundColor: "{colors.surface}"
    height: 48px
    padding: 0 16px
  side-panel:
    backgroundColor: "{colors.background}"
    width: 720px
    widthNarrow: 560px
    padding: 16px
  popover:
    backgroundColor: "{colors.surface-raised}"
    rounded: "{rounded.md}"
    shadow: "0 2px 8px {colors.shadow-raised}"
  dialog:
    backgroundColor: "{colors.surface-raised}"
    rounded: "{rounded.lg}"
    shadow: "0 8px 24px {colors.shadow-overlay}"
    backdropColor: "{colors.backdrop}"
  focus-ring:
    color: "{colors.primary}"
    width: 2px
    offset: 2px
  icon:
    size: 16px
  checkbox:
    size: 24px
    rounded: "{rounded.sm}"
---

## Overview

example-payables is used by three accounts-payable clerks for most of the working day, on 1920×1080 desktop monitors. Each clerk goes through about 110 invoices a day and compares every one with its purchase order. The visual direction serves that comparison: dense, calm, data first. Nothing on the screen is there to look good; an element stays only when it carries information or supports the next action.

Origin of these values: the project had no visual values, so this file started from the token set of the product-ui-workflow template (D-2026-11-30-claude-02). The accent and the typeface are recorded as choices under "Do's and Don'ts".

## Colors

- **Neutrals** carry structure and text. `background` is the page and the table rows. `surface` is the table header, the filter bar and the left column of the side panel. `surface-raised` is for menus and popovers. `surface-selected` is the selected row and nothing else.
- **Text**: `text-primary` for data and labels the clerk reads, `text-secondary` for column headers and field labels, `text-tertiary` for captions and data age.
- **Accent**: `primary` appears on the primary button of an area, on the focus ring and on links. One filled `primary` element per area.
- **Status**: `danger` marks a difference between the invoice and the purchase order that is over the tolerance, and nothing else. `warning` marks what else the clerk has to act on: a field the extraction did not find, an input that was refused, a region that failed to load. `success` marks a completed approval. `info` marks a field the clerk corrected. A status color always comes with an icon and a word; it is never used for decoration or for categories.
- **Borders**: `border` separates rows and regions and is decoration (1.25:1 on `background`). `border-strong` outlines inputs, checkboxes and anything else whose edge is the only thing that marks it (3.72:1 on `background` and 3.35:1 on `surface-selected`, above the 3:1 minimum).
- **Shadows and backdrop**: `shadow-raised`, `shadow-overlay` and `backdrop` are `text-primary` at 12%, 16% and 40% opacity. They appear only in the shadows and the backdrop under "Elevation & Depth".

Contrast, from `scripts/contrast.py --design DESIGN.md` on 2026-11-30: 37 of 37 required pairs pass. The lowest text and status pairs are `text-tertiary` on `surface-selected` at 4.84:1, `success` on `surface-selected` at 4.85:1 and `primary` on `surface-selected` at 4.96:1. `text-primary` is 17.74:1 on `background` and 15.95:1 on `surface-selected`; `on-primary` on `primary` is 5.52:1.

Themes: the product has one theme, light. A dark theme is out of scope (D-2026-11-26-dev-01); if one is added, it is a second color map with the same token names.

## Typography

Five sizes and two weights. No other size or weight appears on any screen.

| Token | Size / line height | Weight | Used for |
|---|---|---|---|
| `page-title` | 20 / 28 px | 600 | the title of the page, once per page |
| `section-title` | 16 / 24 px | 600 | the title of the side panel and of a dialog |
| `body` | 14 / 20 px | 400 | field values, buttons, messages |
| `table` | 13 / 18 px | 400 | table cells and column headers |
| `caption` | 12 / 16 px | 400 | data age, helper text, keyboard hints |

- Amounts, quantities, dates and document numbers use tabular numerals (`tnum`), so that digits line up.
- The typeface is the system interface font of the clerk's machine.
- Labels, buttons and headings use sentence case ("Approve invoice", not "Approve Invoice").
- Messages longer than one line wrap at 72 characters.
- Text that does not fit is cut with an ellipsis, and the whole value appears in a tooltip and in the side panel. Amounts are never cut.

## Layout

- Spacing comes from the scale 4, 8, 12, 16, 24, 32 px. Inside a group (a label and its value, the buttons of one action bar) the gap is 8 px. Between groups it is 24 px. Between the regions of the page it is a 1 px `border`, with no gap.
- Target sizes: 1920×1080 (the monitors) and 1366×768 (the laptops used on days at home). Below 1280 px wide the page scrolls sideways; there is no phone layout (D-2026-11-26-dev-01).
- The page uses the full width. Header 56 px high (`page-header`), filter bar 48 px (`filter-bar`), then the table and the side panel side by side down to the bottom of the window.
- The side panel is 720 px wide at 1920 px and 560 px at 1366 px. It does not cover the table.
- The table header and the first two columns (flag, supplier) stay in place while the rest scrolls.
- Text is left-aligned, numbers right-aligned. Nothing is centered.

## Elevation & Depth

Depth is shown with borders. There are three levels.

| Level | What | Treatment |
|---|---|---|
| base | the page, the table, the side panel | no shadow; 1 px `border` between regions |
| raised | menus, popovers, the snackbar and the toast | `surface-raised`, 1 px `border`, shadow `0 2px 8px` in `shadow-raised` |
| overlay | dialogs | as raised, with shadow `0 8px 24px` in `shadow-overlay` over a `backdrop` layer |

No cards. A group is shown by spacing and a heading, not by a box.

## Shapes

- `rounded.sm` (4 px): tags, checkboxes, the flag marker.
- `rounded.md` (6 px): buttons, inputs, menus.
- `rounded.lg` (8 px): dialogs, the snackbar and the toast.
- An element inside another never has a larger radius than its container. Table rows and the side panel have no radius.

## Components

Component library: React Aria Components 1.x for dialog, popover, menu, combobox and tooltip, styled with these tokens. TanStack Table 8 for the table. No second component library.

- **Buttons**: 32 px high. One `button-primary` per area: "Approve" in the side panel's action bar. "Put on hold" and "Reject" are `button-secondary`. A button's width does not change while it shows "Approving…".
- **Inputs**: 32 px high, `border-strong` outline, visible label above. An error is shown under the field in `text-primary`, with the exclamation icon in `warning`.
- **Data table**: rows and header 36 px. One line per row. The selected row has `surface-selected` and a 2 px `primary` bar on its left edge; the bar means "selected" and nothing else. Sort state is shown in the header.
- **Side panel**: a panel beside the table, not a modal. The invoice document is on the left, the fields with the purchase order values on the right.
- **Dialog**: only for reject, which needs a reason and cannot be undone after the daily payment batch. Buttons are named by their result ("Reject invoice" / "Keep in queue"). Esc cancels; the destructive button is not the default focus.
- **Snackbar**: bottom left, one action ("Undo" or "Try again"). It stays 10 s; an approval can still be returned to the queue afterwards from the "Approved today" view.
- **Toast**: bottom left, no action, 6 s. Used for a result the clerk only has to know about.
- **Tooltip**: text only, for cut-off values and for icon-only buttons.
- Every interactive component defines default, hover, focus, pressed, disabled (with the reason in a tooltip) and loading.
- Icons: Lucide, 16 px in rows and buttons. Nine icons, one meaning each: triangle for "differs from the purchase order", question mark for "not found in the document", pencil for "corrected by a clerk", check for "approved", exclamation mark in a circle for "refused or failed", letter i in a circle for "about the extraction", keyboard for "keyboard list", arrow up or down for the sort direction, chevron for a control that opens a list.

## Do's and Don'ts

Do:
- Show every amount with its currency code and two decimals.
- Put the reason next to the thing it concerns: a difference is marked on the field, not in a banner.
- Use the words in "Voice and terms" and no synonyms.

Don't:
- No cards around groups, no cards inside cards, no shadows on base-level elements.
- No color per supplier, per status view or per column. Color means status.
- No bare numbers: the count in the header says what it counts and as of when.
- No gradients, glows or blur. No emoji as icons. No badge that says "AI".
- No entrance animation, and nothing that moves on hover.
- No sample names or amounts in a shipped view. Sample data lives in `test-data/` and is labeled as sample.
- In copy: no "seamless", "powerful", "easily", "smart"; no "Something went wrong"; no "Oops"; no exclamation marks.

Choices recorded (generated-UI defaults that were decided here, not inherited):
- Typeface: the system interface font, because the clerks read numbers at 13 px all day and the system font is hinted for that on their machines (D-2026-11-30-claude-02).
- Accent: the template's blue `#2F5BEA` is kept. The company's brand color is an orange that would read as a warning next to the status colors (D-2026-11-30-claude-02).
- Theme: light only (D-2026-11-26-dev-01).
- Shell: no sidebar. The product has one page, so a navigation column would take width from the comparison.

## Density

Compact. The clerks scan a queue and compare values, and the brief gives a typical queue of 120 invoices and a maximum of 2,000.

- Table rows 36 px, controls 32 px, panel padding 16 px.
- Visible rows: 22 at 1920×1080 (window height 960 px) and 14 at 1366×768 (window height 650 px).
- Every clickable target is at least 24×24 px; row actions are the whole row height.
- There is no density setting. All three clerks use the same monitors (F-2026-12-01-claude-03 stays open on this point).

## Data formatting

- Locale: `en-GB`. All formatting goes through `Intl.NumberFormat` and `Intl.DateTimeFormat` in `src/lib/format.ts`.
- Amounts: two decimals, thousands separator, currency code after the number in the cell (`12,345.60 EUR`); the column header says "Amount". Credit notes are negative with a minus sign, in `text-primary`, not in red.
- Quantities: up to three decimals, trailing zeros removed, unit in the column header of the line table.
- Dates: `7 Dec 2026`. Times: `10:42`, 24-hour, in the clerk's time zone. A due date is a date without a time and does not shift with the time zone.
- Relative time only for data age ("updated 2 min ago"), with the exact time in a tooltip.
- Differences: the invoice value, the purchase order value and the difference with sign and percentage (`+120.00 EUR, +2.4%`).
- A missing value is shown as "Not found" with the question-mark icon, never as an empty cell, a dash or zero.

## States

- **Loading, first load**: the page frame, the table header and 22 skeleton rows of 36 px. No spinner.
- **Loading, refresh**: the rows stay; a 12 px "Updating…" caption appears next to the data age.
- **Empty**: a title in `body` weight 600, one line in `body`, at most one button, in the table area, left-aligned at the table's first column.
- **Error**: the exclamation icon in `warning`, the message, and "Try again", in the region that failed. The other region keeps working.
- **Disabled**: 40% opacity on the label and the reason in a tooltip.
- **Selected**: `surface-selected` and the 2 px `primary` bar.
- **Extraction running**: the fields show skeleton values and the caption "Reading the document…".
- **Not found by the extraction**: the question-mark icon in `warning` and "Not found".
- **Corrected by a clerk**: the pencil icon in `info`; the value the extraction read is in the tooltip and in the field's history.

Messages are in `docs/ux/05-states-messages.md`.

## Keyboard

Single-key shortcuts work only while the table or the side panel has focus, and can be turned off under the header's keyboard menu (WCAG 2.1.4).

| Key | Action |
|---|---|
| `J` or `↓`, `K` or `↑` | next invoice, previous invoice |
| `A` | approve the selected invoice |
| `H` | put it on hold (asks for a reason) |
| `R` | reject it (opens the dialog) |
| `E` | edit the focused field |
| `Z` | undo the last approval or hold |
| `/` | move focus to the search field |
| `?` | show this list |
| `Esc` | cancel the edit, close the dialog or the menu |
| `Enter` | confirm the edit or the dialog's focused button |

The focus ring is 2 px `primary` with a 2 px offset, on every focusable element. Each button shows its key in its tooltip and, in the action bar, after its label ("Approve A").

## Voice and terms

- Sentence style: plain statements addressed to the clerk as "you", with full stops, the same on every screen.
- An error says what happened, what state the invoice is in, and what to do. No jokes and no apologies.
- Buttons name the result: "Approve", "Put on hold", "Reject invoice", "Keep in queue".

| Term | Means | Not |
|---|---|---|
| Invoice | the supplier's document asking for payment | bill, document |
| Purchase order | the order the invoice is checked against | PO (allowed only in the column header "PO no." and in the search placeholder), order |
| Difference | a value on the invoice that is not the value on the purchase order | mismatch, discrepancy, error |
| Approve | release the invoice for payment | accept, confirm |
| Put on hold | keep the invoice out of payment until a question is answered | park, pause |
| Reject | send the invoice back to the supplier | decline, deny |
| Not found | the extraction did not find the field in the document | missing, empty, N/A |
