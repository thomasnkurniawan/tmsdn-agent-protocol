---
name: jublia-primary-test
description: "Generate frontend QA scenarios or a primary-test card from a PR, diff, requirements, or supplied evidence; publish to Jira only when requested."
---

# Primary test

Generate observable scenarios for changed frontend behavior, using the detected stack rather than assuming Angular from a folder name.

## Draft

Use supplied requirements/diffs when provided; do not access a repository outside that scope. Otherwise identify the requested comparison, pin commits, and inspect the diff and relevant behavior without switching branches. Reuse an existing PR summary and verified risk context. Missing optional PR prose must not block a draft.

Cover the changed happy path, the reported regression, meaningful edge/failure states, and affected responsive or native behavior. Include preconditions and actions in `Case` and observable results in `Expected`. Preserve exact value contracts. Do not prescribe a test environment, fixture, or business rule without evidence.

For multiple acceptance criteria, role/platform journeys, or ambiguous expected behavior, read [acceptance coverage](references/acceptance-coverage.md). Keep simple cases concise.

Use [the primary-test template](references/template.md). The canonical columns are `Case | Expected | Result | Status | Screenshot`; leave execution fields blank. Use `Unknown` for unsupported risk or complexity ratings. Proposed cases are not executed tests.

## Delivery

- Inline is the default. An output-here-only request ends after the inline artifact.
- For an authorized existing-issue update, resolve the supplied key/URL and read its current description. Preserve existing content and append or update the requested section without duplication. Check the specific read/update capabilities needed; a create tool or user-info tool is not required for this route.
- For an authorized new card, resolve project, available issue type, and any required fields. Do not hardcode project or assignee. Ask only for unresolved mandatory fields.
- Use the current connector or CLI; tool method names are host-specific. If a needed capability is unavailable, provide the draft and state exactly what could not be written. Do not call partial connectivity disconnected or claim a push succeeded.
- Read back the issue after writing when supported and report its verified link and outcome. If readback is unavailable, distinguish accepted write from content verification.
- Copy to clipboard only when requested and supported; report clipboard success only after the operation succeeds.

Generating cases alone does not authorize creating a card or changing a Jira description. Reuse authorization and destination already supplied; do not ask again for known values.

