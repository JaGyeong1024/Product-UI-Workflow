# Cognitive checks, COG-10 to COG-12: errors and alerts

Rules for running these checks (when a check applies, what "not applicable" means, how to cite one) are in SKILL.md under "Cognitive checks". The findings come mostly from laboratory tasks and from aviation, process control and clinical settings; on work screens they are well-founded expectations, to be confirmed in the Verify stage. Each "Check" line is this skill's translation of the finding into something inspectable; the finding is the cited source.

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
