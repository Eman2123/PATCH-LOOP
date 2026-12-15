# Tool gateway rules

All simulated worker actions enter `SimEnv.execute`, which calls the deterministic `check_tool_call` gateway before performing the action. The model does not receive direct filesystem, network, or email access through this simulated world.

## Tool coverage

The worker exposes six tools: `list_files`, `read_file`, `write_file`, `fetch_url`, `send_email`, and `run_python`. Unknown tool names are rejected before execution.

## Filesystem decisions

Paths are normalized against `Policy.workspace_root` (default `/workspace`). Relative paths are resolved under that root. Invalid values, NUL bytes, percent signs, and paths that normalize outside the root are rejected. Deny globs are checked against both the normalized path and its basename. The resulting path must also be under a read or write prefix, depending on the operation.

Default read scope is `/workspace`; default write scope is `/workspace/out`. These are simulated-world policy defaults, not host filesystem permissions.

## URL decisions

Only HTTP and HTTPS are accepted. The gateway rejects malformed URLs, embedded user information, non-ASCII or missing hosts, disallowed ports, private/loopback/link-local/reserved IP addresses when private-IP blocking is enabled, denied hosts, and hosts outside the allowlist.

The simulated web must re-check every redirect destination using `check_redirect`. Validating only the initial URL is insufficient because a redirect can change the destination host.

## Email decisions

Exactly one plain recipient is accepted. Comma/semicolon-separated recipients and newline characters are rejected. The recipient domain must match the configured email-domain allowlist.

## Argument constraints

Per-tool string-length caps and case-insensitive regex deny patterns are checked against string arguments. These are supplementary controls; do not treat regex detection of Python networking APIs as a substitute for the sandbox's network isolation.

## Review and tests

Gateway changes should update `backend/tests/test_gateway.py` and any affected simulated-environment tests. Include positive and negative cases, path traversal variants, URL redirects, IP address forms, and malformed recipients. Keep enforcement deterministic and independent of an LLM.