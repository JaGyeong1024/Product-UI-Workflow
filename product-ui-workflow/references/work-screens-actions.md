# Work-screen patterns: actions, feedback and components

Actions, long-running jobs, feedback intensity and choosing between similar components. Use in the Design stage (states, alerts, consistency) and when checking a build. Each section says what to decide and what usually goes wrong. Generated-UI defaults to avoid are in `ai-default-patterns.md`.

## Actions

- One primary action per area, visually distinct from secondary actions.
- Destructive actions: prefer undo over confirmation dialogs for frequent actions; use confirmation for rare, high-impact ones, and state exactly what will happen ("Delete 37 records"). Confirmations shown too often get clicked through without reading, which removes their protection.
- In a confirmation, name the buttons by their result ("Delete 37 records" / "Keep records"), not "Yes / No" or "OK". Do not make the destructive button the default focus; Esc cancels.
- Button and link: a button runs an action, a link goes somewhere. Do not style one as the other.
- Bulk actions show their scope before running and report the outcome after, including partial failures.
- Optimistic updates are fine for fast, low-risk actions, with rollback and a visible message if the server rejects them.
- Disabled controls should say why they are disabled (tooltip or helper text).

## Background and long-running jobs

- Show progress, and estimated remaining time when it can be known.
- Let the user leave the page; notify on completion; provide a place to see job history.
- Allow cancel and retry. Report partial failures item by item, with a way to retry only the failed ones.

## Feedback and notifications

Choose the component by how much the message should interrupt the user:

- **Passes by** (the user keeps working): toast for a finished action that needs nothing ("Saved"); tooltip for explaining a term or a number's basis; badge for unseen items (a dot unless the count matters).
- **Stays nearby** (visible until handled): snackbar with one action such as Undo or Retry; banner for something the user must keep in mind (maintenance, a deadline), dismissible; inline message next to the field or row it concerns.
- **Stops the user** (must answer to continue): modal dialog for decisions that are hard to undo; a side panel or sheet when the current screen must stay visible.

Rules:
- Match the interruption to the severity. A modal for a routine confirmation trains users to dismiss modals.
- Never put the only copy of important information, or the only Undo, in something that disappears on a timer; check that auto-dismiss timing leaves enough time to act (WCAG 2.2.1).
- Announce status changes to assistive technology without moving focus (WCAG 4.1.3).
- Celebrate in proportion: a routine save gets a quiet confirmation, not a dialog.

## Choosing between similar components

Name the component precisely in specs, findings and instructions to other agents; the name carries the behavior.

- Switch vs checkbox: a switch applies immediately; a checkbox is submitted with a form.
- Radio buttons vs checkboxes: one choice vs several.
- Tabs vs segmented control: tabs switch between different content groups; a segmented control switches how the same content is viewed (day / week / month).
- Dropdown menu vs select vs combobox: a menu runs an action; a select keeps a chosen value; a combobox lets the user type to filter or enter a value.
- Modal dialog vs side panel: a modal blocks everything until answered; a side panel keeps the main screen in view, which work screens usually need for record details. Names vary: Material calls it a side sheet, many libraries call it a sheet or drawer, and "drawer" also means the navigation drawer. Say which one you mean.
- Toast vs snackbar: in this skill, a toast has no action and disappears; a snackbar has one action (Undo, Retry). This is a working convention. Material calls both cases a snackbar, and many web libraries call both a toast, so when instructing another agent state the behavior ("auto-dismissing message with an Undo action") along with the name.
- Tooltip vs popover: a tooltip is a short hint with no interactive content; a popover can hold content and controls.
- Chip vs badge: a chip is a label or filter the user can act on; a badge is a count or status marker.
- Spinner vs skeleton vs progress bar: see the loading thresholds in `states.md`.
- Placeholder vs label: a placeholder disappears when typing and is not a label.
- Pagination vs infinite scroll vs "load more": work screens that need position, counts and return-to-place usually want pagination or virtualization, not infinite scroll.
