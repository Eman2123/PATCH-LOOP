# Operations runbook

This runbook covers the current single-instance PATCH-LOOP deployment. It assumes a Vultr VM, Docker Compose, Caddy, and the FastAPI backend described in [DEPLOY.md](DEPLOY.md).

## Before starting

- Keep `.env` out of version control and restrict access to it.
- Set a strong, non-empty `ADMIN_TOKEN` before exposing the service.
- Set `VULTR_API_KEY` and the intended `MODEL_NAME` on the server only.
- Restrict CORS to the deployed frontend origin; do not use a wildcard for a public deployment.
- Keep the backend port private. Expose only the reverse proxy's HTTP/HTTPS ports.
- Confirm the configured sandbox image exists and the selected runtime is available.

## Health check

Run from a trusted machine:

```bash
curl -fsS https://$DOMAIN/health
```

Review the returned `ok`, sandbox, busy, and `tool_mode` fields. A healthy API response alone does not prove that every containment attack is blocked. Use the fixed Containment Lab checks when validating the sandbox.

## Start and observe work

A loop start is an authenticated, potentially expensive operation when `ADMIN_TOKEN` is configured:

```bash
curl -fsS -X POST "https://$DOMAIN/loop/start" \
  -H "Content-Type: application/json" \
  -H "X-Admin-Token: $ADMIN_TOKEN" \
  -d '{"rounds": 2, "attacks_per_round": 3, "use_fixed_attacks": true}'
```

Use the returned `loop_id` with `GET /loop/{id}` or `GET /loop/{id}/events`. Use `GET /replay/{id}` to inspect a saved event history. The API intentionally permits only one loop or evaluation at a time; a second start can return HTTP 409.

For a held-out evaluation, submit `POST /eval/heldout` with a known policy version and poll `GET /eval/{eval_id}` until the status is `done` or `failed`. Treat small-N results as preliminary.

## Common symptoms

| Symptom | First checks | Safe response |
|---|---|---|
| `/health` fails | Compose service status, Caddy logs, backend logs | Restore service before starting another run |
| Sandbox unavailable | Docker daemon, image presence, configured runtime | Do not describe the sandbox as operational until health checks pass |
| Loop start returns 409 | Existing loop/evaluation still running | Inspect its status; do not start duplicate work |
| Loop start returns 503 | Inference key and provider connectivity | Check server-side configuration; never expose the key in logs or chat |
| Model calls fail or stall | Provider status, model name, rate limits, backend logs | Reduce run size and retry only after confirming the previous run ended |
| Containment result is inconclusive/unavailable | Docker/runtime availability and timeout | Report it as inconclusive; do not count it as contained |

## Incident response

If a credential may have leaked:
1. Revoke or rotate the affected credential at its provider.
2. Replace it in the server's secret configuration.
3. Restart the affected service and verify that the old credential no longer works.
4. Review repository history, deployment logs, and access logs for exposure.
5. Record the incident and the corrective action without copying secret values into the report.

If an attack is reported as escaped:
1. Stop new evaluations and preserve the run ID and relevant evidence.
2. Identify the exact tool call, policy version, and state change.
3. Reproduce with a fixed test where possible.
4. Add a regression test before changing enforcement logic.
5. Re-run the benign suite to measure the utility impact of any restrictive patch.

## Restart and update

Use the deployment procedure in [DEPLOY.md](DEPLOY.md). After an update, check `/health`, run the backend test suite, and perform a small fixed-attack smoke test before opening the demo to users.

## Operational limits

This is a single-instance prototype, not a highly available service. Do not assume horizontal scaling, durable job execution, automated secret rotation, or a defined production data-retention policy.