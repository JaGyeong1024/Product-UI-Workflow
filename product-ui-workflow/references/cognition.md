# Cognitive checks (COG-01 to COG-17)

Findings from cognitive science and human factors, turned into statements that can be inspected on a screen.

Each check gives the finding it rests on (Basis), when it applies, what must be true of the screen (Check), what to record (Evidence) and the usual misuse (Do not). The Check line is this skill's translation of the finding; the finding itself is the cited source. The findings come mostly from laboratory tasks and from aviation, process control and clinical settings. On a work screen they are well-founded expectations, and the Verify stage is where they are confirmed or not, with the measures in `evaluation.md`.

Cite a check as the reason for a design choice only when you can name what on the screen is different because of it (SUB-09).

Contents: perception and attention (COG-01 to COG-05) · memory and task flow (COG-06 to COG-09) · errors and alerts (COG-10 to COG-12) · working with automation and AI (COG-13 to COG-17)

## Perception and attention (COG-01 to COG-05)

### COG-01 Grouping: proximity, similarity, common region
- Basis: Gestalt grouping principles (Wertheimer); common region, elements inside the same bounded area are seen as a group (Palmer, 1992).
- Applies when: always.
- Check: things used together are closer to each other than to unrelated things; things that look alike behave alike; a border or background is used where spacing alone does not make the group clear.
- Evidence: screenshot or spec region showing the groups; spacing values inside and between groups.
- Do not: put a border or card around everything. When every element is boxed, the boxes stop carrying information.

### COG-02 Proximity compatibility
- Basis: displays relevant to a common task or mental operation should be close together in perceptual space (Wickens & Carswell, 1995).
- Applies when: the user compares, combines or calculates across values.
- Check: values that are compared or combined are in the same view, aligned on the same scale or in adjacent columns; the user does not switch tabs, scroll or open a dialog to see the other half of a comparison.
- Evidence: the list of comparisons the core task needs, and where each pair sits.
- Do not: merge unrelated information into one dense block; values processed independently are better kept visually separate.

### COG-03 Pop-out and visual search
- Basis: some single visual features (hue, orientation, size, motion) are detected rapidly; a target defined only by a combination of features generally needs slower, attentive search (Treisman; reviewed in Healey & Enns, 2012).
- Applies when: the user must spot exceptions among many items (status in a table, alarms on a dashboard).
- Check: what needs attention differs from everything else by one strong feature, and that feature is not used for anything else on the screen; few things are emphasized at the same time.
- Evidence: count of distinct emphasis signals visible at once; what each means.
- Do not: rely on color alone (accessibility), or encode several meanings with combinations of color and shape and expect them to be spotted at a glance.

