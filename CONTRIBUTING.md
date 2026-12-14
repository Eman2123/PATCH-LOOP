# Contributing to PATCH-LOOP

Thanks for considering a contribution.

## Before you start

- Read the [README](README.md) to understand the attack-detect-patch-verify-generalize workflow.
- For architectural context, see [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).
- For local setup, follow [docs/LOCAL_SETUP_WINDOWS.md](docs/LOCAL_SETUP_WINDOWS.md) or the setup instructions in the README.
- For changes to policy enforcement or verification, review the relevant trust boundaries and invariants before editing.

## Development workflow

1. Fork the repository and create a focused branch from `main`.
2. Keep changes small and scoped to one concern.
3. Add or update tests for behavior changes, especially security-sensitive paths.
4. Run the backend test suite:

   ```bash
   cd backend
   python -m pytest -q
   ```

5. If you change the frontend, run its tests and production build:

   ```bash
   cd frontend
   npm ci
   npm test
   npm run build
   ```

6. Review the final diff for credentials, generated files, local databases, and unrelated changes.
7. Open a pull request describing the motivation, implementation, test results, and any known limitations.

## Security-sensitive changes

Changes to the policy gateway, patch validation, verifier, evaluation harness, or sandbox need particular care.

- Never weaken a deny rule or broaden permissions as an incidental side effect.
- Preserve the invariant that accepted policy patches are narrowing-only.
- Add regression tests for bypasses and argument-normalization edge cases.
- Keep deterministic security decisions in code; do not make an LLM the authority for breach detection or patch acceptance.
- Do not claim a sandbox property unless it is enforced by the actual runtime configuration.

## Pull request checklist

- [ ] The change has a clear, limited purpose.
- [ ] Tests cover new behavior and relevant regressions.
- [ ] Backend tests pass; frontend tests/build pass when applicable.
- [ ] Documentation and configuration examples are updated when needed.
- [ ] No API keys, tokens, personal data, or populated environment files are included.
- [ ] Security and utility trade-offs are stated honestly.

## Scope

PATCH-LOOP is a research-oriented hackathon prototype. Contributions should preserve clear distinctions between simulated-world results, simulated-compromise tests, and claims about real-world agent security.
