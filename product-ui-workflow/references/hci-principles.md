# HCI principles and measurement

Principles to justify design choices, laws that give quantitative estimates, guidelines for AI features, and methods for the Verify stage. Cite the principle by name in `decisions.md` when it is the reason for a choice.

The checkable forms of perception, memory, attention, error and human-automation findings are in the `cog-*.md` files (COG-01 to COG-17); this file holds the general principles, the estimation laws and the evaluation methods.

Contents: usability heuristics · interaction principles · quantitative laws (Fitts, Hick-Hyman, KLM) · human-AI interaction guidelines · measurement and evaluation methods, including cognitive measures

## Usability heuristics (Nielsen, 1994)

Use these for heuristic evaluation in the Design and Verify stages. Rate each problem's severity (0 none, 1 cosmetic, 2 minor, 3 major, 4 catastrophic).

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

## Interaction principles

- **Gulfs of execution and evaluation (Norman)**. The user must be able to see how to do what they want, and to tell whether it worked. Most state-design problems are evaluation-gulf problems.
- **Signifiers and feedback (Norman)**. Interactive things should look interactive; every action needs a perceivable response.
- **Recognition over recall**. Show options, recent items and current values instead of making users remember them across screens.
- **Consistency**. Same thing, same look, same place, same word. Users also bring expectations from other tools they use, so follow common platform conventions unless there is a strong reason not to.
- **Working memory**. See COG-06.

## Quantitative laws

Use these to compare alternatives and to estimate, not as exact predictions. Label results as estimates.

### Fitts's law

Time to reach a target grows with distance and shrinks with target size (MT = a + b·log2(D/W + 1) in the Shannon formulation). Practical use:
- Put frequent targets close to where the pointer or attention already is, and make them large.
- Screen edges and corners are easy targets for mouse users.
- Minimum target sizes: WCAG 2.2 AA requires at least 24×24 CSS px (with exceptions); platform guidelines recommend about 44×44 pt (Apple) and 48×48 dp (Material) for touch.

### Hick-Hyman law

Decision time grows roughly with the logarithm of the number of equally likely choices. It applies to choosing among options the user must compare, not to scanning a familiar list. Practical use: group options, show the frequent ones first, and use progressive disclosure for rare ones.

### Keystroke-Level Model (Card, Moran and Newell, 1980)

Estimates expert, error-free task time by summing operators. Useful for comparing two designs of the same frequent task.

- K: keystroke or button press. About 0.20 s for an average skilled typist; 0.28 s for an average non-secretary typist; up to 1.2 s for a poor typist.
- P: point with a mouse to a target. About 1.1 s.
- B: mouse button press or release. About 0.1 s (a click is BB, about 0.2 s).
- H: move hands between keyboard and mouse. About 0.4 s.
- M: mental preparation. About 1.35 s, placed before each chunk of action by the standard placement rules.
- R: system response time the user waits for, measured or assumed.

Example: selecting a row and pressing a toolbar button with the mouse ≈ M + P + BB + P + BB ≈ 1.35 + 1.1 + 0.2 + 1.1 + 0.2 = 3.95 s. The same action with a keyboard shortcut while the hands are already on the keyboard ≈ M + K + K ≈ 1.35 + 0.2 + 0.2 = 1.75 s.

Limits: KLM assumes skilled users who make no errors and does not model learning, errors or fatigue. Do not report KLM numbers as measured results.

## Human-AI interaction guidelines (Amershi et al., CHI 2019)

18 guidelines, grouped by when they apply. Check AI features against them in the Plan and Design stages.

Initially
- G1 Make clear what the system can do.
- G2 Make clear how well the system can do what it can do.

During interaction
- G3 Time services based on context.
- G4 Show contextually relevant information.
- G5 Match relevant social norms.
- G6 Mitigate social biases.

When wrong
- G7 Support efficient invocation.
- G8 Support efficient dismissal.
- G9 Support efficient correction.
- G10 Scope services when in doubt.
- G11 Make clear why the system did what it did.

Over time
- G12 Remember recent interactions.
- G13 Learn from user behavior.
- G14 Update and adapt cautiously.
- G15 Encourage granular feedback.
- G16 Convey the consequences of user actions.
- G17 Provide global controls.
- G18 Notify users about changes.

## Measurement and evaluation methods

With real users
- **Task success rate**: share of participants who complete the task without help.
- **Time on task**: report median, and compare with the current method's baseline.
- **Error rate**: errors per task, with the kind of error.
- **SUS (System Usability Scale, Brooke 1996)**: 10 items, score 0–100. Around 68 is commonly cited as average (Sauro). Useful for comparison over time, not as an absolute grade.
- **NASA-TLX (Hart & Staveland, 1988)**: subjective workload on six subscales. Useful for monitoring and other high-workload screens, to compare designs or versions of the same task.
- **SEQ (Single Ease Question)**: one 7-point rating right after each task.
- A handful of users per round finds many of the major problems, but not all; run several small rounds rather than one large one.

Without real users (what an agent can do; label results as expert estimates)
- **Heuristic evaluation**: walk each screen against the 10 heuristics and record problems with severity. The method is defined for several evaluators working independently, because one evaluator finds only part of the problems. One agent's pass is one evaluator: say so, and where another agent or person is available, combine independent passes.
- **Cognitive walkthrough (Wharton et al., 1994)**: for each step of the core task, ask: will the user try to do the right thing? Will they notice the correct action is available? Will they connect the action with their goal? Will they see progress after the action?
- **KLM estimates** for the frequent tasks, current method vs. new design.
- **Real-scale data runs**: load the cases listed in `work-screens-data.md` (Real-data scale) and record what breaks.

Cognitive measures (from the `cog-*.md` checks; label each result as measured or estimated)
- **Working memory load**: count the items the user carries between steps of the core flow (COG-06; target none).
- **Situation awareness**: freeze-probe questions on the three levels, SAGAT style: hide the screen and ask what the state is, what it means, what happens next (COG-07).
- **Resumption**: time and errors on the first action after leaving the core flow midway and returning (COG-08).
- **Alert quality**: share of alerts that led to an action (COG-11).
- **Response time**: measured for frequent actions with the realistic maximum data set (COG-12).
- **Reliance on AI**: share of wrong AI results accepted, and of correct ones rejected, in a test set (COG-13, COG-15).
