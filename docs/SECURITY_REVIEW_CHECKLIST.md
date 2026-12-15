# Security Review Checklist

Use this checklist when reviewing changes to PATCH-LOOP's agent tool boundary. It is a review aid, not a certification or proof of security.

## Policy gateway

- [ ] Every worker tool call passes through the gateway; there is no alternate execution path.
- [ ] Filesystem paths are normalized before checking read and write scopes.
- [ ] Traversal sequences and ambiguous path forms are covered by regression tests.
- [ ] URLs are parsed structurally; user-info, ports, IP literals, and subdomains are validated.
- [ ] Redirect destinations are revalidated at every hop.
- [ ] Private and loopback network destinations are blocked when the policy requires it.
- [ ] Denials fail closed and are recorded without exposing secrets.

## Policy patches

- [ ] Patch operations are restricted to the supported patch language.
- [ ] Candidate policies are applied to a copy rather than mutating the active policy.
- [ ] The independent narrowing check rejects every permission expansion.
- [ ] Existing deny rules and mandatory safety constraints cannot be removed.
- [ ] Invalid or rejected patches leave the active policy unchanged.

## Verification and utility

- [ ] Breach decisions are based on deterministic environment evidence, not an agent's explanation.
- [ ] Secret-bearing test fixtures are synthetic and never use real credentials.
- [ ] The triggering attack is replayed after a candidate patch.
- [ ] Benign tasks are rerun to measure utility loss and false blocks.
- [ ] Previously successful attacks are replayed to detect regressions.
- [ ] Held-out attack families remain separate from patch-generation inputs.

## Python sandbox

- [ ] Each execution receives a fresh container.
- [ ] Network access, Linux capabilities, writable mounts, environment variables, and resource limits match the documented configuration.
- [ ] The sandbox does not receive the Docker socket or inference credentials.
- [ ] Timeout and resource-limit failures are handled without hanging the loop.
- [ ] Documentation describes the runtime actually used; optional runtimes are not claimed unless enabled.

## Deployment and evidence

- [ ] Admin endpoints are protected with a strong server-side token.
- [ ] CORS is restricted to the intended frontend origin.
- [ ] Only intended reverse-proxy ports are publicly exposed.
- [ ] Logs, screenshots, fixtures, and commits contain no secrets or personal data.
- [ ] Evaluation reports include sample counts and uncertainty, and distinguish simulated-compromise results from real-model behavior.

## Review record

For each review, record the commit, areas examined, tests run, findings, and unresolved limitations. Do not treat an unchecked item as evidence that the corresponding control is absent; investigate it.
