<!-- Template for docs/ux/04-screens/SCR-xxx.md (screen specification / 화면설계서). One file per screen. Write in the user's language. The numbered markers in the layout map to the element descriptions below, as in industry screen specs. Remove these comments. -->

# SCR-{xxx} {screen name}

Version {n} · {YYYY-MM-DD} · {author} · Status: {designed | building | built | changed (D-…)}

## Overview

- Purpose: {what the user accomplishes here}
- Route or deep link: {/orders?status=…}
- Entry points: {from SCR-xxx via …}
- Roles: {who can see it; what differs by role}
- Requirements: REQ-xxx, REQ-yyy
- Flows: FLOW-xx step n

## Layout

<!-- A wireframe as an image link, a Mermaid or ASCII sketch, or a precise description. Mark elements with numbers ①②③… and describe each below. Show density: how many rows or items are visible at the target screen size. -->

```
+--------------------------------------------------------------+
| ① Page header: title, primary action                         |
+-----------+--------------------------------------------------+
| ② Filters | ③ Table                                          |
|           |                                                  |
+-----------+--------------------------------------------------+
```

Target screen: {e.g. 1920×1080 desktop}; visible rows at that size: {n}

## Elements

### ① {element name}
- Component: {standard name, e.g. data table, side panel, snackbar, segmented control; library component if known}
- Content or data: {field, source, format, unit}
- Behavior: {on click, on change, on keyboard shortcut} → {result, next screen or state}
- Default and validation: {default value, rules}
- Permission: {roles}
- States: ST-xxx
- Messages: MSG-xxx

### ② …

## Data

<!-- For tables and lists. -->
- {column or field}: type {text | number | date | status}, format {e.g. 1,234.5 KRW, YYYY-MM-DD HH:mm KST}, alignment, sortable {yes/no}, filterable {yes/no}, source {API field}
- Default sort:
- Paging: {pagination n per page | virtualized}
- Scale assumptions: {typical / maximum items, longest text}

## Events

- {event}: {trigger} → {system response} → {next screen or state}

## States

<!-- Reference IDs from 05-states-messages.md; describe anything specific to this screen. -->
- Empty (first use): ST-xxx
- Empty (no results): ST-xxx
- Loading: ST-xxx
- Error: ST-xxx
- Permission denied: ST-xxx
- AI states, if any: ST-xxx

## Keyboard

- {shortcut}: {action}

## Design claims

<!-- What this design is supposed to achieve, written so that each can be checked by operating the built screen. These are verified in the Build review (claim fidelity). Cite a principle or COG check only with what is different on the screen because of it. -->
- DC-1: {e.g. "A reviewer can approve or reject from the list without opening the record."} · basis: {REQ-xxx, COG-xx} · verified in build: {yes | no | pending}

## Errors and defenses

<!-- COG-10. Only errors that have a cost. -->
- {error} · type {slip | lapse | mistake} · defense {constraint, preview, undo, visible state, better information}

## Exceptions and open questions

- {question} · raised by {agent or user} · {date}

## Change history

- v{n} {YYYY-MM-DD} {author}: {what changed and why, D-…}
