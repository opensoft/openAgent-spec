# Decision record

On 2026-12-28 the project owner ratified the agent ID proposal as recorded at specification revision [19e8524](https://github.com/opensoft/openAgent-spec/tree/19e85244bc222f884964fb8262711bf18ce527f2/openspec/changes/add-agent-id-registry) and approved implementation and isolated testing with synthetic owners, agents and signing keys.

**Approved changes.** On 2026-12-29 the project owner approved the [changes that match this proposal to openMFA and openWallet](alignment.md), including their six new choices, as recorded at revision [e6af520](https://github.com/opensoft/openAgent-spec/tree/e6af5202da7aefaf1e5e3d447e8883e7a34043aa/openspec/changes/add-agent-id-registry). The approval has the same limits: implementation and isolated testing with synthetic owners, agents and signing keys. It does not approve the openMFA or openWallet drafts.

**Ratified formats.** On 2026-12-29 the project owner reviewed openAgent's three signed [record formats](formats.md) one at a time and approved each, as recorded at revision [263576a](https://github.com/opensoft/openAgent-spec/tree/263576a8c75ba1e570bc44b1bec5766acadb8c9b/contracts). Each file at that revision is the exact approved format. Any later change to a format needs a new version and a new approval. The approval has the same limits.

| Format | SHA-256 of the schema file |
| --- | --- |
| [Issuing key](../../../contracts/issuing-key-v0.schema.json) | `363c9eb13ccc95d847f9b58221f3f1f1d1283e65921a3d0884bb59c5a3f7e933` |
| [Agent ID](../../../contracts/agent-id-v0.schema.json) | `0dc2014e936599640bb166f88d8527873637129a47798e54eb698cf31af941ef` |
| [Status statement](../../../contracts/status-statement-v0.schema.json) | `ed1e8a4d3335e141c0e709d003cf08c00b581fd5fc27d229a975b12742c4cc6b` |

The same review approved three rule changes in this proposal:

- The status statement says whether the copy key can still be used.
- The registry keeps the newest baseline lock beside each baseline.
- A level 1 result says that the registry stated the ID is active. Which checks pass does not change.

The application for an ID has no format yet.

**Scope change.** The [ratified architecture](../establish-openagent-architecture/design.md) lists issuing credentials as outside its scope. This decision lets openAgent issue agent IDs through agentRegistrar and nothing else. Standing access, workload credentials and dispatch stay outside.

**Still needs a separate decision.** Any real ID or signing key, live blockchain writes, hosting, accredited issuers, and recording baselines or measuring live challenges on the project's own agents. The lifetimes in the [design](design.md#7-end-ids-deliberately) are starting values for tests only. How an applicant proves that it may act for an organization must be settled before the first real ID.

openMFA and openWallet changes remain with their owners. Record incomplete work in [tasks](tasks.md) and keep the change open until integration.
