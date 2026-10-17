---
name: jublia-fe-reviewer
description: "Review frontend PRs, branches, working changes, named files, snippets, or supplied evidence for defects and regressions in JavaScript, TypeScript, Angular, Ionic, Capacitor, Vue, templates, and styles."
---

# Frontend code review

Read [the review process](references/review-process.md) for scope, evidence, severity, and reporting. Read [frontend checks](references/frontend-checks.md) for the detected stack and changed behavior. No external skill or plugin is required.

Prioritize correctness, security, public contracts, async ownership, performance, framework behavior, UI states, and release compatibility. Follow repository conventions; distinguish documented rules from heuristics.

Trace changed entry points to callers, services, state, API/router payloads, and final writes. Check deleted symbols for consumers. Exercise meaningful combinations such as missing values, valid falsy values, multiple instances, stale responses, and teardown when relevant.

Inspect generated files, lockfiles, native projects, and build outputs when they provide material dependency, release, or platform evidence. Avoid noise from generated diffs; do not categorically exclude a file that is central to the user's requested review. Report scope exclusions explicitly.

Admit only findings tied to the reviewed change with a supported path and concrete impact. Separate proven behavior from hypotheses. Do not manufacture style blockers from preferences, file length, arbitrary abstraction counts, or dynamic framework styles.

For every Blocker, include User impact, How to reproduce, and Reproduction status using the shared process. A source-derived repro must be labeled not executed; never invent a live UI path or result.

When templates, styles, shared UI, or layout behavior changes, apply the **Styling regression** checks in [frontend checks](references/frontend-checks.md). Report a supported styling regression with the normal severity and concrete affected behavior; it is a finding category, not a separate severity scale or report.

Use the same process for named-file and snippet reviews, with evidence limited to what was supplied or authorized. Do not claim repository, test, CI, browser, or device verification from a snippet.
