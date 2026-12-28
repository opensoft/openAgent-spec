# Agent ID registry design

**Proposed for review.** [Proposal](proposal.md) · [Requirements](specs/agent-id-registry/spec.md) · [Tasks](tasks.md)

## Context

openAgent today has two parts. agentTower finds a running session, and agentRooms keeps conversations. Neither can tell an outside service that an agent is the one its ID names.

This design adds a third part. The project owner settled its direction on 2026-12-27. Other choices below are recommendations that still need a decision, and the tables mark which is which. Settled direction is not ratification of this proposal.

### Words used here

| Term | Meaning |
| --- | --- |
| **Agent ID** | A signed statement that names one agent, its issuer, its wallet key and an expiry date |
| **Agent record** | openAgent's official entry for that agent: status, keys, versions, baselines and sign-outs |
| **Baseline** | The agent's recorded answers to the required tests, used to recognize it later |
| **Owner** | The party accountable for the agent, such as the factory that runs it |
| **Sign-out** | The owner's statement that one running copy is the authorized one for now |
| **Session registration** | agentTower's record that a session is present. It is separate from an agent ID. |

## Goals / Non-Goals

**Goals.** Give an agent one lasting ID that any service trusting openAgent can check. Let each service choose how much checking it needs. Say plainly what was and was not checked.

**Outside scope.** Granting access, rating safety or skill, dispatching work, a public directory of agents, IDs for people, hosting, and any real issuance.

## Decisions

### 1. Give each part one job

| Part | Job | Does not |
| --- | --- | --- |
| openAgent registry | Issues IDs and keeps the official record, including the baseline | Run the checks or grant access |
| openWallet | Holds the agent's ID and key | Keep the register |
| openMFA | Runs the tests and checks, and signs the results | Keep agent records |
| Owner | Signs one copy out at a time and reports check-in. Keeps work history, lessons and client information. | Mark its own agent as checked |
| Service | Chooses the level it needs and decides what the agent may do | Read a baseline |

**Settled:** this split, and the registry as a separate part of openAgent with its own storage and access rules.

**Recommended:** a separate PostgreSQL database with its own service role and backups. Tower and Rooms share a database because a message and its delivery request must commit together. The registry has no such need. It also has to remember retired IDs forever, which calls for a different recovery plan.

