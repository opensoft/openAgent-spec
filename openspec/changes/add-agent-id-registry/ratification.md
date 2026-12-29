# Decision record

On 2026-12-28 the project owner ratified the agent ID proposal as recorded at specification revision [19e8524](https://github.com/opensoft/openAgent-spec/tree/19e85244bc222f884964fb8262711bf18ce527f2/openspec/changes/add-agent-id-registry) and approved implementation and isolated testing with synthetic owners, agents and signing keys.

**Approved changes.** On 2026-12-29 the project owner approved the [changes that match this proposal to openMFA and openWallet](alignment.md), including their six new choices, as recorded at revision [e6af520](https://github.com/opensoft/openAgent-spec/tree/e6af5202da7aefaf1e5e3d447e8883e7a34043aa/openspec/changes/add-agent-id-registry). The approval has the same limits: implementation and isolated testing with synthetic owners, agents and signing keys. It does not approve the openMFA or openWallet drafts.

**Scope change.** The [ratified architecture](../establish-openagent-architecture/design.md) lists issuing credentials as outside its scope. This decision lets openAgent issue agent IDs through agentRegistrar and nothing else. Standing access, workload credentials and dispatch stay outside.

**Still needs a separate decision.** Any real ID or signing key, live blockchain writes, hosting, accredited issuers, and recording baselines or measuring live challenges on the project's own agents. The lifetimes in the [design](design.md#7-end-ids-deliberately) are starting values for tests only. How an applicant proves that it may act for an organization must be settled before the first real ID.

openMFA and openWallet changes remain with their owners. Record incomplete work in [tasks](tasks.md) and keep the change open until integration.