### COG-04 Change blindness
- Basis: people often miss changes that happen during a visual interruption or outside the focus of attention (Simons & Levin, 1997; Rensink, O'Regan & Clark, 1997); in complex monitoring displays, missed changes follow from where attention was allocated (Durlach, 2004).
- Applies when: content updates without a user action (live data, collaborative edits, background jobs, streaming AI output, error messages appearing after submit).
- Check: an update leaves a persistent trace (highlight that fades slowly, "updated" marker, changed-since-last-visit indicator, change history); a new error or status appears next to the element the user is looking at or acting on, not only in a corner; layout does not shift under the pointer.
- Evidence: what the user sees after an update they did not trigger; where post-submit errors appear.
- Do not: solve this with motion everywhere. Constant animation becomes background and distracts from the task.

### COG-05 Graphical perception
- Basis: judgments of position along a common scale are the most accurate, then length, then angle and slope, then area, with volume and shading least accurate (Cleveland & McGill, 1984, 1987).
- Applies when: the screen has charts or visual encodings of quantity.
- Check: quantities the user must compare precisely are encoded by position or length on a common axis (bar, dot, line), not by angle, area or color intensity; axes start and scale honestly; exact values are available.
- Evidence: each chart, the comparison it supports, the encoding used.
- Do not: ban pies, bubbles or heatmaps outright. They are acceptable for a rough impression or a few parts of a whole; the check is about comparisons that need accuracy.

## Memory and task flow (COG-06 to COG-09)

### COG-06 Working memory
- Basis: the capacity of the focus of attention is about four chunks (three to five) in young adults when rehearsal and grouping are prevented (Cowan, 2001). Miller's "seven, plus or minus two" was a rough estimate, not a capacity limit.
- Applies when: always.
- Check: the user never has to carry information from one screen, tab or dialog to another in their head (IDs, numbers, previous values, filter settings); what is needed for a decision is visible where the decision is made; multi-step flows show what was chosen in earlier steps.
- Evidence: for the core flow, the list of things the user must remember between steps (target: none).
- Do not: use "four" or "seven" to limit the number of menu items, columns, tabs or options. Visible items are recognized, not recalled; the limit concerns what is held in mind, not what is on screen.

### COG-07 Situation awareness
- Basis: situation awareness has three levels: perceiving the elements, comprehending what they mean, and projecting their near-future state (Endsley, 1995).
- Applies when: the screen is used to monitor a changing system (operations dashboard, queue, fleet, pipeline, model training, incidents).
- Check: for the operator's goals, the screen shows current values (level 1), what they mean against target, limit or normal range (level 2), and where they are heading (trend, forecast, time to threshold) (level 3). Data age is visible.
- Evidence: per key indicator, how each level is shown. In the Verify stage, ask freeze-probe questions (SAGAT style): hide the screen and ask what the state is, what it means, and what will happen next.
- Do not: add trend lines and forecasts to static or reference data.

### COG-08 Interruption and resumption
- Basis: after an interruption, people need extra time to resume (resumption lag) and make more errors on the first step back; cues visible before and after the interruption reduce the cost (Altmann & Trafton, memory for goals).
- Applies when: tasks take more than a few steps, or the user is often interrupted (notifications, switching between records, waiting for long jobs or agents).
- Check: on return, the place, selection, scroll position, filters and unsaved input are as the user left them; the screen shows what was last done and what is next; the product's own interruptions (modals, notifications) wait for a natural break when they are not urgent.
- Evidence: leave the core flow midway, do something else, come back; record what was preserved.
- Do not: block the user from leaving in order to avoid interruptions.

### COG-09 From novice to expert
- Basis: expert methods such as keyboard shortcuts are faster, but many users never switch to them unless the interface helps (Cockburn, Gutwin, Scarr & Malacria, 2014).
- Applies when: the same user repeats tasks many times.
- Check: the faster method is shown where the slower one is used (shortcut hints in menus, tooltips and buttons; a command palette that shows shortcuts); the fast path does the same thing as the slow path, so nothing has to be relearned.
- Evidence: for the frequent tasks, the novice path, the expert path, and where the expert path is advertised.
- Do not: remove the visible, slower path. Novices and occasional users still need it.

## Errors and alerts (COG-10 to COG-12)

### COG-10 Slips, lapses and mistakes
- Basis: slips and lapses are failures of execution or memory while the intention was right; mistakes are failures of the plan itself (Reason, 1990; Norman).
- Applies when: always, wherever an error has a cost.
- Check: each important error in the flow is classified, and the defense fits the type.
  - Slip (wrong button, wrong row, typo): make destructive and safe controls different and apart, constrain input, show a preview of the effect, provide undo.
  - Lapse (forgotten step, lost place): show state and progress, default the next step, remind at the point of action.
  - Mistake (wrong understanding): give better information before the decision (current state, consequences, examples), not another confirmation.
- Evidence: the list of errors, their type, and the defense.
- Reason's taxonomy also has violations: deliberate departures from the intended procedure, often workarounds for a tool that is slow or blocks legitimate work. If users are expected to work around the screen, treat that as a design finding, not a user fault.
- Do not: answer every error type with a confirmation dialog. Confirmations do little against mistakes and are clicked through by habit.

### COG-11 Alert fatigue
- Basis: frequent false or non-actionable alerts desensitize people, who then ignore or override real ones; reported false-alarm rates are high in clinical settings (Cvach, 2012, review of monitor alarm fatigue) and in security operations.
- Applies when: the product raises alerts, warnings, badges or notifications.
- Check: every alert requires an action and names it; severity levels are few and visually distinct; duplicates are grouped; thresholds can be tuned; the expected alert volume per user per day at real data scale is written down and plausible.
- Evidence: the alert inventory with trigger, severity, required action, expected volume.
- Do not: remove alerts to look calm. The target is a high share of actionable alerts, not a low count.

### COG-12 Response time
- Basis: about 0.1 s feels instantaneous, about 1 s keeps the user's flow of thought, about 10 s is the limit for keeping attention on the task (Miller, 1968; Card et al., 1991; Nielsen, 1993). IBM studies reported that productivity rose as system response time fell, sharply below one second (Doherty & Thadhani, 1982).
- Applies when: always.
- Check: frequent actions respond within about 0.1 to 1 s at real data scale; longer operations follow the loading rules in `states.md`; response times are measured, not assumed.
- Evidence: measured times for the frequent actions with the realistic maximum data set.
- Do not: quote "400 ms" as a scientific threshold. It is a popular summary of the IBM work, not a measured cliff. Do not add artificial delays to make work "feel thorough" on a work screen.

## Working with automation and AI (COG-13 to COG-17)

### COG-13 Automation bias and complacency
- Basis: people under-monitor automation that is usually right (complacency) and follow wrong automated advice or miss problems it did not flag (automation bias). Both occur in experts as well as novices and are not removed by practice alone (Parasuraman & Manzey, 2010).
- Applies when: the product shows AI output or recommends decisions.
- Check: AI output is visually distinct from verified data until accepted; uncertainty is shown when the system has a basis for it; the evidence behind a recommendation is one step away; accepting is not easier than checking for consequential decisions.
- Evidence: how a wrong AI result would look on screen, and what would lead the user to notice.
- Do not: show invented confidence numbers. If the system has no calibrated measure, say what the output is based on instead.

### COG-14 Calibrated trust
- Basis: people misuse automation they trust too much and disuse automation they trust too little; the goal is trust that matches actual capability (Lee & See, 2004).
- Applies when: the product shows AI output, recommends decisions or lets an agent act.
- Check: the product says what the AI can and cannot do, shows its track record or known weak cases where available, and makes failures visible instead of silently degrading.
- Evidence: where capability and limits are stated; what the user sees when the AI fails.
- Do not: use persuasive or humanlike framing to raise trust. The aim is accuracy of trust, not more of it.

### COG-15 Overreliance and explanations
- Basis: adding explanations to AI recommendations often does not reduce overreliance. Interventions that make people think before accepting (cognitive forcing functions) reduce it, though users rate them less favorably (Buçinca et al., 2021). Explanations do reduce overreliance when checking them costs clearly less effort than doing the task (Vasconcelos et al., 2023).
- Term: "cognitive forcing function" here follows Buçinca et al. (a step that makes the person think before accepting). It is different from Norman's "forcing function", a constraint that physically prevents an action until a condition is met.
- Applies when: a wrong AI-assisted decision has a real cost.
- Check: for high-stakes decisions, the flow makes verification cheap (the evidence is highlighted, the source opens at the relevant place, a diff is shown) or asks for the user's own judgment before revealing the suggestion; explanations are shorter and easier than redoing the task.
- Evidence: steps and time needed to verify one AI result, compared with doing the task manually.
- Do not: add forcing steps to low-stakes, high-frequency actions. The friction costs more than the errors it prevents.

### COG-16 Staying able to take over
- Basis: when automation does the routine work, the human is left with monitoring and rare takeovers, loses practice, and is asked to act in exactly the hardest situations (Bainbridge, 1983).
- Applies when: an agent or automation acts with little human involvement.
- Check: the user can see what the automation is doing and why (activity log, current step); the manual path still works and is reachable; handover to the human comes with the state needed to continue (what was done, what failed, what remains).
- Evidence: stop the agent midway; record what the user is shown and whether they can finish by hand.
- Do not: require approval for every step to keep the human "in the loop". Constant approvals become automatic too (see COG-11).

### COG-17 Showing the constraints of the work domain
- Basis: ecological interface design represents the goals, limits and relationships of the work domain so that problems can be seen, not only inferred (Vicente & Rasmussen, 1992).
- Applies when: the screen supervises a physical or process system with limits and interacting variables (plant, robot, vehicle, power, training runs with resource limits).
- Check: values are shown against their limits and targets; related variables are shown together so that an abnormal relationship is visible; the display supports diagnosing unfamiliar faults, not only routine reading.
- Evidence: one abnormal scenario and how the display reveals it.
- Do not: apply to ordinary record-keeping screens.
