---
name: jira-planning-framework
description: "Turn Jira issues or supplied ticket evidence into scoped delivery plans with dependencies, testing, risks, estimates, and sequencing."
---

# Jira delivery planning

Use a connected Jira reader or supplied issue evidence; no named helper skill is required. Read requirements, acceptance criteria, relevant comments, dependencies, and release context when available. Preserve exact custom-field labels and JQL clauses. Distinguish current status from historical activity and complete query pagination before reporting totals.

Build a plan around:

1. **Outcome and scope:** user problem, beneficiary, acceptance criteria, explicit exclusions, and a useful first delivery.
2. **Impact and contracts:** modules, screens, shared consumers, API/router data, configuration, Web/MFE/native differences, and unknowns requiring a probe.
3. **Dependencies:** owner, required input, current evidence, and whether each dependency blocks implementation, testing, or release.
4. **Verification:** meaningful unit/integration checks, UI states, accessibility, regression paths, and required browser/device evidence. Address these during design and implementation, not only as final polish.
5. **Delivery risk:** concrete failure modes, user/data impact, rollout controls, rollback constraints, and coordination needs.
6. **Sequence and estimate:** dependency order, early uncertainty reduction, validation and release work. Give ranges with stated assumptions and separate effort from elapsed waiting time. Do not multiply arbitrary uncertainty factors or turn file counts into estimates.

For epics, story splitting, MVPs, or prioritization, read [deliverable stories and prioritization](references/story-delivery.md). Keep the existing output concise for small tickets.

Return a concise plan scaled to the work, with unresolved questions that can change scope, order, or estimate. If evidence cannot support a rating, owner, or date, mark it unknown. Planning does not authorize Jira writes, code changes, scheduling, or external messages.

