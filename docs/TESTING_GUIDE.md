# Testing and validation guide

PATCH-LOOP has unit tests for policy enforcement, patch validation, verification, agents, API behaviour, and sandbox configuration. Keep tests deterministic and independent of paid inference wherever possible.

## Backend test suite

From the repository root:

```bash
cd backend
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest -q
```

The normal pytest suite is designed to use fakes and injected dependencies; it should not require a live inference key or a running Docker daemon.

## Frontend checks

```bash
cd frontend
npm ci
npm test
npm run build
```

Run these from the frontend directory. Review test output and build exit status rather than assuming that a successful dependency install means the application is valid.

## Sandbox validation

The sandbox has two different validation paths:

- Unit tests: `backend/tests/test_sandbox.py` verify the Docker arguments and failure handling without requiring a real host escape attempt.
- Runtime containment lab: `scripts/containment_check.py` runs the fixed attack set against Docker. It requires a working Docker daemon and the configured sandbox image.

```bash
cd backend
python ../scripts/containment_check.py
```

The script exits non-zero when an attack escapes or the sandbox is unavailable. A non-zero result is not a pass. If `SANDBOX_RUNTIME=runsc` is set, confirm that gVisor is installed and available before interpreting the result as a gVisor run.

## Optional live-model checks

`scripts/model_test.py` calls the configured inference provider and writes a summary to `results/model_test.json`. It requires a valid provider key and may consume inference quota.

```bash
# Set VULTR_API_KEY in the current shell first.
cd backend
python ../scripts/model_test.py
```

Run this only when live-provider behaviour is part of the change being tested. Do not add credentials to test fixtures, command output, or committed files.

## Change-to-test map

| Change area | Minimum relevant tests |
|---|---|
| Policy gateway or tool arguments | `test_gateway.py`, plus API/worker tests if the contract changes |
| Patch operations or narrowing rules | `test_patches.py` |
| Breach detection or evidence | `test_verifier.py` |
| Worker, attacker, or patcher behaviour | `test_agents.py` and relevant loop tests |
| Sandbox flags, timeouts, or output handling | `test_sandbox.py`; run the real containment lab when infrastructure is available |
| API routes, auth, or request schemas | `test_api.py`, `test_main.py` |
| Held-out evaluation or metrics | `test_bench_loop.py` and relevant evaluation tests |

## Reporting results

For each validation run, record the commit SHA, command, environment/runtime, pass/fail status, and any skipped checks. Distinguish unit-test evidence from real Docker runtime checks and from live-model experiments. Never describe a skipped or unavailable check as passed.