---
name: final-review
description: "Assess frontend merge or release readiness when the user requests a final review, pre-merge review, or /final-review."
---

# Final review

Use one review process and one report. This skill adds release-readiness judgments to the frontend reviewer.

1. Read [the frontend reviewer](../jublia-fe-reviewer/SKILL.md) and its process reference. This bundled dependency must be installed alongside this skill.
2. Infer target, base, work type, and purpose from the request and available evidence. Ask only when the actual comparison target or expected behavior cannot be determined. Author identity and work-type labels are optional. Supplied diffs and evidence packets do not require branch names or repository access.
3. Apply [the frontend checklist](../frontend-review-checklist/SKILL.md) only to affected product surfaces. A code-only review must label visual, accessibility, browser, and device behavior as unverified.
4. Apply the review process's shared definitions for `Standards`, `Spec`, and separate `Repository-rule coverage`. Do not redefine these judgments here. An absent or untestable spec remains `Not verified`; missing repository rules do not erase a proven correctness defect.
5. Use the reviewer's single report format. Add Standards and Spec status and the release-critical verification gaps to its summary. Do not create duplicate severity sections or a second decision vocabulary.

A proven defect warrants `Request changes`. Material risk or a release-critical evidence gap warrants `Needs attention`. Use `Ready to merge` only for the reviewed scope when relevant evidence supports it; identify remaining noncritical checks. Do not equate zero findings with verified runtime or device readiness.

For every Blocker, follow the shared report requirements for User impact, How to reproduce, and Reproduction status. Keep source-derived reproduction distinct from executed evidence. Apply the FE reviewer's styling regression checks to affected UI surfaces without creating a separate report or severity scale.

Review requests authorize inspection and proportionate checks within the user's boundaries. They do not authorize implementation, checkout changes, commits, deployment, or publication.
