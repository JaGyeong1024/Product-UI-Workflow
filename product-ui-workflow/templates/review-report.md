<!-- Template for docs/ux/reviews/YYYY-MM-DD-<stage>-<agent>.md. Write in the user's language; keep IDs in English. Remove these comments. -->

# Review: {stage} · {agent} · {YYYY-MM-DD}

- Mode: {workflow | checkpoint}
- Reviewed: {artifacts and versions, screens, commit or branch}
- How: {read docs | ran the app at URL | screenshots at paths | data set DS-0x}
- Author of the reviewed work: {agent or user}
- Reviewer relation: {self-review | independent}. If self-review and the gate passes, record "pending independent review" on the status board.
- Could render or run the product: {yes, how | no, why}

## Integrity blockers

<!-- Integrity blockers are defined in SKILL.md. Check before scoring. Any "found" fails the gate. -->
- IB-1 Unperformed verification: {none found | found: where}
- IB-2 Fabricated content presented as real: …
- IB-3 Claimed but not working: …
- IB-4 Estimate reported as measurement: …
- IB-5 Tampering with the check: …

## Scores

<!-- One entry per rubric item. Write the strongest criticism first, then go check by check, then the score. -->

### {item name} · {score}/{points}
- Criticism:
- Checks: {check → pass | fail | not applicable (which condition is false) | unverified}
- Evidence: {file and section, screen ID, observation, command or URL, screenshot path}
- Deductions applied:

Total: {nn}/100 · Gate: {pass | fail} (rule: no blocker, total ≥ 80, each item ≥ half)

## Cognitive checks

<!-- references/cog-*.md. One line per check whose "Applies when" condition is true, with result and evidence. Then one line listing the checks that do not apply, each with the condition that is false, so none is skipped silently. -->
- COG-nn: {pass | fail | unverified} · {evidence or finding ID}
- Not applicable: COG-nn ({condition that is false}), …

## Claim fidelity

- Claims made: {n} · verified: {n} · ratio: {0.00}
- Unverified or false claims: {claim → finding ID}
Fix rounds so far: {0–2}

## Unverified

- {item}: {why it could not be checked; what would be needed}

## Findings

### F-{YYYY-MM-DD}-{agent}-{NN} · {blocker | major | minor} · {open}
- Where: {SCR-xxx ②, file:line, REQ-xxx}
- Problem: {name the element by its standard component name}
- Evidence: {for visual issues: design value ↔ actual value with numbers, plus screenshot paths}
- Improvement: {what to change, where}
- Expected effect:
- Raises rubric item: {item}

## Changes from the previous stage

- {what changed} · reason · D-…

## Decisions needed from the user

- {question} · options {A: … / B: …} · trade-off
