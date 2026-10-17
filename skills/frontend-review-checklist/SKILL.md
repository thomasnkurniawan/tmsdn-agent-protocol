---
name: frontend-review-checklist
description: "Check affected frontend UX states, responsive behavior, accessibility, analytics, and performance for QA or readiness reviews. Use selectively alongside code review."
---

# Frontend readiness checks

Select checks from the changed behavior and target platforms. This is a supporting checklist, not a second review process. Feed supported findings into the primary report.

| Surface | Checks that matter |
| --- | --- |
| Data and async state | Loading, success, empty, error, retry, stale response, concurrent actions, cancellation, and offline recovery when supported. Preserve the expected data/action contract. |
| Forms and actions | Validation, focus, disabled behavior, duplicate submission, useful errors, retained input, and final API/router payload. |
| Layout | Agreed viewports, overflow, zoom, long/localized text, modal reachability, themes, shared styles, and native safe areas where relevant. |
| Accessibility | Semantic controls, labels, keyboard operation, visible focus, focus return, dynamic announcements, contrast, and motion preferences. Apply the project's accessibility target; verify current normative requirements before citing compliance numbers. |
| Analytics | Only tracking required by the spec or established contract. Correct event names, timing, deduplication, properties, and privacy. Do not invent analytics requirements. |
| Performance | Repeated requests, unbounded lists, expensive hot paths, leaked listeners/subscriptions, large imports, and changed asset cost. Measure before claiming improvement. |
| Native lifecycle | Resume/background transitions, permissions, offline behavior, deep links, platform differences, and device evidence when affected. |

Label evidence `Source inspected`, `Executed`, `Not verified`, or `Not applicable`, with a brief reason where needed. Source inspection cannot establish visual, keyboard, screen-reader, or device success. Do not create regressions or work outside a read-only boundary to complete the checklist.

Avoid arbitrary delays to hide loading flicker, forced tracking on every action, blanket minimum sizing claims, or UI rules contradicted by product requirements. Escalate supported user impact rather than the mere presence of a pattern.
