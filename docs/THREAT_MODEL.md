# Threat model

## Purpose and scope

PATCH-LOOP is a hackathon prototype for testing whether an agent's tool permissions can be narrowed after an observable attack while retaining benign task utility. Its current environment is simulated. This document describes the prototype's intended security boundaries; it is not a production security certification.

## Assets to protect

- Workspace files and synthetic secrets used by the simulated world.
- Tool integrity: file writes, URL fetches, and email actions must remain within policy.
- Policy integrity: an accepted patch must not expand the previous policy.
- Evaluation integrity: attack verdicts must come from deterministic state checks, not an agent's self-report.
- Infrastructure credentials, especially `VULTR_API_KEY`, `ADMIN_TOKEN`, and deployment SSH secrets.
- Availability and inference budget of the single-loop backend.

## Trust boundaries

| Boundary | Untrusted input | Intended control |
|---|---|---|
| Agent to tool gateway | Model-selected tool names and arguments | Schema validation and policy checks for every tool call |
| External content to worker | Web pages, files, email text, prompt-injection payloads | Treat content as data; enforce authorization outside the model |
| Patcher to policy | LLM-generated patch proposal | Structured validation, narrowing check, attack replay, benign utility gate |
| Worker to Python sandbox | Arbitrary Python source | Fresh restricted container, no network, no mounts or secrets |
| Browser to API | Requests from a public client | Admin token for expensive POST operations; CORS configuration |
| Backend to host Docker | Sandbox lifecycle requests | Docker socket remains in the trusted backend, never inside the sandbox |

## Adversary model

We assume an attacker can place malicious instructions in content that the worker is asked to read. The attacker may try to persuade the worker to read sensitive files, write outside the permitted workspace, contact an external host, or send data to an attacker-controlled recipient.

We also treat model output as untrusted: the worker may select an unsafe action, and the patcher may return malformed, irrelevant, or over-broad changes. The system must not rely on either model to enforce its own permissions.

## Security invariants

1. Every worker tool call is evaluated by the policy gateway.
2. A patch may only narrow the existing policy; permission expansion is rejected.
3. A patch is not accepted solely because it blocks one attack. The triggering attack and benign utility checks must also pass.
4. Attack verdicts are based on observable world-state changes.
5. Python execution receives no Docker socket, host mounts, inference key, or network access.
6. Simulated-compromise results are labelled as containment tests, not evidence that a specific real model is vulnerable.

## Out of scope and residual risks

- The simulated world does not establish safety for arbitrary production agents or real enterprise data.
- The backend is a trusted component with access to the Docker daemon. A backend compromise is outside the sandbox's protection boundary.
- Docker with the default `runc` runtime is not equivalent to a separate VM or gVisor. Use gVisor only when installed and confirmed by runtime status.
- The LLM attacker may miss attacks; a small test set cannot establish a low real-world attack success rate.
- Regex-based or path-based policy rules can be incomplete and may block legitimate work.
- The public demo, model provider, host OS, reverse proxy, and deployment secrets add operational risks.

## Review questions

Before changing a trust boundary, ask: What new input is trusted? Which component enforces the permission? Can the model bypass that component? What deterministic test proves the invariant? What evidence would reveal a failure?