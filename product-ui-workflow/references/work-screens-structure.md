# Work-screen patterns: structure

Layout, navigation and permissions. Use in the Design stage (flows, information structure) and when checking a build. Each section says what to decide and what usually goes wrong. Generated-UI defaults to avoid are in `ai-default-patterns.md`.

## Density and layout

- Choose density from the task, not from taste. Scanning and comparing many records calls for compact rows; occasional data entry by new users can be more spacious. If both kinds of users exist, offer a density setting.
- Use one spacing scale (multiples of 4 or 8 px) and keep spacing tight inside a group and wider between groups, so grouping is visible without borders everywhere.
- Design for the screen the work happens on. Internal tools are often used on wide desktop monitors; use the width for columns and side panels instead of a narrow centered column. Still define what happens on smaller screens.
- Keep the information needed for the current decision above the fold. Keep headers and key columns sticky on long pages.
- No hero sections, oversized cards or decorative imagery on work screens. They push work content below the fold.

## Navigation

- Many sections: persistent side navigation. Few sections: top tabs. The current location is always highlighted.
- Every meaningful view (a record, a filtered list, a tab) has its own URL or deep link, so it can be shared, bookmarked and restored after refresh.
- Keep filters, sorting, tabs and pagination in the URL query.
- Breadcrumbs for hierarchies deeper than two levels.
- Going back returns the user to the same scroll position, filters and selection.

## Roles and permissions

- Decide per feature whether an unavailable action is hidden or shown disabled with a reason. Hide what a role never needs; disable with a reason when the user might reasonably expect it.
- Define a permission-denied state, including how to request access.
- For actions that change shared data, record who did what and when, and show it where it helps.
