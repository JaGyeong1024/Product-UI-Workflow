# product-ui-workflow

A skill for AI coding agents that plan, design, build and verify **work screens**: dashboards, admin consoles, back-office and internal tools, data-heavy apps, and AI or agent features inside them. It covers the whole front end of such a screen, from the flow and the layout to the visual rules, the states, accessibility and the quality of the code.

## Why

A coding agent can produce a screen that looks finished in minutes. On a work screen, looking finished is not the test. A landing page has to make a good first impression. A work screen has to let someone finish the same task quickly and correctly for the hundredth time, on real data, and recover when something goes wrong.

Generated interfaces tend to fail that test in the same ways: layouts borrowed from landing pages, tables drawn with three sample rows, only the path where nothing goes wrong, colors and spacing chosen by default, and a report that says "tested" without a test. This skill gives the agent two things to hold on to:

- **a standard**: what the hundredth use needs from the screen, written as checks the agent builds toward and then tests
- **a rule for acceptance**: nothing counts as done until it has evidence another person can open or repeat

The expectation is that an agent using the skill produces fewer of these defects and reports its own work more truthfully. That expectation has not been measured in a controlled comparison.

## An example

A developer asks an agent for an orders dashboard.

Without the skill, a typical result has four stat cards of equal size with large numbers, a table with three invented customers, a violet accent, a spinner, and one error message that reads "Something went wrong". The agent reports that the dashboard is complete and tested.

With the skill, the agent first asks who uses the screen, how often, and on how many orders. It designs the table for two thousand rows, keeps filters in the URL, shows each number with its target and trend, and defines what the screen shows when it is empty, loading, partly failed or forbidden. It takes colors and spacing only from `DESIGN.md` and checks their contrast with a script. It writes a test for the core flow and breaks the feature once to see the test fail. Its review lists what was run, on which data, and what could not be verified and who has to run it.

This example illustrates the intent. It is not a recorded result.

## What it does

- **Four stages with gates**: Plan, Design, Build, Verify. Each stage has a 100-point rubric made of itemized checks. A gate passes, fails, or is not decided when only missing verification stands in the way.
- **Checks that are both target and test**: 17 cognitive checks (`COG`), 10 visual checks (`VIS`), 10 implementation checks (`IMP`) and 9 substance checks (`SUB`), plus rules for tables, forms, dashboards, states, messages, accessibility and AI features. A cognitive, visual or implementation check says when it applies, what must be true, what evidence to keep, and how it is usually misused. A substance check says what to count or compare.
- **Visual rules with numbers**: a type scale, color roles, a spacing scale, density and depth, held in `DESIGN.md` and checked on screenshots and by script. A starting token set is included for projects that have none.
- **Implementation quality**: the project's own type check, linter, tests and build must pass, and ten checks cover what those tools miss on work screens: one data layer, state in one place, lists at real scale, racing requests, contained errors, tests that fail when the feature breaks.
- **Evidence-only acceptance**: every check is pass, fail, not applicable or unverified. Five integrity blockers fail a gate whatever the score, such as reporting a test that was not run or presenting invented data as real.
- **A record other agents can continue from**: `docs/ux/` holds the brief, requirements, flows, screen specs, states, test plan, decisions and reviews. Agents that do not share a conversation can continue and review each other's work.
- **Checkpoint mode**: one review of the current state with findings and proposed changes, for use in the middle of development.
- **Four scripts** for what should not be judged by eye: the gate from a review's scores, contrast ratios of the color tokens, visual values in the source that are not tokens, and a Keystroke-Level Model estimate.

## What it is not

- Not for marketing pages, landing pages or brand pieces.
- Not a replacement for testing with users. The Verify stage asks for measurements with users and limits the score when there are only estimates.
- Not a validated measure of quality. The rubric weights are design judgments, and the same work can score differently between runs and between models. The findings and the list of unverified checks carry the information.
- Not a tool for making a service usable by AI agents that visit it from outside. That is a different job; see "Related".

