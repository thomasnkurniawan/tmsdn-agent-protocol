---
name: jublia-pr-description
description: "Draft or update a PR or merge-request title and description from commits, diffs, or supplied change evidence."
---

# PR description

Produce a reviewer-ready draft from the final change and available evidence.

- Use the supplied diff or fact packet when that is the requested scope. Otherwise resolve the requested review/base refs, inspect repository instructions, the pinned diff, related commits, and the repository PR template. Do not switch branches. Use the remote default only when the user did not supply a base and the repository identifies it; ask if materially ambiguous.
- Lead with the concrete problem and resulting behavior. Preserve exact contracts, identifiers, and scope. Describe the final implementation; omit abandoned approaches and conversational history.
- Prefer the repository template. Otherwise use [the compact template](references/pr-template.md). Keep unknown release dates, issue roles, measurements, risk ratings, and test-card links unknown. Do not infer `HOTFIX`, `Feature`, major-release status, or issue-closing semantics from an unrelated ticket key or plain fact.
- Reuse established test evidence. Separate checks run from proposed tests and from browser/device/CI limits. A proposed test is not a result.
- Scale length to complexity. Do not duplicate the same change under multiple generic categories just to fill a template.

Return the title and copyable description inline. Clipboard writes, PR creation/update, commits, and publication require the corresponding user request or existing authorization; drafting alone does not imply those actions. If publishing is authorized, use the available provider tool or CLI, preserve literal body formatting, verify the resulting URL/content, and report failures accurately.
