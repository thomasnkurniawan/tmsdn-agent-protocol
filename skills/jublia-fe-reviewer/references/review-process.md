# Review process

## Scope and snapshot

Use the user's mode: PR/branch, requested working changes, named files, snippet, or supplied evidence. Snippet/evidence-only work stays within the supplied material; no repository or command access is implied. Do not require branch, author, or work-type labels for a supplied packet.

For repository review, inspect status and applicable instructions. Resolve the requested target and base from user input, PR metadata, or the known remote default. Do not assume develop exists. Pin full review/base/merge-base commits and use them for later source, diff, and caller inspection. If the comparison base is ambiguous, ask rather than silently choosing.

Fetch only when needed and allowed by the task. If remote access fails but pinned local evidence suffices, continue and label sync unverified. If the target cannot be resolved, report that specific blocker. Preserve dirty worktrees and unrelated changes; do not checkout, pull, reset, stash, clean, commit, or edit reviewed code. Use an isolated snapshot for authorized executable checks when needed and supported; creating one must respect explicit no-write constraints.

Inventory the full authorized diff, including exclusions and context-only files. For large diffs, review internally in batches and retain coverage state. Ask about scope only when real resource/context limits prevent completing it; previous full-review authorization must not trigger another size-only permission gate.

## Finding evidence

Read changed behavior at the pinned revision and compare the base. Trace direct callers, contracts, guards, final writes, relevant configuration, and tests. Do not infer reachability or architecture from generic patterns. For each candidate establish: changed behavior, supported execution path, concrete impact, and a distinct cause. Keep uncertainty visible; an unsupported suspicion belongs in limits or a follow-up check.

Group symptoms sharing one cause and fix. Attach a missing regression test to its behavior finding; use a separate Testing warning only when the coverage gap itself is material. Apply repository rules and actual requirements; avoid treating every style preference or pattern as a defect.

Run proportionate relevant checks within authorization and environment constraints. Inspect project commands and CI definitions before claiming their status. Do not require every CI job for every diff. Separate tests inspected, coverage, commands/results, CI, and browser/device evidence. Test runner or sandbox failure is an execution limit unless source evidence proves an application defect. Report relevant known failures even when pre-existing.

## Severity and decision

- **Blocker (B1…):** supported path proves broken behavior, security/data risk, or a required build/test contract failure.
- **Warning (W1…):** material credible risk or coverage/release concern without a proven blocker.
- **Suggestion (S1…):** optional improvement.

Sort by severity, path, and line; assign stable IDs afterward. A blocker means `Request changes`; a material warning or release-critical verification gap means `Needs attention`; otherwise use `Ready to merge` for the reviewed scope only. Unknown behavior is not automatically defective and zero findings is not proof of release readiness.

## Review axes and evidence coverage

Keep these judgments independent, with a short evidence-backed reason:

- **Standards:** correctness, security, engineering quality, and compliance with the repository rules available for the reviewed scope. A proven correctness defect belongs here even when repository rules were not supplied.
- **Spec:** fidelity to the stated requirements, acceptance criteria, or supported public contract. Do not invent requirements to fill an absent spec.

For each axis, use `Fail` for a proven material violation, `Needs attention` for a material credible concern, `Pass` only for sufficiently inspected scope with no supported violation, and `Not verified` when evidence is insufficient to judge that axis. A finding may affect either or both axes according to its evidence; do not copy one status to the other automatically. Missing requirements cannot be a Spec pass.

Report **Repository-rule coverage** separately: `Inspected` with the applicable rule sources, `Not supplied`, or `Not verified` with the access/evidence limit. This field records which rules were available, not whether the change complies. Missing repository rules alone must not erase a proven defect or prevent a scoped source-level Standards judgment. A scoped Pass does not certify uninspected repository conventions.

A release-critical verification gap may affect the overall decision without inventing a code finding. For example, a proven `limit=0` regression is Standards Fail and, when the contract explicitly requires zero rows, Spec Fail; absent repository rules remain Repository-rule coverage Not supplied. A required device flow without evidence remains Spec Not verified and can warrant Needs attention overall.

## Blocker reproduction and user impact

Every Blocker must include **User impact**, **How to reproduce**, and **Reproduction status**, in addition to the usual finding evidence and fix:

- **User impact:** name the affected user/action and the concrete consequence supported by the path. State scope limits; do not invent affected-user counts, data loss, or production incidents. For a build/release-only failure, explain the blocked delivery and mark any downstream end-user effect unverified when unknown.
- **How to reproduce:** give the smallest supported preconditions/input and numbered steps or a minimal executable example, then the expected result and observed or source-derived result. Use only known routes, controls, fixtures, and commands. Do not invent UI navigation to turn a source-only defect into a runtime story.
- **Reproduction status:** distinguish `Executed` with who ran it and the known environment/result, `Source-derived — not executed`, or `Execution blocked` with the reason. Attribute supplied CI/user execution explicitly and mark unknown environment details; never present it as the reviewer's own reproduction. Source-derived steps may support a Blocker when the execution path and consequence are already proven; label the derived result accordingly. A reproduction recipe is not proof that it was run.

Do not perform out-of-scope, destructive, or live-system actions merely to reproduce a finding. If the available evidence cannot establish the path or impact, keep the uncertainty visible and apply the supported finding/severity rules instead of fabricating a Blocker.

## Single report

Use plain English unless another language/format is requested. In chat, follow the host's local-file/diff-link rules. In a copy-ready external artifact, use repository-relative POSIX paths and verified line numbers; do not expose local usernames or checkout paths.

Start `### 1. Review summary`, followed by one four-backtick Markdown block containing:

- Decision, finding counts, Standards status, Spec status, Repository-rule coverage, and next action.
- Scope: repository identity when known, pinned comparison or supplied packet, sync status, context and scope limits.
- Testing: inspected tests, coverage, exact commands/results or Not run, CI evidence or Not verified, and relevant runtime/device gaps.

Give each finding its own numbered heading (`### 2. Finding B1`) and four-backtick Markdown block: severity/type, location, Issue, Impact, Evidence, Fix, and Test. Include a small Suggested fix only when exact source supports it; otherwise state the limit. Explain each cause once. No empty severity sections, arbitrary scores, duplicate review report, or unsupported patch.

For a Blocker, use **User impact** as its Impact field and also include **How to reproduce** and **Reproduction status** as defined above. Keep a proposed regression Test separate from the reproduction recipe and its execution status.

A no-finding review contains only the summary block and explicit verification limits. Keep the report compact when the evidence is small. Before delivery check that all authorized files were covered or exclusions disclosed, findings have supported impact, both axes are independent, repository-rule coverage is separate, every Blocker has supported reproduction and user-impact details, and no success claim exceeds its evidence.
