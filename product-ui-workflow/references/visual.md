# Visual standard (VIS-01 to VIS-10)

What a work screen has to look like so that it can be read fast, many times a day. The values a project uses live in `DESIGN.md`; this file says what those values have to satisfy and how to check the rendered result.

Contents: where the numbers come from · when each check is run · checking the rendered screen · checks VIS-01 to VIS-10

## Where the numbers come from

Three kinds of figures appear below, and each check says which it uses.

- **Standard**: a WCAG 2.2 success criterion. These are minimums and are not traded away.
- **Convention**: a value or range that established design systems (Material, Carbon, Atlassian, Ant Design) agree on. A convention is a safe starting point, and a project may choose differently with a reason in `docs/ux/decisions.md`.
- **Practice**: a technique designers use to check their own work, such as blurring a screenshot. It has no source beyond common use.

None of these figures is a research finding about user outcomes on work screens.

## When each check is run

Each check has a Build line and a Check line. In the Design stage, the Build line is the test: `DESIGN.md` and the screen specs contain what it asks for, and `scripts/contrast.py` passes. In the Build stage, the Check line is the test, on the rendered screen.

## Checking the rendered screen

Visual checks are made on screenshots, not on the code.

1. Take the target screen sizes from the screen spec. If the spec names none, use the smallest and the largest size the brief says the work happens on.
2. Load the maximum data set and the edge data set from `docs/ux/06-test-plan.md` (the longest text, missing values, very large numbers).
3. Render each screen in each designed state (loaded, empty, loading, error) and save screenshots under `docs/ux/reviews/shots/`. Use the browser automation available to you: the project's end-to-end test tool, a browser tool, or a headless browser. If you cannot render, ask the developer for screenshots; until then every check below is unverified.
4. Go through the checks on the screenshots. Read computed values (font size, color, spacing) from the browser where a check asks for a number.
5. Run the two scripts: `scripts/contrast.py --design DESIGN.md` and `scripts/raw_values.py <source dir> --design DESIGN.md`.

## Checks

### VIS-01 A small type scale
- Applies when: always.
- Build: define at most five text sizes and two weights in `DESIGN.md`, each with a role (page title, section title, body, table, caption). Use 13 or 14 px for body and table text on desktop and nothing below 12 px. Give figures tabular numerals. Set body line height at 1.4 or more; table rows take a fixed line height from the row height. Keep prose lines under about 80 characters. Use one casing rule for labels and headings.
- Check: on the rendered screen, the distinct font sizes and weights are those of the scale and no others; digits line up in number columns; no text is cut off without a way to see the whole value.
- Evidence: the list of computed sizes and weights per screen; a screenshot of a number column.
- Do not: add a size to solve one layout problem, or shrink text to fit more on the screen. Remove or move content instead.
- Basis: convention (Carbon, Atlassian and Ant Design set their default body size at 14 px, and Material offers 14 and 16); WCAG 1.4.8 for line length, a AAA criterion used here as guidance.

### VIS-02 Hierarchy that survives a blur
- Applies when: always.
- Build: decide for each screen what is seen first (the thing the user decides on), second (the primary action) and third (the exceptions). Give exactly one element per region the strongest emphasis. Express hierarchy through position, size and weight before color.
- Check: blur the screenshot, or view it at a quarter of its size. The page's subject, the primary action and the rows or values that need attention can still be located; no decorative element is among the first three things seen.
- Evidence: the blurred screenshot and the three things seen first.
- Do not: make everything bold, boxed or colored. Emphasis on everything is emphasis on nothing.
- Basis: practice. The grouping it relies on is COG-01, and the single strong signal for exceptions is COG-03.

### VIS-03 Color with roles, and enough contrast
- Applies when: always.
- Build: give every color a role in `DESIGN.md`. Neutrals carry structure and text. One accent marks the primary action, the selection and the focus ring. Status colors (success, warning, danger, info) mean status and nothing else, and always come with an icon or text. Chart series use a set that stays distinguishable without hue.
- Check: `scripts/contrast.py --design DESIGN.md` reports no failing pair. It requires 4.5:1 for the text and status colors on every surface, and 3:1 for `border-strong`, the token for the boundaries of controls. Check focus rings, icons and chart marks at 3:1 by naming their pairs, for example `primary:surface:3`. On the screenshot, no color appears that has no role, and no status color is used as decoration.
- Evidence: the script's output; the list of colors found on the screen with their roles.
- Do not: judge contrast by eye, or pick a category color per card or block. A color without a meaning takes the meaning away from the ones that have it.
- Basis: standard (WCAG 1.4.3, 1.4.11, 1.4.1).

