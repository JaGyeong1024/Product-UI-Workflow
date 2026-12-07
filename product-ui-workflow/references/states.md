# State design

Most complaints about work screens come from states that were never designed: what the screen shows before data exists, while it loads, when part of it fails, when the user is not allowed. Define these per screen in `05-states-messages.md` and reference them from each screen spec.

## The state set

For every screen, and for every component that loads or changes data on its own (a table, a chart, a panel), decide whether each state applies. If it applies, define what is shown, the message, the available actions, and how the user recovers.

- **Empty: first use**. Nothing has been created yet. Explain what will appear here and offer the first action.
- **Empty: no search results**. Show the query, suggest a different spelling or broader terms.
- **Empty: no filter results**. Say which filters exclude everything, and offer to clear them.
- **Empty: all done**. A queue or inbox the user has finished ("No pending approvals"). Say when new items arrive, if known.
- **Empty: just cleared**. The user deleted or archived everything; offer undo if possible.
- **Locked**. Content exists but this user's plan or role cannot see it; say how to get access.
- Never show "no data" while data is still loading; that misleads and erodes trust. Show the loading state until the request resolves.

Each empty state gets a title, one line of explanation, and at most one primary action. The situation names above are working labels for telling the cases apart, not a standard taxonomy.

- **Loading: initial**. Keep the layout frame; use skeletons shaped like the content.
- **Loading: refresh or background update**. Keep the old data visible and show a small indicator; do not blank the screen.
- **Loading: more** (pagination, infinite scroll). Show it where the new items will appear.
- **Partial**. Some parts loaded and some failed. Show what loaded and mark what failed, with retry for that part.
- **Success / completed**. Confirm the result in proportion to its importance, and show what changed.
- **Input in progress / unsaved changes**. Make unsaved status visible; warn before leaving.
- **Validation error**. Next to the field; explain how to fix it.
- **Error: network or server**. Say it is not the user's fault, keep their input, offer retry.
- **Error: not found**. The record was deleted or the link is wrong; offer a way back.
- **Error: conflict or stale data**. Someone else changed the record; show what changed and let the user choose.
- **Permission denied**. Say which permission is missing and how to get it.
- **Offline or degraded service**, when relevant.
- **Disabled**. Say why, and what would enable it.
- **Long-running**. Progress, cancel, notify on completion (see `work-screens-actions.md`).

## Choosing the loading indicator by wait time

Based on Nielsen's response-time limits (0.1 s feels instant, 1 s keeps the flow of thought, 10 s is the limit of attention) and NN/g guidance on skeleton screens:

- Under about 1 s: no indicator; a flash of a spinner or skeleton looks like flicker.
- About 1–10 s, whole page or view: skeleton shaped like the real content (a skeleton of only header and footer tells the user nothing).
- About 2–10 s, one module (a chart, a panel): spinner in that module.
- Over about 10 s, or uploads, exports and conversions: determinate progress with percentage or remaining time, plus cancel.
- Fast, low-risk actions (toggle, star, reorder): optimistic update with rollback and a message on failure.
- A loading state always ends in one of three outcomes: data, empty, or error. A spinner that never stops is a missing error state.

## Interactive element states

Every button and control defines: default, hover, focus (visible, keyboard), pressed, disabled (with the reason available), loading. Where relevant also: selected, success, error. Generated UIs often leave out focus, loading and error, which makes buttons feel unresponsive. Keep the element's width stable when its label changes with state.

## Success

Confirm in proportion to the size of the action: a routine save gets a quiet inline change or a short toast; a completed import or payment gets a result view with what happened and the next action. Say specifically what finished ("37 orders exported to CSV"), not just "Success".

## AI-specific states

When a screen shows AI output, also define (patterns in `agentic-interfaces.md`):

- **Generating**. Progress or streaming output; allow cancel if it takes more than a few seconds.
- **Low confidence or uncertain**. Show that the result is uncertain and what it is based on, instead of presenting it like a fact.
- **Failure or unavailable**. A fallback the user can continue with: a manual path, a cached result, or a clear message.
- **Correction**. The user can edit, reject or redo the result, and the correction is kept.
- **Provenance**. Where relevant, show which inputs or sources produced the result.
- **Undo**. Any action the AI takes on the user's data can be undone or reviewed before it is applied.

## Writing messages

Keep every message in the catalog in `05-states-messages.md` with an ID (`MSG-xxx`), so copy stays consistent and agents can reference it.

Before writing copy, fix the voice and the terms in `DESIGN.md` (Voice and terms):
- one sentence style throughout (in Korean, choose one ending style such as 해요체 or 합니다체 and do not mix them on a screen)
- a term list: one name per concept, used on every screen and in every message
- tone adjusted to the situation: no jokes in errors, failed payments or data loss

A good message:
- says what happened, in the user's terms rather than system terms
- says what to do next, or that nothing is needed
- does not blame the user
- keeps technical details (error codes, request IDs) available but secondary, so support can use them
- uses specific button labels ("Delete 3 records", not "OK")
- sits next to what it is about (the field, the row, the panel) and is not conveyed by color alone
- states the rule when that helps ("Use at least 8 characters" rather than "Password too short")

Example of a weak message: "An error occurred."
Example of a better one: "Could not save the report because the connection was lost. Your changes are kept on this page. Try again when you're back online."
