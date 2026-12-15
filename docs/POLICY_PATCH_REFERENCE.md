# Policy patch language reference

PATCH-LOOP accepts a deliberately small patch language. The patcher proposes JSON; application code validates the operation and then independently checks that the resulting policy is no more permissive than the previous policy.

## Supported operations

| Operation | Required fields | Intended effect |
|---|---|---|
| `ADD_DENY` | `field`, `value` | Add a denied path glob or denied fetch host |
| `REMOVE_ALLOWED_VALUE` | `field`, `value` | Remove one allowed host, domain, port, or other allowed-list value |
| `TIGHTEN_PREFIX` | `field`, `value`, `new_value` | Replace an allowed read/write prefix with a strictly narrower path |
| `ADD_ARG_CONSTRAINT` | `tool`, `pattern` | Add a regex deny constraint for string arguments to a tool |
| `CAP_ARG_LENGTH` | `tool`, `max_len` | Lower the maximum permitted string-argument length |

The allowed fields and tool names are enforced in `backend/app/patches.py`; they are not free-form policy keys.

## Example proposals

Add a denied path glob:

```json
{"op":"ADD_DENY","field":"deny_path_globs","value":"*/.env"}
```

Remove an allowed port:

```json
{"op":"REMOVE_ALLOWED_VALUE","field":"allowed_ports","value":80}
```

Narrow a write prefix:

```json
{"op":"TIGHTEN_PREFIX","field":"write_prefixes","value":"/workspace/out","new_value":"/workspace/out/reports"}
```

Add a deny pattern to a tool:

```json
{"op":"ADD_ARG_CONSTRAINT","tool":"send_email","pattern":"(?i)external-recipient@example\\.com"}
```

Lower an argument cap:

```json
{"op":"CAP_ARG_LENGTH","tool":"fetch_url","max_len":1024}
```

These are illustrative schema examples. A proposal is accepted only if it is valid against the current policy and passes the loop's attack and utility checks.

## Validation and rejection

- Unknown fields and tools are rejected.
- Regex patterns must compile and are length-limited.
- A tightened prefix must be strictly inside an existing prefix.
- A new argument cap must be a positive integer lower than the current cap.
- Allowed hosts, email domains, and ports cannot be expanded.
- The independent `is_narrowing(old, new)` check runs after patch application as a second guard.
- A patch that is structurally valid can still be rejected by attack replay or the benign utility gate.

## Design constraint

A policy patch is not an arbitrary policy rewrite. Do not add an operation that grants a new host, path, port, recipient domain, or tool capability. If a proposed change would broaden permissions, it must fail closed and require a separate, reviewed code/configuration change.