# Evaluation: estimating, walking through, testing, measuring

How to find out whether a design or a build works, before and after there are users. Each method says what it can show and what it cannot, so that its result is reported as what it is.

Contents: which method when · estimating before building · reviewing without users · testing with users · measures tied to the cognitive checks

## Which method when

| Stage | Use | The result is labeled |
|---|---|---|
| Plan | choose the success metrics and how each baseline will be measured | not applicable: nothing is measured yet |
| Design | KLM estimates for the frequent tasks; a cognitive walkthrough of the core flow; a paper or clickable prototype with users when users are available | "expert estimate", or "measured with users" |
| Build | measurements in the running app (response times, steps, states) | "measured in app" |
| Verify | the planned metrics; a heuristic evaluation; a cognitive walkthrough; tests with users; the cognitive measures below | one of the three labels, per result |

An estimate is never reported as a measurement (integrity blocker IB-4).

## Estimating before building

### Keystroke-Level Model (Card, Moran and Newell, 1980)

Use it to compare two designs of the same frequent task. It estimates the time a skilled user needs when making no errors. The operator times are those of the original paper, except `B`, which comes from Kieras's later guide to the model; the 1980 paper counts a mouse button press as a `K`.

1. Write the task as a sequence of operators.
   - `K` a keystroke or key press: 0.20 s for a skilled typist, 0.28 s for an average one
   - `P` pointing with the mouse to a target: 1.10 s
   - `B` a mouse button press or release: 0.10 s; a click is `BB`
   - `H` moving a hand between keyboard and mouse: 0.40 s
   - `M` mental preparation before a unit of action: 1.35 s
   - `R` waiting for the system: the measured or assumed time
2. Place one `M` before each decision or each command the user has to recall, not before every key of a word being typed.
3. Run `scripts/klm.py "M P BB P BB vs M K K"` and record both sequences with the result.

The model says nothing about learning, errors or fatigue. Report the numbers as an estimate and name the model.

### Pointing and choosing

Two regularities help when placing controls. Use them to compare placements, not to compute times.

- Reaching a target takes longer the farther away and the smaller it is (Fitts's law). Put the controls of a frequent action near where the pointer already is, and make them larger than rare ones. Minimum sizes are in `accessibility.md`.
- Choosing takes longer the more options have to be compared (Hick-Hyman law). This holds for options the user weighs against each other, not for a familiar list that is scanned. Put frequent options first, group the rest, and show rare ones on request.

## Reviewing without users

Each of these is one evaluator's judgment. Say so, and where another agent or a person is available, combine independent passes: one evaluator finds only part of the problems.

### Cognitive walkthrough (Wharton et al., 1994)

Shows where a first-time user gets stuck. For each step of the core flow, answer four questions from the screen spec or the built screen, and record every "no" as a finding.

1. Will the user try to do the right thing at this step?
2. Will they notice that the control for it is there?
3. Will they connect the control with what they want?
4. After acting, will they see that it worked?

### Heuristic evaluation (Nielsen, 1994)

Shows problems across the whole interface. Go through each screen against the ten heuristics and record each problem with the heuristic's number, the place, and a severity from 0 (not a problem) through 1 (cosmetic), 2 (minor), 3 (major) to 4 (prevents the task).

1. Visibility of system status
2. Match between the system and the real world
3. User control and freedom
4. Consistency and standards
5. Error prevention
6. Recognition rather than recall
7. Flexibility and efficiency of use
8. Aesthetic and minimalist design
9. Help users recognize, diagnose and recover from errors
10. Help and documentation

### Real-scale runs

Load the cases under "Real-data scale" in `work-screens-data.md` and record what breaks. This is a measurement in the app, not a judgment.

## Testing with users

You cannot run these yourself. Prepare the tasks and the data, ask the developer to run the sessions or to supply the results, and record who ran them and when.

- **Task success**: the share of participants who complete the task without help.
- **Time on task**: report the median and compare it with the baseline of the current method.
- **Errors**: the number per task and the kind of each.
- **SEQ** (Single Ease Question): one rating from 1 to 7 right after each task.
- **SUS** (System Usability Scale, Brooke, 1996): ten items, a score from 0 to 100. Use it to compare versions over time, not as a grade.
- **NASA-TLX** (Hart and Staveland, 1988): rated workload on six scales. Use it for monitoring screens and other demanding tasks, to compare two designs of the same task.

A handful of participants per round finds many of the major problems and not all of them. Several small rounds, with fixes between them, find more than one large round.

## Measures tied to the cognitive checks

Each is recorded with its label: measured with users, measured in app, or expert estimate.

| Measure | How | Check |
|---|---|---|
| Memory load | count what the user has to carry in their head from one step of the core flow to the next; the target is nothing | COG-06 |
| Situation awareness | freeze the screen, hide it, and ask what the state is, what it means, and what will happen next | COG-07 |
| Resumption | leave the core flow midway, do something else, return; record what was kept, the time to the first action and any error in it | COG-08 |
| Alert quality | the share of alerts that led to an action | COG-11 |
| Response time | the frequent actions, timed with the maximum data set | COG-12 |
| Reliance on AI | in a test set with known answers, the share of wrong AI results that were accepted and of correct ones that were rejected | COG-13, COG-15 |
