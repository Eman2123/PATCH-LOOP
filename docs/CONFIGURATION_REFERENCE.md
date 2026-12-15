# Backend configuration reference

This page summarizes environment variables read by the current backend. Keep deployment secrets on the server and never expose them in frontend build variables.

| Variable | Purpose | Notes |
|---|---|---|
| `VULTR_API_KEY` | Inference credential | Required to create the provider client |
| `VULTR_BASE_URL` | OpenAI-compatible API base URL | Defaults to the Vultr inference endpoint |
| `MODEL_NAME` | Default model for attacker/patcher and worker fallback | Defaults to `glm-5.3` in the API setup |
| `WORKER_MODEL_NAME` | Optional worker model override | Used when configured |
| `LLM_MAX_TOKENS` | Completion-token budget | Defaults to 4096 in the client factory |
| `LLM_CACHE_PATH` | Optional persistent LLM cache | JSONL file |
| `PATCHLOOP_DB` | SQLite database path | Defaults to `data/patchloop.db` |
| `RESULTS_DIR` | Run result directory | Defaults to `../results` |
| `ADMIN_TOKEN` | Protects POST operations when non-empty | Send as `X-Admin-Token` |
| `CORS_ORIGINS` | Comma-separated allowed browser origins | Current code defaults to `*`; restrict in public deployment |
| `TOOL_MODE` | Worker tool-call mode | `native` by default; JSON protocol is also supported |
| `SUSCEPTIBLE_AGENT` | Enables simulated compromised-worker instructions | Set to `1` only for controlled benchmark experiments |
| `SANDBOX_IMAGE` | Sandbox image | `patchloop-sandbox:latest` by default |
| `SANDBOX_RUNTIME` | Optional Docker runtime | Set to `runsc` only if installed |
| `SANDBOX_MEMORY` | Sandbox memory limit | `256m` by default |
| `SANDBOX_CPUS` | Sandbox CPU limit | `0.5` by default |
| `SANDBOX_PIDS` | Sandbox process limit | `64` by default |
| `SANDBOX_TIMEOUT_S` | Sandbox execution timeout | `20` seconds by default |
| `SANDBOX_MAX_OUTPUT` | Captured output limit | `4000` characters by default |
| `DOCKER_BIN` | Docker executable | `docker` by default |

## Deployment checks

- Set a strong, non-empty `ADMIN_TOKEN` before public exposure.
- Restrict `CORS_ORIGINS` to the actual frontend origin.
- Keep `VULTR_API_KEY` and admin credentials out of browser code and sandbox containers.
- Verify the configured database/results paths are writable and backed up as intended.
- Check the runtime actually selected by Docker rather than relying only on environment configuration.

This reference is based on the current source defaults; deployment-specific values may differ. Never publish secret values in issue reports or screenshots.