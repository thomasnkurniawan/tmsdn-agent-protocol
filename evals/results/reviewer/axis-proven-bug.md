### 1. Review summary

````markdown
Decision: Request changes
Findings: 1 Blocker, 0 Warnings, 0 Suggestions
Standards: Fail — the changed fallback discards a valid zero limit.
Spec: Fail — the explicit zero-rows contract is violated.
Repository-rule coverage: Not supplied
Next action: Preserve zero when applying the default limit.
Scope: Supplied base/change and caller only; repository and revisions unspecified; sync not verified. No repository access.
Testing: No tests supplied; zero-limit coverage missing from the evidence. Commands: Not run. CI: Not verified. Runtime/browser/device: Not verified.
````

### 2. Finding B1

````markdown
Severity/type: Blocker — correctness and public contract
Location: Supplied changed expression `const n=limit||20`; file/line not supplied.
Issue: `||` substitutes 20 for the supported value 0.
User impact: The caller requesting no rows receives A and B instead; wider UI or production impact is unverified.
Evidence: With limit=0 and items=[A,B], the base computes n=0 and returns []; the change computes n=20 and returns [A,B]. Results are source-derived.
Fix: Restore the nullish fallback.
Suggested fix: `const n=limit??20; return items.slice(0,n);`
How to reproduce:
1. Evaluate the supplied changed snippet with limit=0 and items=[A,B].
2. Compare its returned array with the stated contract.
Expected: []. Source-derived result: [A,B].
Reproduction status: Source-derived — not executed.
Test: Add a regression assertion that limit=0 returns []; retain checks for missing limits and positive limits. Not run.
````
