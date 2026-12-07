# Cognitive checks, COG-01 to COG-05: perception and attention

Rules for running these checks (when a check applies, what "not applicable" means, how to cite one) are in SKILL.md under "Cognitive checks". The findings come mostly from laboratory tasks and from aviation, process control and clinical settings; on work screens they are well-founded expectations, to be confirmed in the Verify stage. Each "Check" line is this skill's translation of the finding into something inspectable; the finding is the cited source.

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
- Basis: judgments of position along a common scale are the most accurate, then length, then angle and slope, with area least accurate (Cleveland & McGill, 1984, 1987).
- Applies when: the screen has charts or visual encodings of quantity.
- Check: quantities the user must compare precisely are encoded by position or length on a common axis (bar, dot, line), not by angle, area or color intensity; axes start and scale honestly; exact values are available.
- Evidence: each chart, the comparison it supports, the encoding used.
- Do not: ban pies, bubbles or heatmaps outright. They are acceptable for a rough impression or a few parts of a whole; the check is about comparisons that need accuracy.
