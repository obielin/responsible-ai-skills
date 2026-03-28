# Contributing to Responsible AI Skills

## What Makes a Good Skill

A skill is a **reference guide for a proven technique** — not a vague suggestion. Every skill must:

1. **Trigger clearly** — the description in the YAML frontmatter must answer "should I read this right now?" — not "what does this skill do?"
2. **Have concrete, runnable code** — no pseudocode, no "implement X". Real Python/bash that works.
3. **Have a completion checklist** — the agent must know when the skill is done.
4. **Be testable** — would an agent that read only this file know exactly what to do, in what order?

## Skill File Format

```markdown
---
name: skill-name
description: Use when [specific triggering conditions]. Do NOT [common mistake].
---

# Skill Title

[One-sentence purpose]

## Phase 1: [First thing to do]

[Concrete steps with runnable code]

## Phase 2: [Next thing]

[More concrete steps]

## Completion Checklist

- [ ] Item 1
- [ ] Item 2
```

## Writing the Description

The description is the most critical part. It's what Claude reads (~100 tokens) to decide whether to load the full skill.

**Good:**
```
description: Use when loading datasets, training ML models, or evaluating model performance. Do NOT skip this for "small" or "simple" models.
```

**Bad:**
```
description: A comprehensive bias assessment framework that checks representation, computes fairness metrics, and provides mitigation strategies.
```

The bad version describes the skill. The good version describes when to use it.

## Testing Your Skill

Before submitting a PR, test your skill by:

1. Starting a fresh agent session
2. Describing a task that should trigger your skill
3. Verifying the agent loads and follows your skill
4. Verifying the agent completes the checklist correctly

## Contribution Ideas

- New skills: LLM-specific responsible AI (hallucination testing, prompt injection defence, output validation)
- New skills: Computer vision fairness (skin tone representation, demographic labelling)
- New skills: Recommender system fairness (filter bubble, demographic amplification)
- Script improvements: More robust CLI tools for bias checking and governance
- Framework-specific guides: R, Julia, TypeScript, Rust implementations
- Sector adaptations: Healthcare, criminal justice, financial services versions

## PR Requirements

- [ ] Skill follows the YAML frontmatter format
- [ ] Description is trigger-focused, not summary-focused
- [ ] All code examples are runnable (tested in Python 3.10+)
- [ ] Completion checklist is specific and verifiable
- [ ] No vague instructions ("implement appropriate measures" → not acceptable)
- [ ] Skill tested with at least one real agent session

## Questions

Open an issue or reach out on [LinkedIn](https://www.linkedin.com/in/linda-oraegbunam/).
