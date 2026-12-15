# API usage guide

The FastAPI service exposes health, loop, replay, policy, held-out evaluation, and fixed containment-lab endpoints. The canonical request/response shapes are in [`contracts/api.md`](../contracts/api.md).

## Authentication

If the backend starts with a non-empty `ADMIN_TOKEN`, protected POST requests require the matching `X-Admin-Token` header. If no token is configured, the current application does not enforce this check. For any public deployment, configure a strong token rather than relying on the unauthenticated mode.

Example:

```bash
export API_BASE="https://your-demo-host"
export ADMIN_TOKEN="your-server-side-token"

curl -fsS "$API_BASE/health"

curl -fsS -X POST "$API_BASE/loop/start" \
  -H "Content-Type: application/json" \
  -H "X-Admin-Token: $ADMIN_TOKEN" \
  -d '{"rounds":2,"attacks_per_round":3,"use_fixed_attacks":true}'
```

Do not commit the token or place it in a public frontend build. The dashboard's token field is stored in browser session storage and sent as the request header.

## Typical workflow

1. Call `GET /health` and confirm the backend and sandbox status.
2. Call `POST /loop/start` with a bounded run configuration.
3. Save the returned `loop_id`.
4. Follow `GET /loop/{id}/events` for server-sent events, or poll `GET /loop/{id}`.
5. Inspect the completed run with `GET /replay/{id}`.
6. Retrieve a policy with `GET /policy/{version}?loop_id={id}`.
7. Optionally start a held-out evaluation with `POST /eval/heldout` and poll `GET /eval/{eval_id}`.

## Operational responses

- `401`: the configured admin token is missing or incorrect.
- `409`: another loop or evaluation is already running.
- `503`: the inference provider could not be initialized or required infrastructure is unavailable.
- `404`: the requested loop/evaluation identifier or policy is unknown.

The service intentionally permits one loop or evaluation at a time to protect the inference budget and Docker resources.

## Server-sent events

The events endpoint returns `text/event-stream`. Each message uses the standard `data: <JSON>` shape. The server replays stored events from the beginning before streaming live events, then closes after the `done` event. Consumers should use the event sequence number to avoid duplicate rendering after reconnects.

## Fixed containment lab

`GET /containment/attacks` lists predefined test IDs. `POST /containment/run/{id}` runs one fixed script inside the configured sandbox; clients cannot submit arbitrary source code through this route. Treat `escaped`, `inconclusive`, and `unavailable` as distinct outcomes. An unavailable test is not a successful containment result.