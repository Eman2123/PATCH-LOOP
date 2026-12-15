# Release readiness checklist

Use this checklist before tagging or deploying a PATCH-LOOP change. It complements the [submission checklist](SUBMISSION_CHECKLIST.md), which focuses on hackathon deliverables.

## Scope and review

- [ ] The change has a clear user-facing or security purpose.
- [ ] The affected trust boundary and security invariant are documented.
- [ ] No unrelated files, generated artefacts, credentials, or local environment files are included.
- [ ] API or schema changes are reflected in `contracts/api.md` and the relevant tests.
- [ ] The README and documentation do not overstate prototype capabilities.

## Automated validation

- [ ] Backend tests pass: `cd backend && python -m pytest -q`.
- [ ] Frontend tests pass: `cd frontend && npm test`.
- [ ] Frontend production build passes: `cd frontend && npm run build`.
- [ ] CI checks on the target commit are green.
- [ ] New security-sensitive behaviour has a regression test.

## Security and configuration

- [ ] No API keys, admin tokens, SSH keys, or real secrets are present in the diff or repository history.
- [ ] Public deployment has a non-empty `ADMIN_TOKEN`.
- [ ] CORS is restricted to the intended frontend origin.
- [ ] Backend is not directly exposed to the public internet.
- [ ] Sandbox has no network, host mounts, Docker socket, or provider secrets.
- [ ] Runtime claims match the actual configured runtime; do not claim gVisor when using default Docker `runc`.

## Evaluation integrity

- [ ] Attack and benign utility results are both reported.
- [ ] The run configuration, commit SHA, sample size, and runtime are recorded.
- [ ] Held-out attack families remain separate from patch-development examples.
- [ ] Small sample sizes and confidence intervals are described as preliminary evidence.
- [ ] Simulated-compromise tests are not presented as measurements of a named model's real-world susceptibility.

## Deployment and rollback

- [ ] Deployment configuration and required secrets are available to the operator.
- [ ] The previous known-good commit or image is identified.
- [ ] Post-deploy `/health` check succeeds.
- [ ] A small fixed-attack smoke test completes with no escaped result.
- [ ] A rollback path is available if health or smoke tests fail.
- [ ] Release notes summarize changes, validation, known limitations, and any operator action required.

A checkbox should be marked only when the corresponding evidence has been observed. If a check cannot be run, record it as skipped with the reason rather than treating it as passed.