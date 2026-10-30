# Acceptance coverage

Use for a PRD, epic, multi-role journey, or test draft with disputed or incomplete requirements.

## Preserve the expected contract

Map each in-scope requirement to proposed cases. Preserve supplied requirement IDs and source locations. Put the requirement ID or concise source reference inside `Case`, keeping the canonical table columns unchanged. A short coverage note can list `Requirement | Case(s) | Gap` when it helps; one simple case does not need a second table.

Write cases as concrete preconditions and an action, with observable expected results. Given/When/Then is optional notation. One action may produce several related effects; do not split solely because there are several assertions.

The PRD or approved behavior defines expected outcomes. A diff identifies changed paths and regression risks; its current implementation does not prove the requirement is correct or satisfied. Clearly label inferred or proposed additional behavior.

## Handle gaps without fabricating a pass condition

For each applicable requirement, identify proposed coverage or explain the gap: conflicting expected behavior, missing contract, unavailable fixture/environment, or an out-of-scope surface. Keep unknown requirements visible even when no valid executable case can yet be written. State the decision/input needed; do not fabricate a value to complete the table.

Separate partial checks that can already be specified from blocked assertions. For example, UTF-8 encoding can be checked while the choice between active-page and all-filtered-record exports remains unresolved. Do not choose either interpretation as the expected record count.

## Follow the journey

Cover meaningful transitions and role/platform boundaries: entry, action, completion, interruption/cancel, recovery, and resulting persisted or shared state. Select only paths justified by the change or supported risk. Keep mandatory authorization and data-scope rules in the first deliverable.

Keep `Result`, `Status`, and `Screenshot` blank when producing scenarios. A requirement-to-case mapping demonstrates planned coverage, not execution, product acceptance, or release readiness.

## Attribution

Adapted and condensed from Dean Peters's [Product Manager Skills](https://github.com/deanpeters/Product-Manager-Skills/tree/cfcb697f14b8891d8b3ec43c16c3547df3e70e13/skills): user-story, user-story-mapping, and prd-development. Changes preserve the existing primary-test schema, distinguish ambiguous assertions from partial coverage, and avoid forcing one expected effect per story. This file is licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), without warranty or implied endorsement.
