# AI default patterns on work screens

Patterns that generated interfaces fall into when nobody made a decision. This file backs check SUB-06.

Last revised: 2026-12. Replace this file when the patterns shift; they do. The 2024 look (purple-to-blue gradient on a dark hero) has already been followed by others, and banning one default tends to produce the next one.

Where this comes from: community observation, not research. Sources are practitioner write-ups, the anti-pattern lists of design skills ([Impeccable](https://github.com/pbakaus/impeccable) and lists derived from it, [pixelslop](https://github.com/gabelul/pixelslop), [ux-skill](https://github.com/Laith0003/ux-skill), [refero](https://github.com/referodesign/refero_skill)), and one scoring of Hacker News "Show HN" submissions (adriankrebs.ch, 2026). Pattern names are shared with those lists; the descriptions, functional reasons and fixes here are written for work screens. None of the sources links these patterns to user outcomes. Most of what they list concerns landing pages and is left out here.

## The test

The question is not "does this look AI-made?". On an internal tool nobody is building a brand, and a plain, conventional interface is often the right one. The question is: **does this element carry information or support the task, and did someone choose it?**

So there are two tiers:
- **Tier 1, deduct.** The pattern gets in the way of the work or misleads. Each has a functional reason.
- **Tier 2, confirm the choice.** The pattern is a matter of taste. It is fine if `DESIGN.md` or `decisions.md` records it as a choice with a reason. It is a finding only when it is there because it was the default.

Report only patterns actually present, with their location. Do not restyle a screen to remove patterns it does not have, and do not flag more than you can justify; over-flagging trains everyone to ignore the list.

## Tier 1: deduct

Data and numbers
- **Bare big-number tiles.** A large figure with a small label and no target, range, comparison or period. The user cannot tell whether it is good or bad (COG-07). Fix: add the reference the decision needs, or drop the tile.
- **Decorative sparklines and charts.** A small chart with no axis, scale or period, or a chart for a value that does not vary. It signals analysis without supporting any (COG-05). Fix: remove, or make it readable and tie it to a question.
- **A row of identical stat cards as the whole dashboard.** Every metric gets the same size and weight, so nothing says what matters. Fix: order and size by the decision the screen supports.
- **Invented sample content presented as real.** Stock names (John Doe, Jane Smith, Sarah Johnson), round numbers, fake company names and plausible metrics. In a shipped view this is integrity blocker IB-2; in development it must be labeled as sample and shaped like real data (long values, gaps, realistic scale).
- **Gradient or decorated text on figures.** Lowers legibility of the thing that must be read exactly.

Structure
- **Everything in a card.** When every block is boxed, boxes stop marking groups (COG-01). Fix: use spacing and headings; keep containers for things that are separate objects.
- **Cards inside cards.** Extra borders, padding and shadows that cost space and flatten the hierarchy.
- **Uniform spacing everywhere.** Equal gaps make it impossible to see what belongs together (COG-01).
- **All functions open at once.** The entry table, the edit panel and the export panel all visible side by side, because each was generated as its own block. Fix: decide the primary task of the screen and reveal the rest when needed.
- **The same list rendered in different layouts** within one screen or across screens.
- **Hero sections, marketing headlines or a welcome banner** above the working view.

Color and emphasis
- **A different color per block, category or card** with no meaning attached. Color then cannot be used for status or exceptions (COG-03).
- **Side accent stripe on cards.** A colored bar on one edge is read as status, priority or selection. Used as decoration it sends a false signal.
- **Gradients, glows or neon accents on working surfaces**: table headers, rows, buttons, panels. They compete with data and with status colors.
- **Glass or blur effects behind text or data.** Contrast drops and varies with what is behind.
- **Shadows on everything, or large blurred shadows with hairline borders.** No depth system means no way to tell what is raised.
- **Bold, semibold or centered text throughout tables and body copy.** Emphasis everywhere is emphasis nowhere; centered columns are hard to scan.
- **Emoji as icons** in navigation, buttons or status. They render differently per platform, have no consistent meaning and cannot be themed.

Behavior
- **Hover effects that move or resize content.** The target shifts under the pointer and rows lose alignment.
- **Entrance animation on every section or card, and hover transitions on every element.** On a screen used many times a day this is delay.
- **Modal dialogs for routine actions.** See feedback intensity in `work-screens-actions.md`.
- **Pill badges and labels that state nothing** ("New", "Beta", "AI-powered") inside working views.

## Tier 2: confirm the choice

These are not faults. Check that the project decided them.
- Typeface (Inter, Geist, system fonts are acceptable for tools; what matters is legibility at table sizes and tabular figures).
- Stock component-library styling (shadcn/ui, MUI defaults). Fine if `DESIGN.md` says the project adopts the library's defaults; a finding if tokens were never set and screens drift.
- Dark mode as the default theme. Decide from where and how long the tool is used, and check contrast in both themes.
- Accent hue (indigo and violet are the common untouched defaults). Fine as a chosen brand or neutral accent.
- Corner radius and overall "softness".
- Sidebar-plus-topbar shell. It is conventional for good reasons; confirm it fits the number of sections and the screen size.
- Icon set, and whether headings carry icons at all.

## Writing the finding

Write it in the findings format of the review template. For example:

- Where: SCR-004 ① KPI row
- Problem: bare big-number tiles. "Open tickets 128" has no target and no trend, so the operator cannot judge it (COG-07).
- Improvement: add the 7-day trend and the SLA threshold, or remove the tile.