### VIS-04 One spacing scale, and spacing that shows the groups
- Applies when: always.
- Build: define one spacing scale on a 4 px base in `DESIGN.md` and take every padding, gap and margin from it. Make the space inside a group clearly smaller than the space between groups: at least one step of the scale apart, and usually a ratio near one to two.
- Check: `scripts/raw_values.py <source dir> --design DESIGN.md` reports no spacing value outside the scale. On the screenshot, the groups can be told apart from spacing alone, without counting on borders.
- Evidence: the script's output; measured spacing inside and between two groups.
- Do not: space everything equally. Equal gaps hide what belongs together.
- Basis: convention (a 4 or 8 px base unit); grouping by proximity is COG-01.

### VIS-05 Few alignment lines
- Applies when: always.
- Build: align the left edges of labels, fields, columns and section titles to a small number of vertical lines. Left-align text and right-align numbers within a column. Keep each kind of control at one height.
- Check: within one region of the screenshot, count the distinct left edges; each one has a reason (a column, an indent level). Controls on one row share a baseline and a height.
- Evidence: the screenshot with the alignment lines marked, or their x positions.
- Do not: center text in table columns or in forms.
- Basis: practice.

### VIS-06 Density that matches the work
- Applies when: always.
- Build: take the density from the brief: how many items the user scans or compares, and on which screen. For tables that are scanned, use row heights of about 32 to 40 px; for lists that are read occasionally or touched with a finger, about 44 to 52 px. Write into the screen spec how many rows are visible at the target size. If both kinds of users exist, offer a density setting.
- Check: at the target screen size, the number of visible rows or items is the number in the spec, and the information needed for one decision is visible without scrolling.
- Evidence: the screenshot at the target size with the row count.
- Do not: go below the 24 px target size for anything clickable (WCAG 2.5.8), or leave a wide empty margin around a narrow centered column on a wide monitor.
- Basis: convention (design systems offer table rows between about 24 and 64 px); standard for the target size.

### VIS-07 One way of showing depth
- Applies when: always.
- Build: choose one strategy in `DESIGN.md`: borders, soft shadows, or steps of surface color. Use at most three levels: the base, raised things (menus, popovers), and overlays (dialogs). Use one radius scale, with a nested element's radius no larger than its container's.
- Check: on the screenshot, everything at the same level looks the same, and a border or shadow appears only where it separates two things.
- Evidence: the list of border, shadow and radius values found, per level.
- Do not: put a card around every block, or nest cards.
- Basis: practice; the effect of boxing everything is COG-01.

### VIS-08 Icons and images that carry meaning
- Applies when: the screen uses icons or images.
- Build: use one icon set at one size per context (commonly 16 px inside dense rows, 20 or 24 px in toolbars and navigation). Give every icon-only button an accessible name and a tooltip. Keep images that are data (a product photo, an avatar) at a fixed aspect ratio with a fallback.
- Check: every icon on the screenshot has a meaning a user could name, and the same meaning has the same icon on every screen. No emoji stands in for an icon, and no image is decoration.
- Evidence: the list of icons with their meanings.
- Do not: put an icon on every heading or menu item to fill space.
- Basis: convention for the sizes; WCAG 1.1.1 and 4.1.2 for names.

### VIS-09 Motion only where it explains a change
- Applies when: the screen animates anything.
- Build: use motion to show where something came from or went (a panel opening, a row being removed). Keep it between about 100 and 300 ms. Give actions done many times a day no animation at all. Honor the reduced-motion setting.
- Check: operate the frequent actions; none waits for an animation. With reduced motion set in the system, nothing moves except what the user moves.
- Evidence: the list of animated elements with durations; the reduced-motion run.
- Do not: animate entrances of sections or cards, or move content on hover.
- Basis: convention (the short and medium durations of Material, the fast and moderate ones of Carbon); WCAG 2.3.3 for reduced motion, a AAA criterion used here as guidance.

### VIS-10 Themes that share one set of names
- Applies when: the product has more than one theme (light and dark, or a high-contrast mode).
- Build: keep the token names and change only what they point to. Define every theme in `DESIGN.md`.
- Check: run VIS-03 for each theme. On screenshots of each theme, no element keeps a color from another theme (a white panel in dark mode, a dark logo on a dark surface).
- Evidence: the script's output per theme; the screenshots.
- Do not: build dark mode by inverting colors in CSS.
- Basis: practice; contrast as in VIS-03.
