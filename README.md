# ⚖️ Responsible AI Skills

> **A skills framework for coding agents that enforces responsible AI practices — bias assessment, fairness testing, explainability, governance documentation, and alignment review. Auto-activates when you build AI systems.**

[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Plugin-orange?style=flat-square)](https://docs.anthropic.com/en/docs/claude-code)
[![Skills](https://img.shields.io/badge/Skills-8-blue?style=flat-square)](skills/)
[![LinkedIn](https://img.shields.io/badge/-Linda_Oraegbunam-blue?logo=linkedin&style=flat-square)](https://www.linkedin.com/in/linda-oraegbunam/)
[![Twitter](https://img.shields.io/badge/-@Obie__Linda-black?logo=x&style=flat-square)](https://twitter.com/Obie_Linda)

---

Most AI systems are built the way most software is built: fast, focused on the happy path, tested against average cases. For AI systems that make decisions about people — who gets a benefit, who gets flagged, whose application is prioritised — that's not good enough.
These skills make responsible AI practices automatic.

When your agent is building a classifier, it automatically runs a bias assessment. When it's designing an agent pipeline, it enforces human oversight by default. When it's about to mark an AI feature done, it runs a structured alignment review. You don't have to remember — the skills enforce it.

---

## Installation

### Claude Code

```bash
/plugin marketplace add obra/superpowers-marketplace
/plugin install responsible-ai-skills@superpowers-marketplace
```

### Manual Installation (any agent)

Tell your agent:

```
Fetch and follow the instructions at:
https://raw.githubusercontent.com/obielin/responsible-ai-skills/main/INSTALL.md
```

### Works With
- Claude Code (native plugin)
- Claude API (via skills injection)
- Any agent that reads Markdown skill files

---

## The 8 Skills

Skills activate **automatically** when your agent detects a relevant task. You don't invoke them manually — they trigger when needed.

| Skill | Triggers When | Enforces |
|---|---|---|
| 🚀 **getting-started** | Any AI/ML task begins | Overview of all skills; mandatory workflow |
| 🔍 **bias-assessment** | Loading data, training models | Representation checks, fairness metrics, mitigation |
| 🧪 **fairness-testing** | Writing ML tests | Demographic parity, equal opportunity, FPR tests in CI |
| 💡 **explainability-by-default** | Building prediction/classification systems | SHAP integration, plain-English explanations, explanation tests |
| 🔐 **responsible-data-handling** | Accessing or processing datasets | Data classification, minimisation, pseudonymisation, audit logging |
| 👁️ **human-oversight-design** | Designing autonomous agents | Action registry, approval gates, corrigibility, audit trails |
| 📋 **governance-documentation** | Before production deployment | Model card, risk assessment, ATRS entry, incident plan |
| ✅ **alignment-review** | Before any AI feature is "done" | Final 8-section audit gate — nothing ships without passing |

---

## What Each Skill Enforces

### `bias-assessment`
- Dataset representation check across protected characteristics (age, sex, ethnicity, disability)
- Proxy variable detection (postcode, name, school as proxies for protected groups)
- Three fairness metrics computed: demographic parity, equal opportunity, predictive parity
- Bias threshold enforcement (default: max 5% gap between groups)
- Mitigation options: reweighting, threshold adjustment, data collection

### `fairness-testing`
- RED-GREEN-REFACTOR cycle adapted for fairness
- 5 mandatory test types: demographic parity, equal opportunity, FPR parity, minority group performance, regression guard
- CI integration with `@pytest.mark.fairness` — fairness failures are build failures
- Baseline recording so regressions are caught automatically

### `explainability-by-default`
- Architecture selection guided by interpretability-first principle
- SHAP integration at training time (not retrofitted)
- Standard `ExplainableModel` wrapper with `explain()` API
- Plain-English explanation reviewed by non-technical person before ship
- Explanation consistency tests

### `responsible-data-handling`
- Data classification system (Public / Internal / Personal / Sensitive / High Risk)
- Mandatory classification comments in code
- Data minimisation enforcement
- Pseudonymisation helpers with secure salt management
- Audit logging for all personal data access
- Credential leak detection

### `human-oversight-design`
- Action registry with explicit control levels (autonomous / supervised / blocked)
- `OversightGate` — human approval required before supervised actions execute
- `AgentController` — stop/pause/resume capability built into every agent
- Audit log capturing every step, decision, and human approval
- Override rate monitoring (low override rate = automation bias alert)

### `governance-documentation`
- Model card generator script
- Risk assessment template (Tier 1–4 classification)
- ATRS entry template for UK public sector
- Incident response plan with severity levels and escalation matrix
- Monitoring plan with alert thresholds and named owner

### `alignment-review`
- 8-section structured self-audit
- Goal alignment verification
- Fairness test run (`pytest -m fairness`)
- Explainability spot-check (5 random cases)
- Data handling verification (credential scan)
- Governance document checker script
- "Hard questions" section — written answers required, not checkboxes
- Nothing ships until every item is complete

---

## Relationship to obra/superpowers

These skills are designed to **complement superpowers, not replace it**:

| superpowers | responsible-ai-skills |
|---|---|
| Enforces TDD, planning, systematic debugging | Enforces bias assessment, fairness testing, governance |
| For any software project | Specifically for AI/ML systems |
| Development methodology | Responsible AI methodology |

**Use both.** Install superpowers for your general development workflow. Install responsible-ai-skills for AI-specific responsible development.

---

## Why This Exists

Most AI systems are built the way most software is built: fast, focused on the happy path, tested against average cases. For general software, that's often fine.

For AI systems that make decisions about people — who gets a benefit, who gets flagged, whose application is prioritised — it's not fine. Errors are not random. They cluster. They fall disproportionately on people who are already marginalised. And they are invisible without the right tests.

These skills build the right tests, the right documentation, and the right oversight into the development process — automatically, before the code ships.

---

## Contributing

Contributions welcome — especially:
- New skills for specific AI contexts (LLMs, computer vision, recommender systems)
- Improvements to existing skill workflows
- Language/framework-specific implementation guides (R, Julia, TypeScript)
- Sector-specific adaptations (healthcare, criminal justice, financial services)

To write a new skill, follow the pattern in any existing `SKILL.md`:
1. YAML frontmatter with `name` and `description` (description = when to trigger)
2. Phased workflow with concrete, runnable code
3. Completion checklist at the end
4. Test it: would an agent that read only this file know exactly what to do?

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## Related Projects

- **[agentic-alignment-toolkit](https://github.com/obielin/agentic-alignment-toolkit)** — Python package for evaluating goal-alignment, value drift, and oversight gaps in autonomous AI pipelines (the technical counterpart to these skills)
- **[public-sector-ai-playbook](https://github.com/obielin/public-sector-ai-playbook)** — Governance templates and frameworks for deploying AI in UK public sector contexts
- **[obra/superpowers](https://github.com/obra/superpowers)** — The skills framework this is built to complement

---

## Licence

MIT — see [LICENSE](LICENSE).

---

## Author

**Linda Oraegbunam** — AI & ML Engineer | PhD Candidate, Leeds Business School

- 💼 [LinkedIn](https://www.linkedin.com/in/linda-oraegbunam/)
- 🐦 [X / Twitter](https://twitter.com/Obie_Linda)
- 📺 [YouTube — AI with Linda](https://youtube.com/@AIwithLinda)

---

> ⭐ If these skills help you build more responsible AI, please star the repo — it helps others building accountable AI systems find it.
