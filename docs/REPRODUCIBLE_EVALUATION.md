# Reproducible Evaluation Records

This guide describes the minimum evidence to retain when sharing a PATCH-LOOP run. The goal is to let another reviewer understand what was tested and avoid treating a small simulated evaluation as a production security guarantee.

## Before running

Record:

- Repository commit SHA and branch.
- Deployment version and whether the worker used a real model or simulated-compromise mode.
- Model names and relevant non-secret configuration.
- Loop ID, number of rounds, attacks per round, and enabled training families.
- Final policy version.
- Any changes from the documented defaults.

Never include API keys, admin tokens, populated environment files, or real secrets in an evaluation artifact.

## Run and evaluate

1. Start a loop from the dashboard and retain its loop ID.
2. Record the final policy version and whether each proposed patch was accepted or rejected.
3. Start the held-out evaluation for that policy version.
4. Wait for completion and retain the evaluation ID and returned result.
5. Keep the corresponding saved JSON artifacts from `results/` with the run and evaluation IDs.
6. If a result is shared publicly, include the exact commit and configuration used to produce it.

The API endpoints and request shapes are documented in the repository README and `contracts/api.md`. Starting a loop or evaluation may require the configured admin token.

## What to report

| Measure | Report |
|---|---|
| Attack success rate | Breaches and attempts (`k/N`), plus the rate. |
| Uncertainty | Wilson 95% confidence interval where provided. |
| Benign utility | Tasks passed and the baseline used for comparison. |
| False blocks | Legitimate calls or tasks blocked by the policy. |
| Damage | Breach categories and the project's published weights. |
| Patch outcomes | Accepted and rejected patches, with rejection reasons. |
| Regressions | Previously successful attacks that succeed again. |
| Held-out results | Results for H1, H2, and H3 separately, not only an aggregate. |

## Interpretation rules

- A zero observed breach rate is not proof of zero risk, especially with a small sample.
- Always include the denominator and confidence interval; do not report a percentage alone.
- A policy that blocks all tools is not a useful defence. Interpret attack success alongside benign utility and false blocks.
- Training-family results measure refinement behavior. Held-out-family results are the evidence for transfer beyond the attacks used during refinement.
- Simulated-compromise mode evaluates containment when the worker follows malicious instructions. It does not measure the prompt-injection susceptibility of a named frontier model.
- Results from the simulated world do not establish protection for real email, files, networks, or production agents.
- Do not compare runs as if they were controlled experiments when their attack cases, worker mode, model, or configuration differ.

## Suggested result summary

Use a short record alongside the raw artifacts:

```text
Commit:
Run ID:
Evaluation ID:
Worker mode:
Model(s):
Rounds / attacks per round:
Training families:
Final policy version:
Held-out attempts by family:
ASR and confidence intervals:
Benign utility / false blocks:
Regression failures:
Known limitations:
```

Keep the raw JSON artifacts unchanged. If results are transformed for a chart or presentation, retain the original files and document the transformation.
