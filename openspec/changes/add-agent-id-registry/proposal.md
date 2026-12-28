# Agent IDs that other services can check

**Proposed for review.** This change issues no IDs, creates no signing keys and approves no deployment. [Design](design.md) · [Requirements](specs/agent-id-registry/spec.md) · [Tasks](tasks.md)

## Why

Two organizations can each run an agent called `W-17`. When one of those agents asks a third service for access, the service has no common way to tell which agent it is, whether its ID is still good, or whether it is the running copy its owner signed out.

Websites solved a similar problem with certificates from issuers that browsers trust. People solve it with an ID card and a face to match against the photo. Agents need both parts: an ID from a trusted issuer, and a record to check the agent against later.

## What Changes

- Add an **agent ID registry** to openAgent as a third part beside agentTower and agentRooms, with its own storage, access rules and interface version.
- Issue an **agent ID** that names the agent by issuer and local ID, for example `openagent / example-works.W-17`. The agent holds the ID and its key in its own openWallet.
- Require a set of tests before the first ID. The answers become the agent's **baseline**, like the photo on an ID card. They are not a safety or skill grade.
- Let a service ask openAgent to check an agent. openMFA runs the check against openAgent's record and signs a short-lived result. The service then makes its own decision.
- Offer two levels of checking in the first version: a genuine ID with its wallet key, and current status with the signed-out copy. Record baselines and measure live challenges, but let no service rely on them yet.

**Scope change to ratify.** The [ratified architecture](../establish-openagent-architecture/design.md) lists issuing credentials as outside its scope. Accepting this proposal would allow openAgent to issue agent IDs and nothing else. Standing access, workload credentials and dispatch stay outside.

## Capabilities

### New Capabilities

- `agent-id-registry` covers issuing, storing, checking, renewing and retiring agent IDs.

### Modified Capabilities

None. The `collaboration-service` requirements stay as ratified. An agent ID gives no room membership, session, routing assignment or permission to work.

## Impact

| Project | What this proposal needs | Who decides |
| --- | --- | --- |
| openAgent | The registry, its interface and its storage | This proposal |
| openMFA | A versioned starter test set, signed baselines, and a signed result that covers status as well as key possession | openMFA's owners |
| openWallet | A holder type for an agent that stays the same agent across versions | openWallet's owners |
| An agent's owner, such as a factory | Reports when a copy is signed out and checked in | Each owner |

Neither upstream change exists yet, and the first ID cannot be issued until the starter test set does. The registry can be built and tested in isolation with synthetic agents while those proposals are reviewed.

Accredited organizations, their own registries and federation come after openAgent's registry. The [design](design.md#later-accredited-organizations-and-federation) records the rules already settled so that the first version does not block them.
