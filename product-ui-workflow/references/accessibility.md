# Accessibility checks (WCAG 2.2 AA, work-screen focus)

These are the checks that most often fail on dashboards and internal tools. Success criterion numbers refer to WCAG 2.2. Record results in `docs/ux/06-test-plan.md`.

Procedure: run an automated checker (for example axe-core or Lighthouse) first, then go through the core flow with the keyboard only, then once with a screen reader (VoiceOver, NVDA, TalkBack). Automated checkers catch only part of the problems; focus order, meaningful names and reading order need the manual passes.

## Perceivable

- Text contrast at least 4.5:1; large text (about 24 px regular or 18.66 px bold) at least 3:1 (1.4.3).
- Contrast of UI components and meaningful graphics (input borders, focus rings, chart lines, status icons) at least 3:1 against adjacent colors (1.4.11).
- Color is never the only way to convey meaning: status uses an icon or text as well as color; chart series are distinguishable without color (1.4.1).
- Text can be resized to 200% without loss of content or function (1.4.4).
- Content reflows at 320 CSS px width without two-dimensional scrolling, except for content that needs two dimensions, such as data tables and charts (1.4.10).
- Charts have a text alternative or an accessible data table (1.1.1).

## Operable

- Every function works with the keyboard alone, with no keyboard traps (2.1.1, 2.1.2).
- Focus order follows the visual and logical order (2.4.3).
- Focus is always visible (2.4.7) and is not hidden behind sticky headers, footers or overlays (2.4.11).
- Target size at least 24×24 CSS px, or enough spacing around smaller targets (2.5.8).
- Anything done by dragging (reordering rows, resizing columns) also has a single-pointer alternative (2.5.7).
- Single-key shortcuts can be turned off or remapped, or work only when the relevant component has focus (2.1.4).
- Time limits (session timeouts) warn the user and let them extend (2.2.1).

## Understandable

- Inputs have visible labels or instructions (3.3.2).
- Errors are identified in text and described (3.3.1), with suggestions for fixing them when known (3.3.3).
- Actions with legal, financial or data-deleting consequences can be reversed, checked or confirmed (3.3.4).
- Information the user already entered in the same process is not requested again (3.3.7).
- Help mechanisms appear in the same place across pages (3.2.6).
- Login does not rely on a cognitive test such as remembering or transcribing, unless an alternative is offered (3.3.8).

## Robust

- Custom controls expose name, role and value to assistive technology (4.1.2). Prefer native elements; use well-tested accessible primitives for complex widgets.
- Status messages (saved, 37 results, upload complete) are announced without moving focus (4.1.3).

## Data tables specifically

- Use real table semantics with header cells; mark row headers when the first column identifies the row.
- Sort state is exposed to assistive technology, not only shown with an arrow.
- Selection checkboxes have labels that name the row.

## Motion

- Respect the user's reduced-motion setting.
- No flashing more than three times per second (2.3.1).
