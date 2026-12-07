# Design system: tokens, rules file, components, design QA

How to keep UI consistent when several people and agents build it, and how to check the result against the design with numbers instead of impressions.

Contents: tokens · DESIGN.md as the shared rules file · components: use real ones · design QA checklist · reporting UI issues

## Tokens

- Store design decisions (color, type, spacing, radius, elevation, motion) as named tokens shared by design and code.
- Use three layers:
  - primitive tokens hold raw values (`blue-500`, `space-4`)
  - semantic tokens hold roles and point to primitives (`color.text.primary`, `color.action.primary`, `color.status.danger`)
  - component tokens only when a component needs its own value
- Components use semantic tokens, never raw values. Dark mode and themes change what semantic tokens point to; the names stay the same.
- Name tokens by role, not by value: `color.action.primary`, not `color.blue`.
- Group spacing, radius, type size and duration into scales (for example spacing 4, 8, 12, 16, 24, 32).
- Keep one source of truth. If the project keeps tokens in a file (for example the Design Tokens Community Group JSON format, a W3C community group report and not a W3C standard), generate CSS variables or theme objects from it instead of editing values in several places.

## DESIGN.md as the shared rules file

Agents from different vendors can all read plain files in the repository, but none of them reads `DESIGN.md` unprompted. A single `DESIGN.md` at the repository root gives them the same visual rules once their instruction files point to it.

- Google Stitch introduced a `DESIGN.md` format: machine-readable tokens in YAML front matter, followed by human-readable sections in this order: Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Components, Do's and Don'ts. The format is labeled alpha; check the current specification before relying on details.
- This skill uses that structure and adds work-screen sections (Density, Data formatting, States, Keyboard, Voice and terms). Unknown sections are kept by tools that read the format. Template: `templates/DESIGN.md`.
- If the project already has a `DESIGN.md`, a token file or a design system, extend it rather than creating a parallel one, and record the decision in `decisions.md`.
- Point to it from the agent instruction files the project uses (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`). Propose that addition to the user first, since those files steer every agent in the repository.
- When building, use only values that exist in `DESIGN.md`. If a needed value is missing, report it as a finding instead of inventing one.

## Components: use real ones

- Use the project's component library. Do not hand-build look-alikes of components the library already has; a look-alike misses states, keyboard behavior and accessibility that the real one provides.
- For complex controls (dialog, menu, combobox, date picker, tabs, data grid), use an accessible primitive (for example Radix, React Aria, or the platform's native control) and style it with tokens. Never replace a button or dialog with a clickable `div`.
- Do not mix component libraries on one screen; focus rings, radii and spacing drift apart.
- When copying component source into the project (shadcn/ui style), record where it came from and what was changed, because updates no longer arrive automatically.
- Every interactive component defines its states: default, hover, focus, pressed, disabled, loading, and where relevant selected, success and error. Labels that change with state ("Save" → "Saving…" → "Saved") must not change the component's width.

## Design QA checklist

Run after implementation, against the design (screen spec, `DESIGN.md`, or design file). Compare values, not impressions.

1. Overlay: screenshot at the same resolution as the design and compare positions.
2. Typography: the intended font actually loads (not a silent fallback); sizes and weights match the scale.
3. Color: compare color codes, not appearance (two colors that look the same can differ).
4. Spacing and alignment: padding, gaps and alignment match the spacing scale.
5. States: default, pressed, disabled, error, loading, empty, all present.
6. Long content: long names, large numbers and empty lists truncate or wrap without pushing the layout.
7. Screen sizes: the smallest and largest target widths, plus any tablet or narrow layout.
8. System settings: dark mode and enlarged text (200%).
9. Images and icons: correct aspect ratio, a fallback when loading fails.

Automated accessibility checkers find only part of the problems (Deque describes axe-core as finding roughly half of WCAG issues automatically). After the automated check, do one keyboard-only pass through the core flow and one screen-reader pass.

## Reporting UI issues

Write each visual issue with numbers so another agent can fix it without guessing:

`[SCR-012 ③ table header] design: 14px / #1F2937 / padding 12px ↔ actual: 16px / #374151 / padding 8px` plus paired screenshots (design and actual) when available.

Name elements by their standard component names (see the component pairs in `work-screens-actions.md`).
