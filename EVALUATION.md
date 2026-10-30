# Evaluation notes

## Current checks

- The original ten manifests meet the checked Agent Skills naming, YAML/frontmatter, description, and reference requirements. A full safe YAML parser was used in addition to this repository's restricted-subset validator.
- Eight focused reviewer/final-review cases produced the expected decisions and required reporting fields, checked through 40 evidence-backed assertions.
- The cases cover a proven correctness defect without repository rules, scoped source-level correctness, missing spec/source/device evidence, a mobile CSS regression, a valid dynamic binding, and supplied CI failure attribution.
- The supplied-CI case was rerun after clarifying who executed the evidence and which environment details were unknown.

The [case data](evals/review-regressions.json), [output artifacts](evals/results/reviewer/axis-proven-bug.md), and [grading records](evals/results/reviewer/grading.json) make these checks inspectable. The runner was given prompt-only inputs, not expected answers. The root evaluator graded the outputs; grading was not blind or independent.

## Product-delivery additions (2026-10-30)

One requirement workflow and two optional references consolidate nine upstream PM skills. The current package contains eleven skill entrypoints. [Selection notes](docs/product-skills-selection.md) and [provenance](product-skills-provenance.json) identify scope, changes, and licensing.

Three baseline and three fresh-context forward application checks were inspected for requirement conflicts, delivery slicing, mandatory controls, evidence/estimate limits, and QA coverage. A small-ticket counter-case stayed concise; four direct routing questions chose the intended workflow. [Captured decision excerpts and checked assertions](evals/results/product-workflows.md) retain the evidence and limits.

Baseline answers already satisfied the main outcomes. These checks support the usability of explicit guidance; they do not show a measured quality improvement. Agents were told which skill to load, so direct routing responses do not establish automatic discovery. No repeated trials, live integrations, browser/device tests, or production checks were performed.

## Limits

The eight initial cases share one agent context, with a targeted follow-up on the CI case. They use synthetic supplied evidence, not real application, browser, device, compiler, or Jira execution. Source-derived reproduction is explicitly labeled, and a proposed test is not an executed result.

Automatic trigger precision/recall, independent repeated trials, controlled previous-version/no-skill comparison, and token/latency measurements remain unverified. Existing global instructions can supply some of the behavior being tested. These results therefore do not isolate each skill's causal benefit or establish population reliability. Format validation is not an official certification or a guarantee for every future output.

The remaining workflows have format/source review and initial task coverage, not complete end-to-end validation across every host or integration.

## Repeat an evaluation

1. Snapshot the skill and record its revision/hash.
2. Choose realistic prompts and nearby negative cases; define observable expected outcomes.
3. Run each case in a fresh permitted environment and capture outputs and actual actions. Use a previous version or controlled no-skill baseline when comparing benefit.
4. Use deterministic checks for mechanical properties and evidence-backed review for semantic quality. Keep unavailable checks marked unverified.
5. Repeat enough trials to assess variability and record cost/timing only when measured. Do not relabel source reasoning or supplied logs as independent runtime execution.

This method follows [Agent Skills evaluation guidance](https://agentskills.io/skill-creation/evaluating-skills) and [OpenAI's skill-evaluation guide](https://developers.openai.com/blog/eval-skills).

