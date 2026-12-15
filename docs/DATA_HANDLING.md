# Data and secret handling

This document describes where PATCH-LOOP currently reads configuration and stores run artefacts, and gives operational handling rules for the prototype. It does not claim that the application implements a complete privacy or retention programme.

## Secrets and configuration

The backend reads configuration from environment variables and the server-side `.env` file used by deployment. Important values include:

- `VULTR_API_KEY`: inference-provider credential.
- `ADMIN_TOKEN`: authorizes protected run/evaluation operations when configured.
- `MODEL_NAME` and optional `WORKER_MODEL_NAME`: model selection, not credentials.
- `PATCHLOOP_DB` and `RESULTS_DIR`: storage locations.
- `SANDBOX_*`: sandbox image, runtime, and resource limits.

Keep secrets on the backend host. Do not place them in frontend environment variables, browser code, sandbox environment variables, committed fixtures, screenshots, or public issue reports. The sandbox design intentionally avoids passing provider credentials or host environment variables into the execution container.

## Run data

The application uses SQLite for persisted state and writes run/evaluation artefacts under the configured results directory. Event histories can include attack payloads, tool names, arguments, policy changes, verdict evidence, and evaluation metrics. Treat these artefacts as potentially sensitive even when the default world is synthetic.

Before sharing a run artefact:
1. Check it for credentials, personal data, internal URLs, and user-supplied content.
2. Remove or redact sensitive values while preserving the evidence needed to understand the result.
3. Keep the original private and access-controlled if it is needed for investigation.
4. Do not publish raw environment files, database files, or unrestricted server logs.

## Logging guidance

Logs should help operators diagnose service and runtime failures without becoming a second secret store. Avoid logging authorization headers, provider keys, full environment dumps, or unredacted user content. When reporting a failure, include the run ID, commit SHA, component, timestamp, and a short redacted excerpt.

## Retention and deletion

The repository configuration identifies storage paths, but this document does not establish an automated retention period or guarantee automatic deletion. Operators should define a retention period appropriate to the deployment, restrict filesystem access, back up only what is needed, and securely remove expired database and result artefacts according to their hosting environment's capabilities.

## User-facing transparency

The default benchmark world is simulated and contains synthetic files and canaries. If a deployment is adapted to process real user content, update its privacy notice and access controls before doing so. Do not imply that simulated benchmark data is equivalent to production customer data or that the prototype has been independently privacy-audited.