# Work-screen patterns: data and repeated use

Tables, filters, forms, dashboards, real-data scale and efficiency for frequent tasks. Use in the Design stage (efficiency, data presentation) and when checking a build. Each section says what to decide and what usually goes wrong. Generated-UI defaults to avoid are in `ai-default-patterns.md`.

## Data tables

- Decide column priority. The identifying column comes first and can be sticky; low-priority columns can be hidden by default and shown via a column chooser.
- Right-align numbers and use tabular (fixed-width) numerals so digits line up. Left-align text. Put units in the header, not in every cell.
- Show the sort state in the header, and make the default sort match the most common task.
- Long text: truncate with an ellipsis and make the full value reachable (tooltip, expand, detail panel). Never let one long value break the layout.
- Row actions: one or two frequent actions visible, the rest in a menu. Bulk selection with a visible count and the bulk actions next to it.
- Large row counts: paginate or virtualize. A common rule of thumb is to virtualize lists beyond about 50 rendered items (Vercel Web Interface Guidelines).
- Distinguish "no data yet", "no results for these filters" and "failed to load". Each needs different copy and a different action.
- Loading: keep the table frame and headers, use row skeletons, and do not let the layout jump when data arrives.
- Inline editing only for quick single-field changes; say clearly when a change is saved.

## Filters and search

- Show active filters as removable chips, with a "clear all".
- Show the result count, and update it as filters change.
- Search: debounce typing, keep the query visible, highlight matches when useful.
- Zero results: say which filters caused it and offer to remove them.
- Let users save frequently used filter combinations as views when the same filters are set repeatedly.

## Forms

- Visible labels (placeholders are not labels), correct input types, sensible defaults.
- Validate on blur or submit, not on every keystroke. Show errors next to the field and focus the first error on submit.
- Never clear what the user typed because of an error.
- Long forms: save drafts automatically, and warn before leaving with unsaved changes.
- Group related fields; put rarely used fields behind "more options".

## Dashboards and charts

- Start from the decision the viewer makes. Each chart should answer a question tied to that decision.
- Key numbers come with comparison and context: period, previous value or target, unit.
- Choose the chart by the data's shape: trend over time → line; comparison across categories → bar; part of whole → stacked bar (pie only for a few parts); distribution → histogram or box plot.
- Show data freshness ("updated 5 minutes ago") and the time range, and let users change the range.
- Allow drill-down from a number to the rows behind it.
- No decorative charts; if a number is enough, show the number.

## Real-data scale

Design and test with these cases, not only the happy sample:
- 0 items, 1 item, a typical amount, the realistic maximum (often thousands)
- the longest realistic text in each field, in every language the product supports; text length and line-breaking rules differ between scripts, so check each language's rules (for example, CJK characters are wider than Latin ones, and some languages break lines only at word boundaries)
- numbers, currency, dates and units formatted through the platform's locale APIs (for example `Intl.NumberFormat`, `Intl.DateTimeFormat`), never by string concatenation
- missing and null values, zero, negative numbers, very large numbers
- dates across time zones and date boundaries
- slow and failing network responses

## Repeated-use efficiency

- Identify the tasks done many times a day; optimize those first, even at some cost to first-time ease.
- Keyboard shortcuts for frequent actions; a command palette for large apps; full keyboard support in tables and forms.
- Remember last-used settings, filters and choices.
- Avoid modal interruptions in frequent flows. Use inline editing or side panels instead of page jumps when context must stay visible.
- No animation on actions done many times a day (VIS-09).
- Compare alternatives for the frequent tasks with a KLM estimate (see `evaluation.md`).
- Place the controls of frequent actions close to where the pointer already is; see "Pointing and choosing" in `evaluation.md`.
