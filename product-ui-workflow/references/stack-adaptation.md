# Stack adaptation

The rubrics, checks and state rules are stack-independent. This file explains how to apply them in whatever stack the project uses, and how to choose one when there is none.

## Detect the stack

Look at the repository before deciding anything:
- `package.json`: React, Next.js, Vue, Nuxt, Svelte, Angular; also look for a component library (MUI, Ant Design, Chakra, shadcn/ui, Radix, React Aria, Carbon) and data libraries (TanStack Query, SWR, TanStack Table, AG Grid).
- `pubspec.yaml`: Flutter.
- `Package.swift`, `*.xcodeproj`: SwiftUI or UIKit.
- `build.gradle(.kts)` with Compose dependencies: Jetpack Compose.
- Electron or Tauri configuration: desktop web stack.
- Python with Streamlit, Dash, Gradio, or Qt: Python UI.

Record the detected stack on the status board (`docs/ux/README.md`). Use what the project already has, and build with its real components rather than hand-made look-alikes (see `design-system.md`). Adding a second component library or a parallel token system is a design decision that needs a reason in `decisions.md`.

## Translate each check to the platform

| Check | Web (React, Vue, Svelte, Angular) | Flutter | SwiftUI | Jetpack Compose |
|---|---|---|---|---|
| Design tokens | CSS variables or theme object of the component library | `ThemeData`, `ThemeExtension` | Asset colors, custom environment values | `MaterialTheme`, custom `CompositionLocal` |
| Large lists and tables | TanStack Table, AG Grid, list virtualization | `ListView.builder`, `PaginatedDataTable` | `List`, `Table` (iPad, Mac), lazy stacks | `LazyColumn`, paging library |
| Loading and error states | data-fetching library status (TanStack Query, SWR), suspense and error boundaries | `FutureBuilder`, `StreamBuilder`, state-management async states | `.task`, async state in view models | `LaunchedEffect`, UI state classes |
| Accessibility semantics | semantic HTML first, then ARIA; accessible primitives (Radix, React Aria) | `Semantics` widget | `.accessibilityLabel`, `.accessibilityValue` | `Modifier.semantics`, `contentDescription` |
| State in the URL or deep link | router query parameters | `go_router` paths and parameters | URL handling, `NavigationStack` paths | Navigation deep links |
| Keyboard | shortcuts, focus management, roving tabindex in grids | `Shortcuts`, `Actions`, `FocusNode` | `.keyboardShortcut`, focus state | key event handling, focus requesters |
| Project checks (IMP-01) | the type checker, the linter, the test runner, the production build | `flutter analyze`, `flutter test`, a release build | the Xcode build, XCTest | Gradle `lint`, `test`, a release build |
| Tests that act like a user (IMP-09) | queries by role and accessible name (Testing Library); an end-to-end tool (Playwright, Cypress) | finders by semantics label; `integration_test` | XCUITest with accessibility labels | Compose UI tests with semantics matchers |

Python dashboard frameworks (Streamlit, Dash, Gradio) give fast results but limited control over loading states, keyboard behavior and URL state. If the project uses one, note in the review which checks cannot be fully satisfied in that framework instead of scoring them as failures of the build.

`visual.md` and `implementation.md` are written for a web stack. On other platforms, read the computed values from the platform's inspector, and run `scripts/raw_values.py` only on web source; for the rest, compare the values in the code with the tokens by search.

## Choosing a stack when there is none

Decide in the Plan stage, record it as tentative in `decisions.md`, and list the reasons. Questions that decide it:
- Where is the work done? Desktop browser, mobile in the field, tablet, desktop app.
- Who maintains it, and which languages do they know?
- What does it connect to? Existing backend, database, authentication, internal systems.
- How much data does one screen handle, and does it need offline use?

Tentative default for an internal web tool used on desktop: TypeScript with React, an established component library that includes accessible primitives and a data table (or a dedicated table library), and a data-fetching library that exposes loading and error states. Present it with the alternatives that fit the answers above, and let the developer confirm.
