---
name: engineering-standards
description: "Apply when implementing features, fixing bugs, refactoring, or reviewing frontend code across Angular, Ionic, Capacitor, and Vue. Guide scoped implementation and engineering decisions using the repository's actual standards."
---

# Frontend engineering standards

Use applicable repository instructions, lint/type rules, supported framework versions, and established patterns before general advice. Treat this document as decision guidance, not a universal source of blockers.

## Implementation workflow

Use this flow when the user requests a code change. Scale the depth to the change; routine work does not need a separate planning or approval ceremony.

1. **Load context.** Locate the repository and read applicable instruction files from its root through the target directory, plus the current host's native instruction document when supported. Inspect relevant README sections, manifests, existing commands, and nearby code. Use the host's instruction precedence. If a required instruction cannot be read, pause affected edits and report the specific limit; continue independent work that does not rely on it. Avoid indiscriminate scans of secret-bearing files, dependencies, and build output; inspect such files only when necessary for the task, and never reproduce secret values.
2. **Trace before choosing.** Follow the real owner, callers, current state, API/router values, and final write. Search for an existing helper or established flow before adding one. Revalidate an earlier plan against current source and signatures; adjust stale assumptions before dependent edits. Explain material changes to expected behavior or scope.
3. **Make the narrow change.** Implement the behavior the user asked for through the existing owner. Include error and edge handling justified by actual contracts and plausible supported paths. Challenge speculative fallback chains, duplicate helpers, and future abstractions with concrete cost/benefit; if explicitly required, clarify only consequential unresolved behavior and respect the user's final scope decision. Preserve unrelated changes and branch/commit boundaries.
4. **Verify behavior.** Choose the smallest meaningful check that can detect the changed behavior. For a bug, reproduce the symptom before the fix when feasible and confirm it afterward. Check relevant regressions, typing, lint, and build according to the change and repository requirements. If a runner fails because its environment is unavailable, classify that limit, try a relevant available alternative, and do not repeat unchanged failing attempts. Stop dependent execution when no new evidence or viable route remains; continue independent authorized work and disclose what is unverified.
5. **Inspect the result.** Review the final diff against the requested behavior, current contracts, accidental scope expansion, and applicable rules. Remove abandoned changes and unnecessary commentary. A separate full PR review/report is only needed when requested or materially warranted.
6. **Deliver evidence.** State what changed, why, checks actually run and their results, and material limits. Prefer focused diffs or file links over dumping whole files. Add a next action only for unfinished work, a blocker, or a useful follow-up. Commit, push, merge, and deploy only within the user's corresponding authorization.

## Engineering decisions

- **Ownership:** keep state and behavior with their actual owner. Trace shared consumers before changing a service, MFE contract, component input, or routing payload. Reuse established handoffs.
- **Boundaries:** keep responsibilities understandable and dependency direction clear. Extract when it reduces demonstrated duplication or complexity; no minimum consumer count or file-line threshold proves a refactor necessary.
- **Naming and layout:** follow the surrounding repository. Prefer names that convey domain and action. Do not impose naming suffixes, folder moves, or aliases solely to satisfy a global preference.
- **State:** distinguish local UI, shared, server, and derived state. Expose intentional mutation APIs and readonly views when appropriate. Check stale requests, event scope, multiple instances, and retained mutable references.
- **Types and input:** preserve public contracts and validate untrusted runtime data. Avoid assertions that conceal a reachable mismatch; TypeScript alone does not validate external values.
- **Async and errors:** own subscriptions, listeners, timers, and cancellation. Handle errors at the layer that can recover or communicate them; avoid swallowing failures or duplicate handling/logging across every layer.
- **UI:** address relevant loading, empty, error, ready, and recovery states. Use shared styles/tokens where established. Dynamic framework style bindings are not inherently defects; evaluate actual consistency, accessibility, and layout impact.
- **Performance:** prioritize demonstrated hot paths, request duplication, unbounded work, and asset cost. Do not require framework migrations or abstractions without task-relevant benefit.
- **Verification:** choose tests that detect observable behavior and actual regressions. Keep source inspection, execution, CI, browser, and device evidence separate.
- **Comments and abstractions:** use domain names and direct code. Add comments for a non-obvious reason, invariant, or external constraint; omit comments that only narrate the statement. Explain what makes a design simpler or safer instead of using seniority as a substitute for evidence.

In reviews, classify documented rule violations and material behavioral risks separately from optional suggestions. In implementation, keep changes within the requested scope; guidance alone does not authorize unrelated cleanup.
