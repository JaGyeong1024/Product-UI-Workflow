---
# Template for DESIGN.md at the repository root: the UI rules every agent reads.
# Structure follows the Google Stitch DESIGN.md format (alpha; check the current spec): tokens here in YAML,
# then sections in the order Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Components,
# Do's and Don'ts. Work-screen sections follow after those. Keep keys and token names in English; write the
# prose in the user's language. Key names and value syntax (for example fontFeature) follow the spec as read in
# late 2026; verify against the current spec before running its linter. If the project already has a DESIGN.md or token file, extend it instead.
version: alpha
name: "{product name}"
description: "{one line: who uses it and for what}"
colors:
  primary: "#2F5BEA"
  on-primary: "#FFFFFF"
  background: "#FFFFFF"
  surface: "#F7F8FA"
  surface-raised: "#FFFFFF"
  border: "#E3E6EB"
  text-primary: "#111827"
  text-secondary: "#4B5563"
  text-tertiary: "#6B7280"
  success: "#127A43"
  warning: "#9A6200"
  danger: "#C62828"
  info: "#1D63C9"
typography:
  body:
    fontFamily: "{family}"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    fontFeature: "tnum"
  table:
    fontFamily: "{family}"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18px
    fontFeature: "tnum"
  section-title:
    fontFamily: "{family}"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  page-title:
    fontFamily: "{family}"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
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
  table-row:
    height: 36px
    padding: 0 12px
---

<!-- Example values above are placeholders; replace them with the project's decisions and check contrast. -->

## Overview

<!-- Who uses this product, for which work, and what the visual direction must serve (for example: dense, calm, data first). -->

## Colors

<!-- Roles and where each may be used. Accent appears only on primary actions and focus. Status colors only for status, always paired with an icon or text. Contrast pairs checked: {pair: ratio}. Dark mode: same token names, different values. -->

## Typography

<!-- Scale and use of each level. Numbers in tables use tabular figures. Prose line length about 80 characters. Line breaking rules for Korean or other languages. -->

## Layout

<!-- Spacing scale and how it is used (tight within groups, wider between). Grid, target screen sizes, side navigation width, panel widths, sticky regions. -->

## Elevation & Depth

<!-- One strategy: borders only, subtle shadows, or surface steps. Two or three levels at most: base, raised (menus, popovers), overlay (dialogs). -->

## Shapes

<!-- Radius per element size (containers, controls, tags) so hierarchy stays visible. -->

## Components

<!-- The component library in use and its version. Rules per component: buttons (one primary per area, destructive style), inputs, data tables, side panels, dialogs, toasts and snackbars. Every interactive component has its full state set. Do not hand-build look-alikes of library components. -->

## Do's and Don'ts

<!-- Project-specific. Include the Tier 1 patterns from ai-default-patterns.md that must not appear, record the Tier 2 choices (typeface, library defaults, theme, accent) with reasons, and the project's list of banned phrases and overused patterns in copy (add to it when one recurs). Respect reduced-motion. -->

## Density

<!-- Default density and the reason (from the brief). Row height, control height, panel padding. Whether users can switch density. -->

## Data formatting

<!-- Locale. Numbers (separators, decimals per unit, negatives), currency, dates and times (format, time zone shown, when relative time is used), units in headers. Formatting through the platform's locale APIs. Truncation rule and where the full value is shown. -->

## States

<!-- Visual treatment of loading (skeleton, spinner, progress), empty, error, disabled-with-reason, selected, and AI states (thinking, streaming, uncertain, needs approval). Messages live in docs/ux/05-states-messages.md. -->

## Keyboard

<!-- Global shortcuts, table navigation, Esc and Enter conventions, focus ring style. -->

## Voice and terms

<!-- Sentence style (in Korean, one ending style such as 해요체 or 합니다체). Tone by situation (no jokes in errors or data loss). Term list: one name per concept, e.g. "Order (주문) — not 'purchase' or 'transaction'". Button labels name the result. -->
