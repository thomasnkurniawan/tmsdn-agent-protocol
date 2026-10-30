---
name: product-requirements
description: "Use when drafting or reviewing a PRD, assessing a product request, or clarifying ambiguous requirements before delivery planning. For live staging acceptance use the available product-check workflow."
---

# Product requirements

Turn a request into an evidence-backed product contract that frontend engineering can assess. Separate what was requested, why it matters, and what would demonstrate success.

## Establish the evidence

Read the supplied PRD, ticket, messages, mockups, or notes. Preserve requirement IDs, quotations, constraints, and source locations. Distinguish approved requirements from suggestions, conflicting sources, assumptions, and unknowns. If approval or source precedence is unclear, surface the conflict rather than selecting a business rule.

Use supplied evidence only when the request limits scope. Otherwise inspect available owning sources before asking for missing information. Draft useful unaffected portions while unresolved product decisions remain explicit.

## Choose the requested artifact

| Request | Useful result |
| --- | --- |
| Assess a feature request | Intended user and outcome, evidence, scope, consequential gaps, and recommendation |
| Draft or refine a PRD | Problem, users, scope/exclusions, behavior, acceptance criteria, dependencies, and open decisions |
| Review an existing PRD | Assessment plus source-linked contradictions, missing decisions, impact, and proposed corrections |

Keep a brief request brief. Preserve an explicitly requested template or named command format. Full workshops, market sizing, strategic analysis, and new research are optional work only when they serve the request.

## Define the contract

- Identify who benefits, what they need to accomplish, the current obstacle, and supporting evidence. Label inferred motives and unvalidated product outcomes.
- Separate required deliverables from success criteria. An export button is a deliverable; enabling an authorized user to obtain the agreed records is an observable outcome. Propose measurements when useful, with missing baselines or targets explicit.
- Describe the end-to-end journey and the smallest useful scope. Preserve mandatory access, privacy, safety, and release requirements in every proposed slice.
- Make behavior testable: role and preconditions → action → observable result. Given/When/Then is useful, but one action can have several related expected results; their number alone does not justify splitting a story.
- For affected frontend behavior, resolve relevant permissions, data boundaries, payload/value formats, state transitions, error/retry behavior, navigation, localization, and Web/MFE/native differences. Select checks from the actual change.
- Connect material requirements to acceptance criteria and verification. A compact table can use `Requirement/source | Role and behavior | Acceptance | Gap`. Preserve source IDs; label newly assigned IDs as local references. Mark proposed criteria as proposals rather than silently expanding approved scope.

## Review and hand off

Lead with whether the requirements support the requested next step, and why. For each consequential gap, give its source, user/delivery impact, needed decision, and decision owner only when known. Separate blockers to implementation, testing, or release from non-blocking improvements.

Do not infer runtime success from a mockup, code diff, or complete PRD. Requirement assessment is separate from executed QA, Product Check, and merge readiness.

For a delivery plan, hand the contract to [Jira planning](../jira-planning-framework/SKILL.md). For proposed QA cases, use [primary test](../jublia-primary-test/SKILL.md). These handoffs do not authorize code, Jira, messages, publication, or deployment.

## Attribution

Adapted and substantially condensed from Dean Peters's Product Manager Skills: problem-statement, incoming-request-advisor, prd-development, and epic-hypothesis, at revision [cfcb697](https://github.com/deanpeters/Product-Manager-Skills/tree/cfcb697f14b8891d8b3ec43c16c3547df3e70e13/skills). Changes add frontend contracts, evidence boundaries, and selective handoffs; remove fixed workshops and speculative stakeholder readings. This file is licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), without warranty or implied endorsement.
