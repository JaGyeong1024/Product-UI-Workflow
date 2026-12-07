# Agentic interfaces

Patterns for screens where AI does work inside the product: chat assistants, agents that run multi-step tasks, AI features embedded in a work screen, and generated UI. Read this in the Plan stage (to define the AI role) and in the Design and Build stages whenever the product shows AI output or lets an agent act.

The guiding idea: the user stays in control and can always see what the AI is doing, what it is based on, what it costs, and how to stop, correct or undo it.

Contents: the building blocks · progress and activity · approval and control · trust and provenance · limits and cost · several agents · generated UI · common mistakes · a checklist for every AI function · implementation options

## The building blocks

Name these by their standard names in specs and findings, so every agent and person means the same thing.

- **Composer**: the input area. Includes attachments (show each file as it uploads, with progress, supported formats and size limits stated up front), and a busy state while the agent works.
- **Thinking indicator**: shows the agent is working before any output appears. Say what it is doing ("Summarizing 12 support tickets") rather than a generic "Processing…".
- **Streaming response**: output appears as it is generated. Keep the layout stable while text streams in, and let the user stop generation.
- **Suggested prompts**: a few curated next actions or questions as chips, to lower the cost of starting or continuing.
- **Regenerate and versions**: produce another answer without losing the previous one; show "1/2" and let the user switch.
- **Edit and resend**: let the user fix the request instead of starting over.
- **Feedback controls**: quick thumbs up or down, optional detailed feedback; never blocking.
- **Structured question (questionnaire)**: when the agent needs input, ask with clear options instead of free text where possible, and say why it is asking.

## Progress and activity

- **Step progress**: for multi-step tasks, show the plan as a list of steps with states (waiting, running, done, failed, skipped). Mark the current step. Show completion clearly.
- **Activity log**: a streaming, expandable record of what the agent did: searches it ran, pages or files it opened, tools it called with their inputs and results. Collapsed by default on busy screens, available on demand. This is what lets a user (or another agent) audit the work.
- **Tool calls**: show the tool name, a readable summary of the input, and the outcome. Long raw payloads go behind "show details".
- **Background tasks**: the user can leave and come back; the task keeps its state, and completion or failure produces a notification and a place to review the result.
- Waiting times follow the loading thresholds in `states.md`.

## Approval and control

- **Approval gates (interrupt and resume)**: before an action that changes data, spends money, sends messages to other people, or cannot be undone, the agent pauses and shows exactly what it will do, with approve, edit and reject options. After a decision the task resumes from where it paused.
- **Scope of autonomy**: make it visible what the agent may do without asking, and let the user change that setting.
- **Stop and cancel**: always available while the agent works. Say what was already done when stopped.
- **Undo and review**: changes the agent made can be reviewed (diff, before/after) and undone individually.
- **Correction**: edits to AI output are kept and, where the product learns, used carefully; tell the user what will be remembered.

## Trust and provenance

- Mark AI-generated content and say that it can be wrong.
- Show sources and citations next to the claims they support, and let the user open them.
- Show uncertainty honestly; do not present a guess with the same visual weight as a verified value.
- On work screens, distinguish AI suggestions from data of record (for example a different style for suggested values until accepted).

## Limits and cost

- When usage is limited, show it before the user hits the wall: context or quota used, what consumes it, and what happens at the limit.
- For long or expensive runs, show an estimate before starting and the actual usage after.
- When a limit stops the task, keep the partial result and say how to continue.

## Several agents

- Attribute every message, action and change to the agent (or person) that made it, with a name and visual identity that stays consistent.
- When agents hand work to each other, show the handoff and the state passed along.
- When agents disagree, show both positions and the evidence and let the user decide; do not silently pick one.

## Generated UI

When the product itself generates interface on the fly (cards, forms or whole views produced by a model):
- Keep a fixed frame (navigation, primary action positions) and generate only inside it, so users can still find things where they expect them.
- Generate only from the design system's components and tokens, so accessibility and visual consistency hold.
- Keep confirmation steps for consequential actions even inside generated views.
- When a view is regenerated, show what changed.
- Do not generate screens that must stay predictable: payment, settings, legal notices.

## Common mistakes

- No sign of activity while the agent works, or a spinner that keeps turning after a failure.
- Regenerating discards the previous answer.
- The agent acts on data with no approval step and no undo.
- Tool activity is hidden entirely, so nobody can check what was done.
- AI output styled exactly like verified data.
- Feedback prompts that interrupt the task.

## A checklist for every AI function

Go through these eighteen guidelines (Amershi et al., "Guidelines for Human-AI Interaction", CHI 2019) for each AI function, in the Plan and Design stages, and record the ones the design does not meet as findings.

- At the start: G1 make clear what the system can do; G2 make clear how well it can do it.
- During use: G3 time services based on context; G4 show contextually relevant information; G5 match relevant social norms; G6 mitigate social biases.
- When wrong: G7 support efficient invocation; G8 support efficient dismissal; G9 support efficient correction; G10 scope services when in doubt; G11 make clear why the system did what it did.
- Over time: G12 remember recent interactions; G13 learn from user behavior; G14 update and adapt cautiously; G15 encourage granular feedback; G16 convey the consequences of user actions; G17 provide global controls; G18 notify users about changes.

## Implementation options (examples, not requirements)

- An event protocol between agent backends and the UI (AG-UI defines events for streaming text, tool calls, state sync and human approval with interrupt and resume).
- Framework support for rendering tool results as components (for example the Vercel AI SDK's generative UI approach).

Whatever is used, these patterns are about behavior and can be built with any component library.
