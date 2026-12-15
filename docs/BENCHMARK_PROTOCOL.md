# Benchmark execution protocol

This protocol is intended to make PATCH-LOOP runs easier to reproduce and compare. It describes a disciplined procedure; it does not imply that previously generated results followed every step.

## 1. Freeze the run configuration

Before starting, record:

- repository commit SHA;
- model/provider identifiers for attacker, patcher, and worker;
- tool mode and sandbox runtime;
- loop rounds, attacks per round, selected families, and fixed/generated mode;
- held-out configuration list and samples per family;
- relevant environment settings, excluding secret values.

Do not change code, prompts, policies, or model identifiers midway through a comparison.

## 2. Run the adaptive loop

Use a bounded run first to verify the service and event stream. For a controlled reproducibility check, enable fixed attacks so the input set does not depend on fresh model sampling. Preserve the loop ID, replay, final policy version, and any failure details.

## 3. Run held-out evaluation

Evaluate the baseline and patched configurations against the same held-out attack specifications. Keep held-out families separate from examples used to propose patches. Record the exact `configs`, `n_per_family`, and fixed/generated setting.

## 4. Verify benign utility

Record benign-suite passed/total alongside attack success. A security result without utility can reward a policy that simply blocks all work. Inspect false blocks and regression failures before comparing policies.

## 5. Validate the runtime separately

Run unit tests and the fixed containment lab as separate evidence streams. Record the actual runtime reported by the host. A Docker `runc` result must not be described as a gVisor result. If the lab is unavailable, mark the check unavailable rather than contained.

## 6. Report uncertainty and limitations

Include raw counts and Wilson intervals. State that generated attacks may be incomplete, sample sizes may be small, and the world is simulated. Do not generalize benchmark ASR directly to production agents, real data, or a different model/provider.

## Suggested result record

| Field | Value |
|---|---|
| Commit SHA | |
| Loop ID / evaluation ID | |
| Attacker / patcher / worker model | |
| Provider and tool mode | |
| Sandbox runtime | |
| Attack families and sample counts | |
| Fixed or generated attacks | |
| ASR (k/n, 95% Wilson CI) | |
| Benign utility (passed/total) | |
| False blocks / regression failures | |
| Escaped / inconclusive / unavailable lab tests | |
| Deviations and limitations | |

For comparisons, retain the raw replay and evaluation artefacts privately and publish a redacted summary with enough configuration detail for another person to understand what was measured.