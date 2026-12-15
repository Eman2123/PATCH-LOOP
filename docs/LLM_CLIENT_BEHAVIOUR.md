# Inference client behaviour

The backend's `LLM` wrapper in `backend/app/llm.py` uses an OpenAI-compatible client configured for the Vultr Serverless Inference endpoint.

## Configuration

`VULTR_API_KEY` is required. `VULTR_BASE_URL` can override the default API base URL. `MODEL_NAME` selects the default model, and the worker can use `WORKER_MODEL_NAME` independently. `LLM_MAX_TOKENS` controls the configured completion-token budget. `LLM_CACHE_PATH` optionally enables a JSONL-backed response cache.

## Reliability features

The wrapper supports bounded retries with backoff for selected transient API errors, an in-memory cache, optional persistent JSONL cache, JSON extraction from fenced or reasoning-wrapped responses, and schema-aware completion that can retry after validation errors.

Cache keys include the model, temperature, messages, tool definitions, and JSON-mode setting. Cache hits do not count as real API calls in the wrapper's call counter.

## Failure semantics

Missing credentials raise `LLMError`. Invalid or absent JSON can raise a JSON-related error after extraction/validation attempts. Callers should distinguish provider failure from a worker that completed without carrying out an attack.

## Cost and privacy

Caching can reduce repeated deterministic calls, but it does not guarantee that all requests are cacheable or free. Treat prompts, tool traces, and cached responses as potentially sensitive. Do not commit API keys or cache files containing private prompt content. Avoid logging complete provider requests when diagnosing failures.