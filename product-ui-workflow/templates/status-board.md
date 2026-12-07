<!-- Template for docs/ux/README.md. Write the content and headings in the user's language; keep IDs and file names in English. Remove these comments. -->

# UX status board: {product name}

Updated: {YYYY-MM-DD} by {agent or user}

## Product

- One-line description:
- Users:
- Stack: {detected or tentative, see D-…}
- Component library: {name, version}
- UI rules: `DESIGN.md` at the repository root
- Agent instruction files that point here: {AGENTS.md, CLAUDE.md, GEMINI.md, or none yet}

## Gate settings

- Pass: no integrity blocker, total ≥ 80, and every item ≥ half its points
- The thresholds are a tentative default; only the user changes them, with a `decisions.md` entry. The integrity blockers are not adjustable.
- Review status per stage: {self-review, pending independent review | independently reviewed by {agent or user}}
- Reporting: check every stage, report at the end; report events immediately

## Stages

- Plan: {not started | in progress | passed | failed} · score {nn}/100 · review {link}
- Design: …
- Build: …
- Verify: …

Current stage: {stage}

## Open findings

<!-- Copy open findings from reviews. Remove when resolved; the review files keep the history. -->
- F-YYYY-MM-DD-<agent>-NN · {severity} · {one line} · {link to review} · owner {agent or user}

## Decisions waiting for the user

- {question} · options: {A / B} · raised by {agent} on {date}

## Agents working on this

- {agent name}: {role, e.g. builds frontend, reviews}
