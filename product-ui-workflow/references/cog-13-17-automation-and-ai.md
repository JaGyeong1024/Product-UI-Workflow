# Cognitive checks, COG-13 to COG-17: working with automation and AI

Rules for running these checks (when a check applies, what "not applicable" means, how to cite one) are in SKILL.md under "Cognitive checks". The findings come mostly from laboratory tasks and from aviation, process control and clinical settings; on work screens they are well-founded expectations, to be confirmed in the Verify stage. Each "Check" line is this skill's translation of the finding into something inspectable; the finding is the cited source.

These apply when the product shows AI output, recommends decisions, or lets an agent act.

### COG-13 Automation bias and complacency
- Basis: people under-monitor automation that is usually right (complacency) and follow wrong automated advice or miss problems it did not flag (automation bias). Both occur in experts as well as novices and are not removed by practice alone (Parasuraman & Manzey, 2010).
- Check: AI output is visually distinct from verified data until accepted; uncertainty is shown when the system has a basis for it; the evidence behind a recommendation is one step away; accepting is not easier than checking for consequential decisions.
- Evidence: how a wrong AI result would look on screen, and what would lead the user to notice.
- Do not: show invented confidence numbers. If the system has no calibrated measure, say what the output is based on instead.

### COG-14 Calibrated trust
- Basis: people misuse automation they trust too much and disuse automation they trust too little; the goal is trust that matches actual capability (Lee & See, 2004).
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
