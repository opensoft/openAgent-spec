# Agent IDs that other services can check

**Ratified on 2026-12-28 for implementation and isolated testing.** [Decision and scope](ratification.md). The [changes of 2026-12-29](alignment.md) are not approved yet. Real IDs, signing keys and deployment still need separate approval. [Design](design.md) · [Requirements](specs/agent-id-registry/spec.md) · [Tasks](tasks.md)

## Why

Two organizations can each run an agent called `W-17`. When one of those agents asks a third service for access, the service has no common way to tell which agent it is, whether its ID is still good, or whether it is the running copy its owner signed out.

Websites solved a similar problem with certificates from issuers that browsers trust. People solve it with an ID card and a face to match against the photo. Agents need both parts: an ID from a trusted issuer, and a record to check the agent against later.

## What Changes

- Add **agentRegistrar** to openAgent as a third part beside agentTower and agentRooms. It issues agent IDs and keeps the **agent ID registry**, with its own storage, access rules and interface version.
- Give each agent a readable **name**, its organization plus its own name, such as `example-works/W-17`. Give it a permanent **number**, such as `10427`, with a full form that is unique everywhere. No two organizations can share a short name, and openAgent checks each one against its official registration record.
- Issue an **agent ID**, a signed statement that ties the name and number to the agent's main key. The agent's own openWallet holds the ID and its keys. Only openAgent issues IDs in the first version.
- Require a set of tests before the first ID. The answers become the agent's **baseline**, like the photo on an ID card. They are not a safety or skill grade.
- Let a service ask openAgent to check an agent. openMFA runs the check against openAgent's record and signs a short-lived result. The service then makes its own decision.
- Offer two levels of checking in the first version: a genuine ID whose agent answers with an unexpired key, and current status with the signed-out copy. Record baselines and measure live challenges, but let no service rely on them yet.
- Write a **fingerprint of the registry's history to public blockchains**, so nobody can change that history unnoticed, openAgent included. Names, numbers and records stay off the chain.

**Scope change.** The [ratified architecture](../establish-openagent-architecture/design.md) lists issuing credentials as outside its scope. The [decision](ratification.md) lets openAgent issue agent IDs and nothing else. Standing access, workload credentials and dispatch stay outside.

## Capabilities

### New Capabilities

- `agent-id-registry` covers issuing, storing, checking, renewing and retiring agent IDs.

### Modified Capabilities

None. The `collaboration-service` requirements stay as ratified. An agent ID gives no room membership, session, routing assignment or permission to work.

## Impact

| Project | What this proposal needs | Who decides |
| --- | --- | --- |
| openAgent | agentRegistrar, its interface and its storage | This proposal |
| openMFA ([draft](https://github.com/opensoft/openMFA-spec/blob/a2ec76b6bfdbfb1f9f07f436939369618363d45b/openspec/changes/add-agent-baselines-and-checks/proposal.md)) | A versioned starter test set, signed baselines, and a signed result that covers status as well as key possession | openMFA's owners |
| openWallet ([draft](https://github.com/opensoft/openWallet-spec/blob/7391db3cf333f1553cfad8c67b6e0e5776a330be/openspec/changes/add-lasting-agent-wallet/proposal.md)) | A holder type for an agent that stays the same agent across versions, a main key with short-lived copy keys, a wallet that signs only for the service its agent contacted, and its planned blockchain log as a shared component | openWallet's owners |
| An agent's owner, such as a factory | Reports when a copy is signed out and checked in, and suspends the wallet when the ID is suspended | Each owner |

Both upstream changes are drafts and nothing is built yet, and the first ID cannot be issued until the starter test set does. The registry can be built and tested in isolation with synthetic agents while those proposals are reviewed.

Accredited organizations, their own registries and federation come after openAgent's registry. The [design](design.md#later-accredited-organizations-and-federation) records the rules already settled so that the first version does not block them.
