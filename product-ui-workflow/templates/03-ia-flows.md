<!-- Template for docs/ux/03-ia-flows.md (information architecture and user flows). Write in the user's language. Mermaid diagrams are welcome where the viewer renders them. Remove these comments. -->

# Information architecture and flows: {product name}

Version {n} · {YYYY-MM-DD} · {author}

## Menu structure

<!-- Indented tree. Each node: name · screen ID · roles that can see it. -->
- {Section} · SCR-001 · {roles}
  - {Subsection} · SCR-002

## Roles and access

- {role}: can see {sections}; can do {actions}; cannot {actions}

## Navigation rules

- Location indicator: {side nav highlight, breadcrumb, page title}
- What is kept in the URL: {filters, sort, tab, page, selected record}
- Back behavior: {returns to same scroll, filters, selection}

## User flows

### FLOW-01 {core task name}
- Trigger: {why the user starts}
- Frequency: {from brief}
- Steps:
  1. SCR-xxx: {action} → {system response}
  2. …
- Branches and failures: {at step n, if X → …}
- End state: {what is true when done}
- KLM estimate (frequent tasks): {operators and seconds}, compared with the current method

```mermaid
flowchart LR
  A[Start] --> B[Step]
```