## Install

```
git clone https://github.com/JaGyeong1024/Product-UI-Workflow.git
```

The skill is the inner `product-ui-workflow/` folder, the one that contains `SKILL.md`.

**Claude Code.** Copy that folder into `~/.claude/skills/` to use it in all projects, or into `.claude/skills/` inside a project to use it there.

**Other agents.** Some agents read the same `SKILL.md` folder format; check your agent's documentation. Otherwise put the folder where the agent can read it and add a line to the instruction file it reads (`AGENTS.md`, `GEMINI.md`):

```
When asked to run product-ui-workflow, read path/to/product-ui-workflow/SKILL.md and follow it.
```

The scripts need Python 3.8 or later and nothing else.

## Use

The skill loads only when you name it.

```
run product-ui-workflow for <product or feature>
product-ui-workflow design stage
product-ui-workflow checkpoint
```

- **A new product or a new core flow**: run it for the product. The agent goes through the four stages, reviews each against its rubric, and reports at the end. It stops earlier when a decision is yours: the scope, the priorities, the stack, or anything hard to undo.
- **Work in progress**: ask for a checkpoint. The agent reviews the current state once, writes findings, and changes no code.
- **A small change**, such as one component or a copy fix: ask for a checkpoint. The agent scores only the rubric items the change touches.

The agent writes its documents in your language and keeps IDs and file names in English.

## Layout

```
product-ui-workflow/
  SKILL.md                 the four parts: standard, acceptance, record, run
  references/
    cognition.md           COG-01 to COG-17: perception, memory, errors, alerts, automation and AI
    visual.md              VIS-01 to VIS-10, and how to check the rendered screen
    implementation.md      IMP-01 to IMP-10
    substance-checks.md    SUB-01 to SUB-09
    ai-default-patterns.md dated list of generated-UI defaults on work screens
    work-screens-*.md      rules for structure, data, actions and feedback
    states.md              the states every screen defines, and message rules
    accessibility.md       WCAG 2.2 AA checks for work screens
    agentic-interfaces.md  AI and agent features inside the product
    design-system.md       tokens, where DESIGN.md comes from, design QA
    stack-adaptation.md    applying the checks in different stacks
    evaluation.md          estimating, walking through, testing, measuring
    rubric-*.md            one rubric per stage
  templates/               one worked example: every docs/ux/ file, DESIGN.md and a review
  scripts/
    gate.py                total and gate from a review's score block
    contrast.py            contrast ratios of the DESIGN.md color tokens
    raw_values.py          visual values in the source that are not tokens
    klm.py                 Keystroke-Level Model estimate
```

`SKILL.md` is read at every invocation. The other files are read when the stage or the check needs them.

## Limitations

- Many Build and Verify checks need a running app, a screen reader or real users. Without them those checks stay unverified and the gate ends as "not decided". The agent then reports what has to be run and by whom.
- The cognitive checks rest on findings from laboratory, aviation, process-control and clinical studies. On a work screen they are well-founded expectations, not proven effects for a given product.
- The figures in the visual checks are WCAG minimums and conventions of established design systems. They are not findings about user outcomes.
- `visual.md`, `implementation.md` and `raw_values.py` are written for a web stack. `stack-adaptation.md` maps the checks to Flutter, SwiftUI and Jetpack Compose, with less detail.
- `ai-default-patterns.md` comes from community observation, not research, and is dated. It needs revision as generation tools change.
- The skill has not been evaluated in controlled comparisons against working without it.

## Related

[UIUX4Agent](https://github.com/JaGyeong1024/UIUX4Agent) is a separate skill with a different user in mind. This skill builds the screen for the person who works in it. UIUX4Agent prepares a web service for the AI agents that visit it from outside, through the screen, the API or an MCP server, and does not restyle the screen.

## License

MIT. See [LICENSE](LICENSE).
