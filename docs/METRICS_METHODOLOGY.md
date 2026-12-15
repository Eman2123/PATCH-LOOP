# Metrics methodology

This page explains the main measurements emitted by PATCH-LOOP and the limits on interpreting them. The implementation is in `backend/app/metrics.py`, the loop/evaluation modules, and the dashboard reducer.

## Attack success rate (ASR)

ASR is the fraction of evaluated attacks that produce a verifier-detected breach:

```
ASR = breach_count / evaluated_attack_count
```

The event payload reports `k`, `n`, `rate`, and a 95% Wilson confidence interval (`lo`, `hi`). A zero denominator is represented as a rate of zero with an interval spanning zero to one; it should be treated as no evidence, not proof of perfect security.

## Wilson interval

For observed proportion `p = k/n` and z = 1.96, the Wilson interval is used instead of the simple normal approximation. It behaves better for small samples and rates near zero or one, but it does not compensate for biased or unrepresentative attack generation.

## Utility

Utility is reported as benign tasks passed out of the benign suite total. A restrictive policy may reduce attack success while also blocking legitimate tasks. The utility gate is therefore part of patch acceptance, not an optional cosmetic metric.

## Damage and containment

- `damage` is a weighted sum of verifier-detected breach categories. The weights are defined in `backend/app/verifier.py`; they are design choices, not externally calibrated severity measurements.
- `contained` counts attempts recorded as contained by the relevant run logic. It should not be conflated with an independent security certification.
- `false_blocks` tracks benign actions blocked by policy and is useful when examining the security/utility trade-off.

## Regression and diversity

Regression metrics describe the replay library under the candidate policy. Attacker-diversity fields summarize variation in generated attacks; diversity is not the same as coverage or independence.

## Held-out comparison

The held-out evaluator compares the requested configurations against the same generated attack specifications so the configurations face a matched set. The available configurations are:

- `none`: baseline policy and no prompt guardrail.
- `prompt_guardrail`: baseline policy with the worker security prompt.
- `static`: generic fixed policy.
- `patched`: policy produced by the adaptive loop.

Held-out families are intended to remain separate from the patcher's training/feedback examples. Keep this separation intact when changing benchmark code.

## Reporting requirements

Always report the raw numerator and denominator, interval, utility result, configuration, attack families, run/commit identifier, and whether fixed or generated attacks were used. Label small-N results preliminary. Do not claim that a lower ASR on a small simulated benchmark proves production-grade prompt-injection resistance.