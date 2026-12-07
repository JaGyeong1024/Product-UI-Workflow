# Substance checks (SUB-01 to SUB-09)

AI-generated work can look finished without doing its job. These checks are itemized and countable because overall verdicts miss it:

- In a benchmark of 120 interfaces from five generative UI tools, over 25% of the design rationales shown to users were not implemented, rising to 34% for functional requirements (Imteyaz et al., "Design Theater", AIES 2026, arXiv:2607.22928).
- "Workslop": AI-generated work that looks like good work but lacks the substance to advance the task, moving the effort to whoever receives it (BetterUp Labs and Stanford Social Media Lab, Harvard Business Review, 2025).
- Judging "slop" is partly subjective, and automatic metrics and LLM judges do not yet identify it reliably (Shaib et al., "Measuring AI 'Slop' in Text", arXiv:2509.19163). Models also rate their own output more favorably than others' (Panickssery et al., 2024).

The checks apply to everything this workflow produces: documents, designs, code, copy, and the reviews themselves. Every stage rubric has a "Substance and integrity" item scored from them. The integrity blockers (IB-1 to IB-5), which fail a gate regardless of score, are in SKILL.md.

## Checks

### SUB-01 Claim fidelity
Every claim the artifacts make must be true of the result.
1. List the claims: design rationales in screen specs and `decisions.md`, "supports…/handles…/prevents…" statements, acceptance criteria marked met, statuses marked done.
2. Verify each against the artifact of the current stage. Functional and interaction claims are verified by operating the screen, not by reading markup or code.
3. Report `claims verified / claims made`, and list each unverified or false claim as a finding.
A claim with no way to verify it at this stage is rewritten as a requirement for a later stage, or removed.

### SUB-02 Specificity (swap test)
For each paragraph, rationale, message and finding: would it still be true if the product name were swapped for a different product? If yes, it carries no information. Replace it with the specific user, data, number, screen element or constraint, or delete it.

### SUB-03 Density
- No section that restates another section, the template's instructions, or the request.
- Template sections with nothing to say are removed or marked "not applicable: reason"; they are not filled with general statements.
- Length follows content. A two-screen tool does not need a twenty-page brief.
- Lists are used for parallel items, not to break one thought into fragments.

### SUB-04 Real, sample, assumed
Every number, name, quote and data row is one of: real (with source), sample (labeled as sample), or assumption (labeled, with how it will be checked). Unlabeled content is treated as a claim of being real.

### SUB-05 Usable by the next reader
The next agent or person can act without asking a question:
- a requirement has acceptance criteria that can be checked
- a screen spec names components, data formats and states precisely enough to build
- a finding has location, evidence, a proposed change and its expected effect
- visual differences are given as design value ↔ actual value

### SUB-06 Generic visual defaults
Checked against `ai-default-patterns.md`. The test is whether an element carries information or supports the task and was chosen, not whether it "looks AI-made". Tier 1 patterns (they hinder work or mislead) are findings. Tier 2 patterns (taste) pass when `DESIGN.md` or `decisions.md` records them as a choice. List only what is present, with location and the functional reason; do not rewrite the whole design to remove patterns that are not there.

### SUB-07 Generic language
In UI copy and documents:
- no filler openers and closers, hype adjectives, or vague benefit statements ("seamless", "powerful", "easily", "enhance the experience")
- no message that could appear in any product ("Something went wrong")
- the project keeps its own list of banned phrases and overused patterns in `DESIGN.md` (Do's and Don'ts), and adds to it when a pattern recurs

### SUB-08 Alternatives considered
Generative tools pull outputs toward similar solutions, and people shown AI output fixate on it (Doshi & Hauser, 2024, on story writing; Wadinambiarachchi et al., 2024, on visual ideation). Those studies establish the problem. Requiring recorded alternatives is this skill's countermeasure, borrowed from ordinary design practice; it has not been shown to remove the effect, and alternatives produced by the same model tend to resemble each other. So state for each alternative the dimension on which it differs (navigation model, unit of work, where the decision is made). For the core screen and the core flow:
- at least two structurally different alternatives are recorded in `decisions.md` (different layout, navigation model or interaction, not color variants)
- the choice is justified from the brief's usage context (frequency, data volume, device), not from general preference
- the alternatives are written before settling, not reconstructed afterwards to fill the field
Routine screens that follow an already-decided pattern do not need this.

### SUB-09 Grounded principle citations
When a principle, guideline or cognitive check is cited as a reason, the citation names what on the screen is different because of it. A principle name attached to a decision that would have been the same anyway is decoration and is removed. Numbers from research are used only within the conditions stated for them (see the "Do not" lines in the `cog-*.md` files).

## Scoring the item

- Start from the SUB-01 ratio. Below 0.8, the item cannot score more than half. The 0.8 threshold is this skill's tentative default, not a value from the cited research; the cited benchmark scores rationales as fully, partially or not implemented, while this check counts a claim as verified or not.
- Each failed check among SUB-02 to SUB-09 lowers the score; several instances of the same failure count once, with examples.
- Full points require every applicable check passed with evidence listed.
- The item applies to the reviewer too: a review that makes claims without evidence fails SUB-01.
