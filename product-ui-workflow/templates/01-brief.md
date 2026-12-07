<!-- Template for docs/ux/01-brief.md (planning brief). Write in the user's language. Every claim about the problem needs a source. Remove these comments. -->

# Planning brief: {product name}

Version {n} · {YYYY-MM-DD} · {author}

## Problem

### Target users
<!-- Role, context, experience level. Not "everyone". -->

### When the problem occurs
<!-- Situation, frequency, conditions. -->

### Current method and its limits
<!-- How it is done today, step by step, and where it fails. This is the baseline for success metrics. -->

### Evidence
<!-- Observation, interview, data, logs, comparison with existing tools. Name each source. -->

## Usage context

- Frequency: {times per day or week, per user}
- Device and screen: {desktop monitor, laptop, tablet, phone}
- Tools used alongside: {spreadsheet, messenger, ERP, …}
- Data per screen: {typical and maximum item count, longest text, how often values are missing}
- Roles: {role → what it can do}
- Interruptions: {how often the user is pulled away mid-task, and by what}
- Data that changes on its own: {live values, other users' edits, background jobs}
- Monitoring goals, if the product watches a changing system: {what the operator must notice, understand and anticipate}
- Errors that matter: {error → what it costs}

<!-- Label every fact as real (with source), sample, or assumption (with how it will be checked). -->

## Solution

### Core features
<!-- Each feature with the requirement ID and the part of the problem it addresses. -->
- {feature} → addresses {problem part} · REQ-xxx

### AI role
<!-- For each AI function. If there is no AI, say so. -->
- Task:
- Input:
- Output:
- Where a person checks or corrects it:
- Why AI (and not rules or ordinary features):
- When it is wrong or unavailable:
- What a wrong result costs the user, and how they would notice:
- What the product tells the user about its capability and limits:
- If an agent acts for the user: what it may do without asking, what needs approval, how the user takes over:

## Experience draft

### Core flow
1. …

### Main screens
- {screen}: {information it shows}

## Scope and plan

- In scope:
- Out of scope:
- Stack: {existing, or tentative choice with reasons → D-…}
- Data sources and how they are obtained:
- Schedule:
- Risks and responses:

## Success metrics

<!-- At least one metric the team can measure. Mark which ones need real users. -->
- {metric}: baseline {value or how it will be measured} → target {value} · method {how} · needs real users {yes/no}
