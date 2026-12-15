# Adaptive loop state machine

The loop controller in `backend/app/loop.py` implements the sequence Attack → Detect → Patch → Verify → Generalize.

## Run lifecycle

A loop begins in `pending`, transitions to `running`, and finishes as `done` or `failed`. The API persists state and ordered events as work progresses. A process restart does not resume an in-flight run; startup recovery marks it failed.

## Per-round sequence

1. Measure baseline utility and attack behaviour under the current policy.
2. Generate or select attacks for the configured families.
3. Run each attack in a fresh simulated world and record tool decisions.
4. Use the deterministic verifier to identify breaches.
5. For each breach, request one narrowing patch (or use the template fallback).
6. Replay the triggering attack under the candidate policy.
7. Run the benign task suite and apply the utility gate.
8. Accept or reject the candidate and record the resulting policy version.
9. Replay the regression library under the round's final policy and emit metrics.

The round's attack success rate is measured against the policy before that round's patches. It should not be interpreted as the score after every patch in the same round has been applied.

## Concurrency and limits

The API allows one loop or held-out evaluation at a time. This protects the single-instance service's inference and Docker resources. A concurrent start request returns HTTP 409.

## Failure handling

A worker LLM error is raised rather than counted as a resisted attack. This avoids treating unavailable inference as a security success. The loop records a failed terminal state and retains partial events where possible.

## Reading the event stream

Use the loop ID to retrieve status, ordered events, and policy snapshots. Event sequence numbers are the stable ordering key. A dashboard replay is a rendering of stored events, not a new evaluation run.