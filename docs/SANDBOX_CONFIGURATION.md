# Python sandbox configuration

The `run_python` tool uses a fresh Docker container for each execution. The sandbox is destroyed after the call. Its security boundary is separate from the simulated tool gateway.

## Default controls

The current command construction applies:

- `--network none`;
- drop all Linux capabilities;
- `no-new-privileges`;
- read-only container root filesystem;
- a small `/tmp` tmpfs mounted with `noexec`, `nosuid`, and `nodev`;
- memory and memory-swap limits;
- CPU and PID limits;
- unprivileged UID/GID 65534;
- an execution timeout and bounded output;
- no host volume mounts, Docker socket mount, or injected provider credentials.

The defaults in `SandboxConfig` are 256 MB memory, 0.5 CPU, 64 PIDs, a 20-second timeout, and 4,000 characters of output. The fixed containment lab uses a shorter 10-second timeout.

## Environment overrides

| Variable | Purpose | Default |
|---|---|---|
| `SANDBOX_IMAGE` | Container image | `patchloop-sandbox:latest` |
| `SANDBOX_RUNTIME` | Optional Docker runtime, e.g. `runsc` | unset |
| `SANDBOX_MEMORY` | Memory limit | `256m` |
| `SANDBOX_CPUS` | CPU limit | `0.5` |
| `SANDBOX_PIDS` | PID limit | `64` |
| `SANDBOX_TIMEOUT_S` | Execution timeout | `20` |
| `SANDBOX_MAX_OUTPUT` | Maximum captured output | `4000` |
| `DOCKER_BIN` | Docker executable | `docker` |

## Runtime interpretation

The default Docker runtime is not gVisor. Set `SANDBOX_RUNTIME=runsc` only when the host has gVisor installed and Docker can use it. Confirm the runtime reported by the running service before describing a result as a gVisor test.

## Failure interpretation

A missing Docker daemon, image, or runtime is an infrastructure failure, not a successful security test. A timeout, forced kill, or resource-limit event should be reported with its exact status and evidence. Network-attempt detection is dashboard telemetry only; network isolation is provided by the container configuration.

## Change validation

Update `backend/tests/test_sandbox.py` whenever command construction or defaults change. Run the real containment lab on the target host to validate runtime behaviour; unit tests that inspect Docker arguments do not establish that the host runtime enforced them.