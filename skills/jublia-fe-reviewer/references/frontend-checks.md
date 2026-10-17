# Frontend checks by changed behavior

Read only applicable sections. Use APIs available in the pinned framework version and repository patterns.

## Contracts and security

Check valid falsy values, null/missing inputs, parsing and coercion, runtime data validation, shared references, and final writes. Inspect authorization assumptions, unsafe HTML/URL rendering, redirects, credential exposure, and trust across iframe/custom-element boundaries.

## Async, state, and performance

Trace cancellation, teardown, retries, duplicate submissions, stale requests, loading resets, and error recovery. Check shared mutable services across event scope and multiple instances. Inspect expensive hot paths, repeated network work, unbounded lists, stable item identity, and changed bundle/asset costs where relevant.

## Angular and MFE

Check input/output and lifecycle contracts, observable/signal ownership, supported change-detection patterns, route/query persistence, forms, and template guards versus final actions. Angular Elements may receive JSON strings; inspect the actual host contract and normalization owner. Root-provided mutable services require evidence of instance/event isolation before claiming it.

## Vue

Check prop ownership, ref/reactive destructuring, computed dependencies, watcher lifetime, emit contracts, stale async effects, and component/composable state scope. Evaluate patterns in the repository's Vue version.

## Ionic and Capacitor

Check retained page instances and Ionic navigation lifecycle, resume/background behavior, plugin/platform compatibility, permissions, offline persistence/sync payloads, deep links, keyboard/safe-area changes, and native project/config consistency. Source and web tests cannot establish successful iOS/Android behavior or remote build success.

## Templates, styles, and release

Trace conditional rendering, keyboard/focus behavior, semantic labels, shared styling and tokens, localization/overflow, themes, and target viewport changes. Dynamic style bindings may be necessary; require demonstrated impact or a documented repo violation before a finding. Inspect lockfiles/native/generated files when dependency or release compatibility depends on them. Check changelog/version requirements only where the repository uses them.

## Styling regression

For affected UI, compare the reviewed change with the base behavior or supplied before/after evidence:

- **Shared styles and scope:** changed selector reach, specificity, encapsulation, global overrides, shared components, and affected consumers. Check regressions from bypassed existing tokens/styles when supported by actual rules or impact.
- **Layout and content:** overflow, clipping, wrapping, spacing, typography, long/localized text, and agreed mobile/tablet/desktop layouts. Inspect the changed breakpoints and constraints instead of inventing a viewport requirement.
- **Themes and states:** supported light/dark themes and affected loading, empty, error, selected, disabled, hover, and focus states; confirm the actual token/state contract.
- **Interaction and visibility:** keyboard focus, control visibility/reachability, overlays/stacking, readable contrast, and native safe areas when the change affects them.

Identify the changed rule, supported viewport/theme/state, affected surface, and concrete user-visible consequence. Use the normal Blocker/Warning/Suggestion evidence rules; severity follows impact rather than cosmetic preference. A functioning dynamic binding, hardcoded value, or one-off class alone does not prove a regression.

Label source-only layout reasoning as source-derived and visual/browser/device results as unverified unless actually exercised. Request the smallest missing screenshot or runtime check when it would settle a material uncertainty; do not invent rendered outcomes or add a checklist finding for every untested state. Blocker styling findings also require the shared reproduction, user-impact, and execution-status fields.
