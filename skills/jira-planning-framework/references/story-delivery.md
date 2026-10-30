# Deliverable stories and prioritization

Use for epics, multi-step features, proposed MVPs, or competing delivery slices. Keep a small ticket's existing plan concise.

## Find useful slices

Map the affected user's journey from entry through the desired result. Identify the first complete outcome, required rules, and later variations. Candidate boundaries include operations, roles/rules, data formats, integrations, and simple/complex behavior; choose what matches the work rather than walking a fixed questionnaire.

A slice needs an observable result and acceptance criteria. UI, API, configuration, and validation can be subtasks within it. Infrastructure or contract discovery can be explicit enabling tasks; do not invent a user persona to disguise them as finished product value. Record actual dependencies rather than promising every story can ship independently.

Keep required authorization, privacy, correctness, accessibility targets, and performance contracts in every releasable slice. A smaller scope must still meet its applicable release requirements. Defer optional enhancements only with their impact and scope decision explicit.

For each material slice, capture `Outcome | Acceptance | Dependencies | Verification | Release boundary`. Prefer existing ticket IDs; mark draft identifiers as local. Check that deferred and retained slices account for the original requirements, including cross-platform behavior and any intentionally changed scope.

## Prioritize with available evidence

Use user impact, deadline constraints, dependency order, risk reduction, and effort evidence. If quantitative prioritization is requested, use the team's existing model when appropriate; compute scores only when required inputs and units are supported. With missing reach, impact, confidence, or effort, use qualitative ordering and list the missing inputs.

When uncertainty prevents a useful estimate or split, propose a bounded probe with a question, expected evidence, and stopping condition. Separate proposed research from completed validation and from shippable implementation. Agree the time box from context; do not impose standard day counts.

## Example

For an exhibitor bookmark/Locate epic, one bookmark slice may cover a single supported platform through persisted state and recovery. Locate can be another complete slice if its floorplan and access dependencies permit. A mock UI demo is an intermediate artifact. It does not establish persistence, vendor integration, or cross-platform delivery.

## Attribution

Adapted and condensed from Dean Peters's [Product Manager Skills](https://github.com/deanpeters/Product-Manager-Skills/tree/cfcb697f14b8891d8b3ec43c16c3547df3e70e13/skills): user-story, user-story-splitting, epic-breakdown-advisor, user-story-mapping, and prioritization-advisor. Changes replace fixed pattern order, arbitrary story sizes, and blanket independence with evidence-based delivery boundaries; preserve required controls and allow explicit enabling tasks. This file is licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), without warranty or implied endorsement.
