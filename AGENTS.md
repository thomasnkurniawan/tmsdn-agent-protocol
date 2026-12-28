# Skill routing

This package provides workflows, not permission to execute unrelated actions. Follow the host's instruction hierarchy and the user's requested scope.

Read `README.md` to choose one primary workflow, then read that skill's `SKILL.md` and the references it needs. Keep supporting workflows selective. `final-review` composes the reviewer and relevant UX checks into one report. Do not load the whole library or require a plugin framework before answering.

For short-form content brainstorming, story scripts, and narrative retention, use `skills/short-form-storytelling/SKILL.md`. For finished vertical videos, use `skills/remotion-infographic/SKILL.md` for production and verification; narrative briefs use the storytelling workflow first. Respect brainstorm-only and preview-only requests.

For product request assessment or PRD drafting/review before delivery, use `skills/product-requirements/SKILL.md`. Keep explicit command formats when requested. Live staging acceptance uses the host's available Product Check workflow; requirement review alone cannot establish product readiness.

For a request to implement a feature, fix a bug, or refactor code, route to `skills/engineering-standards/SKILL.md`; it includes the implementation workflow. Use `skills/thomas-working-protocol/SKILL.md` for Thomas's collaboration preferences and unslop writing. Review-only requests remain read-only and use the review workflow; wording-only requests preserve technical meaning and literal code.

Preserve read-only, no-branch-change, no-commit, and stop instructions. Reuse explicit authorization already given. Treat unavailable tools as capability limits; do not invent results or automatically connect services, publish content, write Jira, or change the clipboard.

Installing or attaching the package does not automatically authorize external writes. Use repository instructions and actual platform versions before general conventions. Keep source inspection, tests, build, CI, browser, and device evidence separate.