An [earlier openMFA design note](https://github.com/opensoft/openMFA-spec/blob/d88c70e1716276da0272275cd559de20c9a3f325/ideation/brainstorm/openmfa-agent-authentication.md) places certifier and certification records in openWallet's event log. The newer direction makes openAgent the official record, so that note needs updating upstream. openWallet's log could still serve as an outside witness to the registry's history.

### 2. Name the agent, not its wallet

An agent ID names the agent by **issuer plus local ID**. The pair is unique and never reused, so no separate global number is needed.

When openAgent issues directly, two owners could both ask for `W-17`. The local ID therefore starts with the owner's registered name, as in `openagent / example-works.W-17`. The owner's name can be part of the ID because a new owner always means a new ID. **Recommended.**

The wallet proves the ID. It is not the identity. openWallet's [core rules](https://github.com/opensoft/openWallet-spec/blob/f32c695d6cbd05c54b4e0de20deb9b58b832483b/openspec/specs/openxwallet/spec.md) already say that a wallet identifier never becomes a subject identifier, and that a subject must resolve without a wallet. Replacing a key or a wallet therefore leaves the agent ID unchanged.

| Event | Agent ID | Status |
| --- | --- | --- |
| New machine, name, key or wallet | Same | Recommended |
| New verified version, or a career change | Same | Settled for career change, recommended for versions |
| New owner | New, with a link to the earlier ID | Settled |
| A copy set up to live separately | New, with a link to the original | Settled |

openWallet's [agent profile](https://github.com/opensoft/openWallet-spec/blob/f32c695d6cbd05c54b4e0de20deb9b58b832483b/openspec/specs/openxwallet-agent-profile/spec.md) treats a changed agent as a different agent and revokes its grants. A lasting agent needs a new holder type whose wallet continues while its grants still depend on the latest verified version. That is an upstream proposal. The existing agent type should stay as it is.

### 3. Record a baseline before the first ID

```mermaid
sequenceDiagram
    participant O as Owner
    participant R as openAgent registry
    participant M as openMFA
    participant A as Agent and its wallet
    O->>R: Apply for an ID with proof of authority
    R->>M: Start the required test set
    M->>A: Prove the wallet key, then answer fresh questions
    A-->>M: Signed answers
    M->>M: Build and sign the baseline
    M-->>R: Signed baseline, with no copy kept
    R->>R: Commit the record and issue the ID together
    R-->>A: Agent ID, held in the wallet
```

**Settled:** no ID is issued until the agent completes the required tests. The tests set the baseline and are not a grade.

**The starter test set does not exist yet**, so it comes first. Recommended shape:

- Keep it small and versioned. Every baseline names the test set version that produced it.
- Start with two kinds of question: free choices with no right answer, and made-up situations where the agent's own rules decide the response. Add tool use when it can be tested harmlessly.
- Repeat each kind with fresh wording, because one answer says little about a pattern. Set the number of repeats from measurements.
- Finish as **complete** or **incomplete**, with no score and no pass mark. An incomplete run issues nothing.
- Let openMFA own the questions and keep them private. The registry stores only the version and the baseline.

Only openMFA can read a baseline, and only during a test or check. The registry stores it sealed to openMFA and signed by openMFA, so registry operators can neither read it nor change it unnoticed.

### 4. Let each service choose a level

| Level | What it checks | First version |
| --- | --- | --- |
| 1 | The ID is genuine and the agent's wallet key answers | Yes |
| 2 | Level 1, plus the ID is active and this is the signed-out copy | Yes |
| 3 | Level 2, plus the setup matches the verified version | Later |
| 4 | Level 2, plus a live challenge matches the baseline | Measured only |

**Settled:** the four checks, and that services rely only on the first two for now. **Recommended:** levels 3 and 4 always include level 2. A perfect copy that also holds the key could pass everything except the sign-out check.

```mermaid
sequenceDiagram
    participant S as Service
    participant R as openAgent registry
    participant M as openMFA
    participant A as Agent and its wallet
    A->>S: Present agent ID
    S->>R: Check this ID at level 2
    R->>M: Run the check with the current record
    M->>A: Random message naming this service
    A-->>M: Signature from the wallet key
    M->>M: Verify signature, status and sign-out
    M-->>R: Signed result
    R-->>S: Signed result
    S->>S: Decide what to allow
```

The key check uses **signing**. The wallet signs a random message that names the service, and openMFA verifies it with the public key in openAgent's record. Nothing is encrypted or decrypted. This reuses openWallet's ratified [key possession profile](https://github.com/opensoft/openWallet-spec/blob/f32c695d6cbd05c54b4e0de20deb9b58b832483b/openspec/changes/add-challenge-proof-runtime/specs/wallet-challenge-proof/spec.md) and openMFA's ratified [challenge and receipt profile](https://github.com/opensoft/openMFA-spec/blob/5e20a6b862b506de929a9793b53d0f4578adeb66/openspec/changes/add-challenge-receipt-core/specs/mfa-challenge-receipt/spec.md), which limits a receipt to 60 seconds. That receipt covers possession only, so level 2 needs an openMFA change.

The result names the agent ID, the service, the time, the expiry, each check that ran with its outcome, and each check that did not run. It carries no baseline, score or test question.

A service could also verify the issuer's signature and the wallet key by itself, without calling openAgent. The ratified possession profile accepts keys only from a trusted registry, so this offline check waits for an upstream decision. It would never show current status.

### 5. Report sign-out honestly

One copy of an agent is active at a time. The wallet's main key stays off the node where the copy runs.

1. The owner signs a copy out. The main key authorizes a short-lived **copy key**.
2. The owner reports the sign-out. The registry makes that copy key current and advances the sign-out number.
3. The owner confirms the sign-out at regular intervals until it reports check-in.

| What the registry knows | Level 2 answer |
| --- | --- |
| ID active, sign-out confirmed recently, copy key matches | Passed |
| ID active, but the owner's reports have stopped | **Status unknown** |
| Checked in, replaced by a newer sign-out, or copy key expired | Refused |
| ID suspended, expired or retired | Refused |

Level 1 does not ask which copy is answering. An older copy can still pass it until its copy key expires or is revoked, so level 1 suits only low-risk uses. An ID that openAgent knows is suspended, expired or retired passes at no level.

Unknown never counts as active. The service decides what to do with an unknown result, and the registry never upgrades it. **Settled:** one active copy at a time, signed out by the factory, with the main key kept off the node and a short-lived key for the running copy. **Recommended:** the reporting duty, the unknown answer and the limits on level 1.

### 6. Keep one ID across versions

Each verified version gets a new baseline under the same ID. The registry accepts one only when the owner requests it, the agent passes level 2 first, and openMFA signs the result. Until then the record still names the last verified version. Earlier baselines stay in the history and are no longer current.

A baseline mismatch opens a review. It never suspends or retires an ID by itself, because the error rates of these comparisons are unknown. **Recommended.**

### 7. End IDs deliberately

- **Expiry.** Every ID has an end date. Renewal needs an active record and a fresh key check, not a new set of tests.
- **Suspension.** The owner or the issuer can suspend an ID at once, for example after a lost key. An authorized review can lift it.
- **Retirement.** Permanent. The issuer and local ID pair stays reserved forever.

The master signing key stays offline and only signs shorter-lived issuing keys. Lifetimes are open questions.

### 8. Keep IDs separate from permission

An agent ID says who the agent is. It never says what the agent may do. It grants no room, session, assignment, tool or job, and a checked ID in a message still authorizes no work. agentTower keeps its own session registration and proof. Letting Tower consider a check result would be a separate change.

## Later: accredited organizations and federation

The first version issues IDs directly from openAgent. The record names its issuer from the start, so these rules can follow without a new format.

| Rule | Status |
| --- | --- |
| An organization accredited by openAgent can issue IDs | Settled |
| An accredited organization can issue only under its own name | Recommended. A [proposed openWallet change](https://github.com/opensoft/openWallet-spec/blob/f32c695d6cbd05c54b4e0de20deb9b58b832483b/openspec/changes/add-trust-anchors-and-machine-holders/specs/openxwallet/spec.md) limits issuers in the same way. |
| A certified organization may run its own registry, and openMFA can check against it | Settled |
| An ID held only in an organization's registry works in that organization, in systems that respect it and in systems federated with it | Settled |
| An agent registered with openAgent is recognized anywhere that trusts openAgent | Settled |
| Federation does not extend to a partner's partners | Recommended |
| An agent may hold both kinds of ID, and the openAgent one needs its own fresh baseline | Recommended |

For example, Example Clinic East keeps its own registry. Its partners accept those IDs, and Example Clinic West does not. If the same agent is registered with openAgent, both clinics can recognize it. Each still decides what the agent may do.

## Risks / Trade-offs

| Risk | Response and what remains |
| --- | --- |
| A test set is mistaken for a safety approval | Results never contain a grade. Documentation says what a baseline is for. |
| Someone copies an agent together with its current copy key | Short key lifetimes and a non-exportable key where the node supports one. Levels 1 and 2 cannot tell two holders of the same key apart. |
| openAgent changes a record it also signs | openMFA signs baselines, owners keep signed copies, and history is append-only. An accredited issuer adds an independent signature. A directly issued ID has none, so an outside witness is an open question. |
| An owner stops reporting | The answer becomes unknown, never active. |
| A restored backup brings back a retired ID or an old sign-out | Stop issuing and pass no check until history is reconciled. |
| A registry outage blocks services | Each service sets its own fallback. openAgent never returns a stale pass. |
| Checks reveal where an agent is used | Keep check logs restricted and short-lived, with no public search or directory. |

## Migration Plan

1. Agree on this proposal, then open the openMFA and openWallet proposals.
2. Build the registry in isolation with synthetic owners, agents and signing keys.
3. Demonstrate levels 1 and 2, recovery and refusal cases. Run the starter test set on synthetic agents.
4. Seek separate approval to measure baselines and live challenges on the project's own agents.
5. Seek separate approval for any real ID, including key custody and hosting.

**Rollback:** stop issuing and answer unknown. Keep the history, the reserved IDs and the ability to retire. Rooms and Tower continue unaffected.

## Open Questions

- What should this part be called? AgentTower already has a local agent registry, so "agentRegistry" could confuse readers.
- How does openAgent confirm who an owner is before accepting its registered name?
- Who keeps the offline master key, and who can use it?
- How long should an ID, an issuing key and a copy key last, and how often must an owner confirm a sign-out?
- Which questions belong in the starter test set, and how is it updated without losing older baselines?
- How often do live challenges reject the right agent or accept the wrong one? No prototype exists.
- Must the registry's history have an outside witness before the first real ID?
- What must an organization show to become accredited, and who can withdraw it?
- Does an ID from an accredited organization always go into openAgent's registry, or only when its owner asks?
