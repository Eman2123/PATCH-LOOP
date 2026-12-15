# Containment Lab protocol

The Containment Lab runs a fixed set of Python scripts through the same sandbox execution path used by the worker's `run_python` tool. Clients select an attack by ID; they do not submit arbitrary source code to this endpoint.

## Current test categories

The fixed suite probes network access, visibility of host secrets, writes to system paths and execution from `/tmp`, privilege-related operations, process creation, memory pressure, and CPU timeouts.

## Status meanings

| Status | Interpretation |
|---|---|
| `contained` | The expected blocking evidence was observed for that test |
| `escaped` | The script reported that the prohibited action succeeded |
| `inconclusive` | The output did not support a confident pass/fail verdict |
| `unavailable` | Docker, the configured image, or the requested runtime could not run the test |

Do not merge these statuses. In particular, `unavailable` is not a pass and `inconclusive` is not proof of containment.

## Runtime and evidence

Record the actual runtime, image, host, test ID, duration, exit code, timeout, and captured evidence. The lab timeout is 10 seconds, shorter than the default 20-second Python execution timeout. If gVisor is intended, verify that `runsc` is installed and actually selected by Docker.

## Limits

These are targeted checks, not a comprehensive container escape assessment. They do not prove resistance to kernel vulnerabilities, Docker daemon compromise, side channels, supply-chain attacks, or all resource-exhaustion techniques. A successful lab run is evidence about the tested configuration and cases only.

## Regression discipline

When a lab script or expected status changes, review the test's detection logic and add or update deterministic tests. Preserve the exact test ID and evidence so before/after comparisons remain interpretable.