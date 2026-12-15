# SQLite persistence model

PATCH-LOOP uses the `Store` class in `backend/app/db.py` for durable loop, event, policy, and held-out evaluation records.

## Tables

| Table | Primary key | Stored data |
|---|---|---|
| `loops` | `id` | Creation time, status, serialized config, serialized state |
| `events` | `(loop_id, seq)` | Ordered event type and JSON data |
| `policies` | `(loop_id, version)` | Serialized policy snapshot |
| `evals` | `id` | Parent loop, creation time, status, request, optional result |

The database connection is created lazily. File-backed databases use SQLite WAL mode. Access is serialized through a re-entrant lock and writes are committed by the store methods.

## Event replay

Events are assigned monotonically increasing sequence numbers within a loop. The API can retrieve the stored history for replay or stream it to an SSE client. The composite primary key prevents duplicate sequence rows for the same loop.

## Interrupted work

At application startup, `fail_interrupted()` marks loops left in `pending` or `running` as failed and marks running evaluations as failed. The application does not resume model calls after a process restart.

## Policy lookup

Policies are keyed by both loop ID and version. Supplying a loop ID makes lookup unambiguous. Without it, the store returns the most recently created loop containing the requested version.

## Operational considerations

The current schema has no documented automatic retention or deletion policy. Result and database files may contain attack payloads, tool arguments, and evaluation details. Restrict filesystem access, back up deliberately, and define retention before using real user content. Do not assume WAL mode alone provides backups or high availability.