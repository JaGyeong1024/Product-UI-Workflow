<!-- Template for docs/ux/05-states-messages.md (state definitions and message catalog). Write in the user's language. See references/states.md for the full state set and message rules. Remove these comments. -->

# States and messages: {product name}

Version {n} · {YYYY-MM-DD} · {author}

## States

### ST-001 {state name, e.g. Orders table: no results}
- Applies to: SCR-xxx ③
- Trigger: {condition}
- Shown: {what the user sees; layout is kept or replaced}
- Message: MSG-xxx
- Actions: {buttons or links available}
- Recovery: {how the user gets back to normal}

## Messages

### MSG-001
- Used in: ST-xxx, SCR-xxx
- Type: {inline error | toast | banner | dialog | empty-state text}
- Text: "{exact text}"
- Button labels: "{label}"
- Technical detail shown: {error code, request ID, or none}
