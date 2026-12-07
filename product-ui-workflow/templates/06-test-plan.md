<!-- Template for docs/ux/06-test-plan.md (test scenarios, usability and accessibility checks, results). Write in the user's language. Label every result as "measured with users", "measured in app" or "expert estimate". Remove these comments. -->

# Test plan and results: {product name}

Version {n} · {YYYY-MM-DD} · {author}

## Data sets

- DS-01 typical: {description, item count}
- DS-02 maximum: {realistic maximum count, longest text}
- DS-03 edge: {0 items, 1 item, missing values, negative and very large numbers, time-zone boundaries}
- DS-04 failure: {slow network, offline, API failure, server error, permission denied}

## Off-path checks

<!-- Run as a QA lead who can block the release. Record evidence for each. -->
- Refresh, back navigation, returning to the page: state and input kept where expected
- Double-click on submit and payment: one request only
- Invalid URL and deleted record: useful not-found screen
- Missing, duplicate and badly formatted input
- Long text, long names, missing images, no data
- Browser console: no errors; no secrets or personal data exposed in the client

## Design QA

<!-- The nine checks in references/design-system.md. Report differences as "design value ↔ actual value" with numbers. -->
- {check}: {pass | differences} · evidence

## Scenarios

### TS-001 {name}
- Covers: REQ-xxx, SCR-xxx, FLOW-xx
- Data: DS-0x
- Steps:
  1. …
- Expected: {observable result}
- Result: {pass | fail | not run} · evidence: {screenshot or recording path} · {YYYY-MM-DD} · {agent or user}

## Success metrics (from 01-brief)

- {metric}: baseline {value} · result {value} · target {value} · {met | not met} · kind {measured with users | measured in app | expert estimate}
  - If not met, why:

## Usability check

- Method: {user test with n participants | heuristic evaluation | cognitive walkthrough}
- Tasks: {list}
- First-time use findings:
- Repeated use: task time and steps for frequent tasks (measured or KLM estimate), compared with the current method
- Problems:
  - {problem} · heuristic {n} · severity {0–4} · location SCR-xxx ① · finding F-…

## Accessibility check

<!-- Items from references/accessibility.md. -->
- {criterion}: {pass | fail | not checked} · evidence

## Remaining issues

- Fixed: {finding ID} · how · rechecked on {date} with evidence
- Left open: {finding ID} · reason
