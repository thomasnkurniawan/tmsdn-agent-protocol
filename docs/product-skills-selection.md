# Product skill selection

Source: Dean Peters's [Product Manager Skills](https://github.com/deanpeters/Product-Manager-Skills/tree/cfcb697f14b8891d8b3ec43c16c3547df3e70e13), reviewed on 2026-10-30.

Select for Thomas's frontend product delivery: requirement assessment, Web/MFE/native contracts, Jira sequencing, and QA preparation. Nine upstream skills are consolidated into one new workflow and two optional references for existing workflows. This avoids installing the upstream dependency tree or competing copies of current Jira and primary-test skills.

| Upstream skill | Destination | Useful contribution |
| --- | --- | --- |
| problem-statement | product-requirements | User, obstacle, outcome, evidence |
| incoming-request-advisor | product-requirements | Literal request versus intended outcome; inferred intent stays explicit |
| prd-development | product-requirements; acceptance coverage | Coherent scope, criteria, unknowns, and requirement coverage |
| epic-hypothesis | product-requirements | Product outcome remains a hypothesis until validated |
| user-story | story delivery; acceptance coverage | Role, action, user outcome, observable criteria |
| user-story-splitting | story delivery | Candidate boundaries for smaller deliverables |
| epic-breakdown-advisor | story delivery | Complete useful slices and uncertainty reduction |
| user-story-mapping | story delivery; acceptance coverage | End-to-end journey and release/coverage gaps |
| prioritization-advisor | story delivery | Prioritization appropriate to available evidence |

## Refinements

- Keep existing skill names, primary-test table columns, Jira authorization boundaries, and one-primary-workflow routing.
- Add one discoverable requirement workflow; preserve explicitly requested OpenCode command formats. Live staging acceptance still belongs to the available Product Check workflow.
- Put advanced story and QA guidance behind conditional references rather than loading it for every task.
- Remove fixed workshop durations, mandatory question sequences, automatic closing menus, speculative stakeholder motives, and arbitrary story-size thresholds.
- Permit multiple related acceptance effects and explicit technical enabling tasks. Record real dependencies instead of claiming all stories ship independently.
- Preserve required privacy, access, correctness, accessibility, and performance contracts when reducing scope.
- Use qualitative priority when numerical inputs are absent. Never manufacture metrics, estimates, dates, owners, acceptance rules, or executed results.

Marketing, pricing, acquisition, market intelligence, finance, and executive-career skills are omitted because they are not the requested daily frontend delivery focus. Generic investigation, context engineering, authoring, and orchestration additions would overlap existing tools and workflows.

## Distribution and use

The upstream [license](https://github.com/deanpeters/Product-Manager-Skills/blob/cfcb697f14b8891d8b3ec43c16c3547df3e70e13/LICENSE) is CC BY-NC-SA 4.0. Its [README clarification](https://github.com/deanpeters/Product-Manager-Skills/blob/cfcb697f14b8891d8b3ec43c16c3547df3e70e13/README.md#license) explicitly permits day-job/team/agent use at for-profit companies and asks that remixes retain credit and the same license; selling/repackaging the skills requires written permission.

The three adapted files identify their author, revision, changes, license, and warranty/endorsement limits. [Provenance](../product-skills-provenance.json) lists the exact scope and source blob SHAs. The full [license text](../LICENSES/CC-BY-NC-SA-4.0.txt) is retained. Unrelated original package content is not relicensed.

## Evaluation limits

Fresh-context application checks and source/diff review are recorded in [evaluation notes](../EVALUATION.md). Baseline agents already handled the main cases well. The refinement makes the workflow and traceability explicit; these checks do not establish a measured improvement, trigger reliability, or production behavior.
