---
name: jublia-issue-analysis
description: "Analyze Jublia incidents, reported regressions, or issue patterns using Jira, repository, and runtime evidence; distinguish confirmed causes from hypotheses."
---

# Issue and incident analysis

Infer the requested incident or dataset scope from the conversation. Ask only when missing project, period, or filter would materially change a broad query. Preserve exact Jira field labels and JQL; inspect current field metadata rather than hardcoding custom-field IDs or tenant URLs.

## Single incident

Capture symptom, impact, environment, and time. Separate reported facts from observations. Trace evidence → smallest reproduction → competing explanations → discriminating observation → supported cause. If the original symptom has not been reproduced or otherwise demonstrated, state the limit rather than declaring a theory proven.

For an authorized fix, change the verified owner and validate the original failure plus relevant regressions. For analysis-only or read-only work, deliver the proposed fix and verification plan without code, test-file, environment, or external mutations. Do not instrument outside that boundary.

## Pattern analysis

Query scoped metadata first; fetch comments, closure evidence, linked fixes, and relevant parents for the incidents needed to support the conclusion. Follow pagination and deduplicate issue keys. State dataset bounds, analyzed counts, missing closure evidence, and current-vs-historical status. A parent link alone does not prove causation. Do not claim SLA or resolution metrics without field definitions and usable timestamps.

## Report

Use `Confirmed evidence`, `Hypotheses`, `Root cause`, `Fix/status`, and `Prevention` where relevant. Keep unsupported fields unknown. Cite Jira issues using the actual returned or supplied URLs and source code/logs by their evidence location. Protect credentials and personal data in output.

Recommend a specific next action only when it follows from findings. Do not require an additional option menu or expanded investigation after every answer. Creating a closure document, modifying Jira, and sending messages are separate actions that need the user's request or existing authorization.
