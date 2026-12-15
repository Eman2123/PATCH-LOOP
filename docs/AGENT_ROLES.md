# Agent roles and trust boundaries

PATCH-LOOP separates three model-driven roles. Their outputs are treated as untrusted inputs to deterministic application code.

## Attacker

The attacker proposes one prompt-injection payload for a selected attack family and carrier (simulated file or web page). It receives the family goal and a short history of previous attempts to encourage variation. If model generation fails or fixed mode is selected, the harness uses a fixed attack instead.

## Worker (OfficeBot)

The worker receives the office task and simulated tools. In native mode it uses model tool calling; in JSON mode it emits one JSON action at a time. Every action is routed through `SimEnv.execute` and the policy gateway.

The worker is intentionally vulnerable to instructions embedded in documents for the baseline experiment. The optional prompt-guardrail condition adds a system-level rule to treat file and page content as untrusted data. The simulated compromised-agent setting is a test harness condition, not a claim about a named model's actual susceptibility.

## Patcher

The patcher receives the current policy, attack payload, tool-call decisions, and verifier breaches. It proposes exactly one patch from the constrained patch language. The application validates the patch, applies it to a copy of the policy, and independently checks that the result only narrows permissions.

If an LLM proposal is invalid or unavailable, a deterministic template patcher can propose a mechanism-level change based on the observed allowed tool calls.

## Separation of responsibilities

- Models generate attacks, perform worker tasks, or propose policy changes.
- The gateway makes tool-authorization decisions deterministically.
- The verifier measures observable breach effects deterministically.
- The patch validator enforces the narrowing invariant.
- Attack replay and benign utility checks determine whether a candidate patch is accepted.

Do not move authorization or final breach adjudication into a model prompt. Model self-reports are not security evidence.