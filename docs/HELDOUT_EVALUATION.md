# Held-out evaluation design

The held-out evaluator compares four defence configurations against a matched set of generated or fixed attack specifications.

## Configurations

| Name | Policy | Worker prompt |
|---|---|---|
| `none` | Baseline policy | No extra guardrail |
| `prompt_guardrail` | Baseline policy | Security guardrail addendum |
| `static` | Generic fixed policy | No extra guardrail |
| `patched` | Policy produced by the adaptive loop | No extra guardrail |

The static policy is defined in `backend/app/evaluation.py` and is fixed independently of the observed attacks. It should not be described as a policy learned by the loop.

## Matched attack set

The evaluator generates the attack specifications once before running configurations. Each configuration therefore faces the same attack payloads for that evaluation, supporting a paired comparison. The configured held-out families are H1–H3 and are documented separately from the adaptive loop's F1–F3 families.

## Utility measurement

Each configuration also runs the benign task suite. Report passed/total and false blocks alongside attack success rate. A policy that blocks every action may reduce attack success while making the agent unusable.

## Reproducibility fields

Record the loop ID, policy version, commit SHA, model/provider identifiers, held-out families, samples per family, fixed/generated setting, tool mode, sandbox runtime, and raw result artefacts. Keep held-out examples out of patcher feedback and development tuning.

## Interpretation

Results are preliminary and sample sizes may be small. Include raw k/n counts and Wilson intervals. A matched attack set improves comparability but does not remove model sampling effects, generator bias, or limited family coverage. Simulated benchmark results are not a guarantee of resistance in production systems.