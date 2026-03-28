# Installing Responsible AI Skills

## Claude Code (Plugin)

```bash
/plugin marketplace add obra/superpowers-marketplace
/plugin install responsible-ai-skills@superpowers-marketplace
```

Restart Claude Code. You should see the session-start hook confirming the skills are loaded.

## Manual Installation (Claude Code without marketplace)

```bash
# Clone into your Claude skills directory
git clone https://github.com/obielin/responsible-ai-skills.git \
  ~/.claude/skills/responsible-ai-skills

# Tell Claude to load the getting-started skill
echo "Read skills/responsible-ai-skills/skills/getting-started/SKILL.md and follow it." >> ~/.claude/CLAUDE.md
```

## Manual Installation (Any Agent)

Add to your agent's system prompt or context:

```
You have Responsible AI Skills available at:
skills/responsible-ai-skills/skills/

Before building any AI system component, search for a relevant skill and read it.
Available skills:
- getting-started/SKILL.md     (read this first)
- bias-assessment/SKILL.md
- fairness-testing/SKILL.md
- explainability-by-default/SKILL.md
- responsible-data-handling/SKILL.md
- human-oversight-design/SKILL.md
- governance-documentation/SKILL.md
- alignment-review/SKILL.md    (read this last, before marking anything done)
```

## Verify Installation

Ask your agent:
```
What responsible AI skills do you have available?
```

It should list the 8 skills and describe when they activate.

## Optional: Install alongside superpowers

These skills are designed to work alongside obra/superpowers:

```bash
# Install superpowers first
/plugin install superpowers@superpowers-marketplace

# Then install responsible-ai-skills
/plugin install responsible-ai-skills@superpowers-marketplace
```

Both skill sets will activate automatically for their respective contexts.
