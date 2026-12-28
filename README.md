# TMSDN Agent Protocol

Reusable workflows for evidence-first engineering, frontend review, QA, planning, clear writing, and short-form video. The core agreement is to be a thinking partner, inspect evidence before acting, and ask only when permission, product intent, or a consequential tradeoff is unresolved.

## Work-related workflows

| Need | Skill |
| --- | --- |
| Collaboration and unslop writing | [thomas-working-protocol](skills/thomas-working-protocol/SKILL.md) |
| Features, fixes, and refactors | [engineering-standards](skills/engineering-standards/SKILL.md) |
| Frontend code review | [jublia-fe-reviewer](skills/jublia-fe-reviewer/SKILL.md) |
| Final merge/release review | [final-review](skills/final-review/SKILL.md) |
| UX and QA readiness | [frontend-review-checklist](skills/frontend-review-checklist/SKILL.md) |
| Technical investigation | [research](skills/research/SKILL.md) |
| PR title and description | [jublia-pr-description](skills/jublia-pr-description/SKILL.md) |
| Primary-test scenarios | [jublia-primary-test](skills/jublia-primary-test/SKILL.md) |
| Product request or PRD drafting/review | [product-requirements](skills/product-requirements/SKILL.md) |
| Jira delivery planning | [jira-planning-framework](skills/jira-planning-framework/SKILL.md) |
| Incident and root-cause analysis | [jublia-issue-analysis](skills/jublia-issue-analysis/SKILL.md) |
## Content-related workflows

| Need | Skill |
| --- | --- |
| Brainstorm content angles, narrative hooks, rehooks, scripts, and storyboards | [short-form-storytelling](skills/short-form-storytelling/SKILL.md) |
| Render vertical infographics or story-driven videos with optional AI narration | [remotion-infographic](skills/remotion-infographic/SKILL.md) |

For short-form story ideas, choose storytelling first. For finished videos, it hands off to Remotion for production and verification. For factual infographics, use Remotion directly. Both groups retain the existing flat skill directory layout so installed skill paths and sibling references remain compatible.

## Set up a tool

1. Make the repository accessible to the target agent. [AGENTS.md](AGENTS.md) routes work to the relevant skill; load only the instructions and references needed for the task.
2. Install the sibling skill folders under `skills/` through the tool's supported Agent Skills discovery mechanism. `final-review` depends on the reviewer and checklist, and the working protocol links to engineering-standards. Keep those relative relationships intact.
3. For Codex, merge [the global working-agreements template](adapters/codex/AGENTS.md) into the active profile's global instructions without discarding existing rules. Resolve installed skills through that profile's catalog. Avoid duplicate copies of the same skill across discovery locations.
4. Start a fresh context and verify that the agreements and updated skill descriptions are supplied. Follow the actual host's instruction hierarchy and applicable repository rules.

A useful setup request for another agent:

> Install the skills from this repository using your supported skill-discovery mechanism. For Codex, merge adapters/codex/AGENTS.md into the active global instructions while preserving existing rules. Back up replaced files, keep sibling references intact, and verify the installed bytes and fresh-context loading. Report anything that could not be verified.

The folder format follows [Agent Skills](https://agentskills.io/specification). See [OpenAI's skill documentation](https://learn.chatgpt.com/docs/build-skills) and [global instructions documentation](https://learn.chatgpt.com/docs/agent-configuration/agents-md) for Codex discovery. A repository attachment alone does not guarantee native installation or permissions in every tool.

The product-delivery additions selectively consolidate nine upstream PM skills into one new requirement workflow plus optional story-delivery and acceptance-coverage references. See [selection and refinement](docs/product-skills-selection.md).

## Review contract

Reviews keep `Standards` and `Spec` independent and report `Repository-rule coverage` separately. Every Blocker includes user impact, how to reproduce, expected/result, and reproduction status. Source-derived reasoning, supplied execution evidence, and the reviewer's own execution must stay distinct.

The FE reviewer checks styling regressions in affected layouts, breakpoints, themes, states, shared styles, visibility, and focus. Severity follows supported user impact; a valid dynamic binding alone is not a defect.

## Validate and evaluate

Run with Python 3.9 or later:

```sh
python3 scripts/validate.py
```

The dependency-free validator checks the restricted frontmatter subset used here, bundled Markdown references, file boundaries, and obvious machine/tenant/credential markers. It is not a general YAML parser or a behavioral certification.

[Evaluation notes](EVALUATION.md) distinguish format validation, focused output checks, and remaining gaps. [Reviewer regression cases](evals/review-regressions.json) include expected outcomes; [captured results](evals/results/reviewer/grading.json) retain evidence for the checked assertions. Repeat cases in fresh contexts when measuring reliability.

## Design notes

Use existing owners and contracts, keep changes scoped, and preserve read-only/branch/commit boundaries. Treat unavailable tools as limits rather than inventing successful results. Publication, external messages, Jira writes, and deployment require the corresponding user request or existing authorization.

Project-context handling, reliable autonomy, and meaning-preserving prose guidance selectively adapt [Renata's Protocol](https://github.com/robyrenata/renata-agent-override/blob/1349a540a0e19c9354b58e6b8152a31b9925e3cc/renata-protocol.md). The frontend implementation and review workflows are adapted for Thomas's work. See [third-party notices](THIRD_PARTY_NOTICES.md) and [upstream provenance](upstream-provenance.json).

## Licensing

The upstream MIT notice is retained for the Renata adaptations. The three Product Manager Skills adaptations listed in [product provenance](product-skills-provenance.json) are licensed CC BY-NC-SA 4.0, with attribution and the [full license](LICENSES/CC-BY-NC-SA-4.0.txt) retained. The upstream author explicitly permits day-job use; see [selection and licensing scope](docs/product-skills-selection.md#distribution-and-use). No additional distribution license has been assigned here to unrelated original package content.

