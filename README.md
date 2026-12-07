# product-ui-workflow

A skill for AI coding agents that plan, design, build and check **work-screen UIs**: dashboards, admin consoles, back-office and internal tools, data-heavy apps, and AI or agent features inside them.

Work screens are judged differently from landing pages. A landing page has to make a good first impression. A work screen has to let someone finish the same task quickly and correctly for the hundredth time, on real data, and recover when something goes wrong. This skill keeps an agent's attention on that.

## What it does

- **Four stages with gates**: Plan, Design, Build, Verify. Each stage has a 100-point rubric made of itemized checks, and a gate the work must pass before the next stage.
- **Integrity blockers**: five conditions that fail a gate regardless of the score, such as reporting a test that was not run or presenting invented data as real.
- **Evidence-only scoring**: every check is pass, fail, not applicable (only when its condition is false) or unverified. Unverified counts against the score, so an agent cannot pass a gate by assuming.
- **Cognitive checks**: 17 checks derived from cognitive science and human factors (grouping, graphical perception, working memory, situation awareness, interruption, error types, alert fatigue, response time, automation bias, takeover). Each one has a "Do not" line against common misuse, such as capping menus at seven items.
- **Substance checks**: checks against work that looks finished but is not: design rationales with no implementation behind them, generic text, unlabeled sample data, generated-UI defaults.
- **Shared files for several agents**: `docs/ux/` in the project holds the brief, requirements, flows, screen specs, states, test plan, decisions and reviews, plus a `DESIGN.md` with UI rules. Agents that do not share a conversation can continue each other's work and review it.
- **Checkpoint mode**: one review pass of the current state, with findings and concrete improvements, for use in the middle of development by any agent.

## What it is not

- Not for marketing pages, landing pages or brand pieces.
- Not a replacement for testing with users. The Verify stage asks for user measurements and caps the score when there are only expert estimates.
- Not a validated measure of quality. The rubric weights are design judgments. The same work can score differently between runs and between models, so treat a score as a coarse signal. The findings and the list of unverified checks carry the information.

## Install

### Claude Code

Copy the `product-ui-workflow/` folder into one of:

- `~/.claude/skills/` to use it in all projects
- `.claude/skills/` inside a project to use it there

### Other agents

Some agents read the same `SKILL.md` folder format; check your agent's documentation. Otherwise, put the folder where the agent can read it and add a line to the instruction file it reads (`AGENTS.md`, `GEMINI.md`):

```
When asked to run product-ui-workflow, read path/to/product-ui-workflow/SKILL.md and follow it.
```

Paths inside the skill that start with `references/` or `templates/` are relative to the skill folder.

## Use

The skill loads only when you name it:

```
run product-ui-workflow for <product or feature>
product-ui-workflow design stage
product-ui-workflow checkpoint
```

For a small change, such as one component or a copy fix, use checkpoint mode. The skill then scores only the rubric items the change touches.

The skill writes its documents in your language and keeps IDs and file names in English.

## Layout

```
product-ui-workflow/
  SKILL.md                 modes, what to read when, integrity blockers, scoring and gates, multi-agent rules
  references/
    rubric-*.md            one rubric per stage
    cog-*.md               cognitive checks COG-01 to COG-17, in four files by topic
    substance-checks.md    SUB-01 to SUB-09
    work-screens-*.md      patterns for structure, data, actions and feedback
    states.md              the state set every screen defines, and message rules
    agentic-interfaces.md  AI and agent features inside the product
    design-system.md       tokens, DESIGN.md, design QA
    accessibility.md       WCAG 2.2 AA checks for work screens
    hci-principles.md      heuristics, estimation laws, human-AI guidelines, measurement
    ai-default-patterns.md dated list of generated-UI defaults on work screens
    stack-adaptation.md    applying the checks in different stacks
  templates/               one template per docs/ux/ file, DESIGN.md, the review report
```

`SKILL.md` is read at every invocation. The other files are read only when the current stage or check needs them.

## Limitations

- Many Build and Verify checks need a running app, a screen reader or real users. Without them those checks stay unverified and the gate ends as "not decided". The skill then reports what has to be run and by whom.
- Most cognitive checks rest on findings from laboratory, aviation, process-control and clinical studies. On work screens they are well-founded expectations, not proven effects for a given product.
- `ai-default-patterns.md` comes from community observation, not research, and is dated. It needs revision as generation tools change.
- The skill has not been evaluated in controlled comparisons against working without it.

## License

MIT. See [LICENSE](LICENSE).
