# Security Policy

PATCH-LOOP is a research-oriented prototype. It is not a production security boundary and should not be used as the sole protection for real credentials, private data, or business-critical systems.

## Reporting a vulnerability

Please do not disclose an exploitable vulnerability in a public issue or pull request.

Use GitHub's **Report a vulnerability** option in the repository's Security tab to send a private report. If private vulnerability reporting is unavailable, contact the repository maintainer privately through their GitHub profile and ask for a secure channel.

Include, when possible:

- A concise description of the affected component and security impact.
- The commit or version you tested.
- Reproduction steps and a minimal proof of concept that does not access third-party data.
- Relevant logs with secrets, tokens, personal data, and private URLs removed.
- Any suggested mitigation.

Please allow time for the report to be reviewed before public disclosure. Do not test against systems or data you do not own or have explicit permission to assess.

## Sensitive areas

The following components are security-critical and deserve careful review:

- `backend/app/gateway.py`: tool-call authorization, path and URL normalization, host checks, and redirect validation.
- `backend/app/policy.py` and `backend/app/patches.py`: policy representation and narrowing-only patch validation.
- `backend/app/verifier.py`: deterministic breach detection.
- `backend/app/sandbox.py`: isolation controls for Python tool execution.
- `backend/app/containment.py`: fixed containment tests.

## Deployment precautions

- Keep inference credentials and admin tokens server-side.
- Do not commit populated `.env` files or paste credentials into issues, logs, screenshots, or pull requests.
- Set a strong `ADMIN_TOKEN` for internet-facing deployments.
- Restrict CORS to the intended frontend origin.
- Keep the backend service private; expose only the intended reverse-proxy ports.
- Treat simulated-world evaluation results as prototype evidence, not a production security guarantee.

## Supported versions

Security fixes are currently made against the repository's latest `main` branch. There is no formal long-term support or backport policy.
