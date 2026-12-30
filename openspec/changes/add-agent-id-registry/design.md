# Agent ID registry design

**Ratified for implementation and isolated testing.** It includes the [changes approved on 2026-12-29](alignment.md) that match it to openMFA and openWallet. [Decision](ratification.md) · [Proposal](proposal.md) · [Requirements](specs/agent-id-registry/spec.md) · [Tasks](tasks.md)

## Context

openAgent today has two parts. agentTower finds a running session, and agentRooms keeps conversations. Neither can tell an outside service that an agent is the one its ID names.

This design adds a third part, **agentRegistrar**. The project owner settled its main choices on 2026-12-27, the remaining recommendations on 2026-12-28 and the [later changes](alignment.md) on 2026-12-29, so every choice marked **Settled** is agreed. The [decision record](ratification.md) says what the ratification covers. What is still undecided is under [Open Questions](#open-questions).

### Words used here

| Term | Meaning |
| --- | --- |
| **agentRegistrar** | The part of openAgent that issues agent IDs and keeps the agent ID registry. "The registry" below means this part and its records. AgentTower's local agent registry is something else. |
| **Organization** | A registered owner of agents, with a unique short name and a legal record behind it |
| **Agent name** | The organization's short name plus the agent's own name, such as `example-works/W-17` |
| **Agent number** | A permanent number that only one agent ever has, such as `10427` |
| **Agent ID** | A signed statement that ties an agent's name and number to its main key, its issuer and an expiry date |
| **Main key** | The key in the agent's wallet that stands for the agent. It only authorizes copy keys. |
| **Copy key** | A short-lived key for one running copy, authorized by the main key. It answers checks. |
| **Agent record** | openAgent's official entry for that agent: status, keys, versions, baselines and sign-outs |
| **Baseline** | The agent's recorded answers to the required tests, used to recognize it later |
| **Owner** | The organization accountable for the agent, such as the factory that runs it |
| **Sign-out** | The owner's statement that one running copy is the authorized one for now |
| **Status statement** | The registry's signed answer to openMFA about an agent's ID and sign-out at one moment |
| **Session registration** | agentTower's record that a session is present. It is separate from an agent ID. |

## Goals / Non-Goals

**Goals.** Give an agent one lasting ID that any service trusting openAgent can check. Let each service choose how much checking it needs. Say plainly what was and was not checked.

**Outside scope.** Granting access, rating safety or skill, dispatching work, a public directory of agents, IDs for people, hosting, and any real issuance.

## Decisions

### 1. Give each part one job

| Part | Job | Does not |
| --- | --- | --- |
| agentRegistrar | Issues IDs and keeps the official record, including the baseline | Run the checks or grant access |
| openWallet | Holds the agent's ID and keys | Keep the register |
| openMFA | Runs the tests and checks, and signs the results | Keep agent records |
| Owner | Signs one copy out at a time and reports check-in. Keeps work history, lessons and client information. | Mark its own agent as checked |
| Service | Chooses the level it needs and decides what the agent may do | Read a baseline |

**Settled:** this split, the name agentRegistrar, and a separate part of openAgent with its own storage and access rules. It gets its own PostgreSQL database, service role and backups. Tower and Rooms share a database because a message and its delivery request must commit together. The registry has no such need. It also has to remember retired IDs forever, which calls for a different recovery plan.

An [earlier openMFA design note](https://github.com/opensoft/openMFA-spec/blob/d88c70e1716276da0272275cd559de20c9a3f325/ideation/brainstorm/openmfa-agent-authentication.md) places certifier and certification records in openWallet's event log. The newer direction makes openAgent the official record, so that note needs updating upstream. The blockchain part of that log is reused in [decision 9](#9-let-anyone-check-the-history).

### 2. Give each agent a name and a number

| Part | Example | Rule |
| --- | --- | --- |
| Organization | `example-works` | A short name that no other organization can use. Behind it, openAgent keeps a legal record that must be unique too. |
| Agent name | `example-works/W-17` | Each organization runs its own names and must not repeat one. openAgent refuses a repeat. |
| Agent number | `10427` | Assigned by openAgent once and never reused. People can use the short form. |
| Full number | `1.3.6.1.4.1.32473.1.10427` | The form systems exchange. It cannot clash with a number from any other registry. |

**Settled:** both the name and the number, unique organization names backed by a legal record, and a short number with the full form behind it.

**The legal record. Settled.** It holds the organization's full legal name, the county, state and country where it is registered, and its registration number there. The place and number together identify the organization. A mailing address does not, because a company can be registered in one state and receive mail in another. Two companies with the same legal name can therefore both register, each with its own short name.

The organization supplies its official registration record. A reviewer at openAgent compares it with the public register before accepting the organization, and the registry records who checked it and when. This proves that the organization exists. It does not prove that the applicant may act for it, which is still an open question.

The full number is an object identifier, a public numbering scheme. It contains a free [company number from IANA](https://www.iana.org/assignments/enterprise-numbers/), which gives that company its own range under [RFC 9371](https://www.rfc-editor.org/rfc/rfc9371.html#section-1.1). `32473` is [reserved for examples](https://www.rfc-editor.org/rfc/rfc5612.html) and must be refused in real use. Systems store the full number as text, because software can round a long number.

**Settled:** Opensoft requests its own company number for this. IANA lets the listed organization update its name and contact later, but the number inside existing agent numbers cannot change. IANA also suggests holding one company number and dividing it internally, so Opensoft keeps a list of its branches and gives one to openAgent.

A company number proves nothing by itself, because anyone can write one down. Trust comes from openAgent's signature on the ID and from a check.

**Also settled:**

- Where a country has no county or state, use the closest official place of registration.
- If an organization changes its short or legal name, its agents keep their numbers. The old short name stays reserved.
- An agent known only inside one organization's registry has a name but no number. It gets a number when it registers with openAgent.

The wallet proves the ID. It is not the identity. openWallet's [core rules](https://github.com/opensoft/openWallet-spec/blob/f32c695d6cbd05c54b4e0de20deb9b58b832483b/openspec/specs/openxwallet/spec.md) already say that a wallet identifier never becomes a subject identifier, and that a subject must resolve without a wallet. Replacing a key or a wallet therefore leaves the name and number unchanged.

**Existing registries reviewed on 2026-12-26.** None was a ready fit for private agents that need one number everywhere.

| Registry | What it gives an agent | Why it is not enough here |
| --- | --- | --- |
| [AIBSN](https://www.aibsn.org/faq.html) | A paid code in a public registry run by one company | Anyone can check that a code exists. Useful later as an optional public listing. |
| [Agent Name Service](https://www.linuxfoundation.org/press/linux-foundation-welcomes-agent-name-service-to-bring-verifiable-identity-and-discovery-to-ai-agents) | A name based on an internet domain | Suits agents with a public address. Many agents have none. |
| [NANDA Index](https://nandaindex.org/) | A way to find agents across directories | Finds agents. It does not number them. |
| [ERC-8004](https://eips.ethereum.org/EIPS/eip-8004) | A number inside one blockchain registry | On its own, the number repeats across chains and registries. |

This is what happens to the name and number when something changes.

| Event | Name and number |
| --- | --- |
| New machine, key or wallet | Same. A new main key needs a new ID that names it. |
| New verified version, or a career change | Same |
| New owner | New, with a link to the earlier number. The earlier ID is retired. |
| A copy set up to live separately | New, with a link to the original |

openWallet's [agent profile](https://github.com/opensoft/openWallet-spec/blob/f32c695d6cbd05c54b4e0de20deb9b58b832483b/openspec/specs/openxwallet-agent-profile/spec.md) treats a changed agent as a different agent and revokes its grants. A lasting agent needs a new holder type whose wallet continues while its grants still depend on the latest verified version. openWallet's [draft proposal](https://github.com/opensoft/openWallet-spec/blob/7391db3cf333f1553cfad8c67b6e0e5776a330be/openspec/changes/add-lasting-agent-wallet/proposal.md) adds one and leaves the existing agent type as it is.

**Settled:** retire the earlier ID when an agent gets a new owner. Its wallet ends then, so the ID could no longer pass a check anyway.

### 3. Record a baseline before the first ID

```mermaid
sequenceDiagram
    participant O as Owner
    participant R as openAgent registry
    participant M as openMFA
    participant A as Agent and its wallet
    O->>R: Apply with proof of authority, the main key and a first copy key
    R->>M: Start the required test set with that copy key
    M->>A: Prove the copy key, then answer fresh questions
    A-->>M: Signed answers
    M->>M: Build, seal and sign the baseline
    M-->>R: Sealed baseline
    R->>R: Assign the number, commit the record and issue the ID
    R-->>M: Stored
    M->>M: Delete its copy
    R-->>O: Agent ID, number and baseline reference
    O->>A: Store the ID in the wallet
```

**Settled:** no ID is issued until the agent completes the required tests. The tests set the baseline and are not a grade.

**The starter test set does not exist yet**, so it comes first. Its shape is settled:

- Keep it small and versioned. Every baseline names the test set version that produced it.
- Start with two kinds of question: free choices with no right answer, and made-up situations where the agent's own rules decide the response. Add tool use when it can be tested harmlessly.
- Repeat each kind with fresh wording, because one answer says little about a pattern. Set the number of repeats from measurements.
- Finish as **complete** or **incomplete**, with no score and no pass mark. An incomplete run issues nothing.
- Let openMFA own the questions and keep them private. The registry stores only the version and the baseline.

Only openMFA can read a baseline, and only during a test or check. The registry stores it sealed to openMFA and signed by openMFA, so registry operators can neither read it nor change it unnoticed. Beside it, the registry keeps the newest lock, a separate signed record that lets only openMFA open the baseline. openMFA keeps its sealed copy only until the registry confirms storage or the run's deadline passes. One lost reply then does not force a full retest.

The application needs a copy key because the main key never answers a test or a check. The main key signs the copy key's authorization, and the registry verifies that signature. **Settled:** the first copy key becomes the agent's first sign-out when the ID is issued.

### 4. Let each service choose a level

| Level | What it checks | First version |
| --- | --- | --- |
| 1 | The ID is genuine and active, and one of the agent's unexpired copy keys answers | Yes |
| 2 | Level 1, plus this is the signed-out copy | Yes |
| 3 | Level 2, plus the setup matches the verified version | Later |
| 4 | Level 2, plus a live challenge matches the baseline | Measured only |

**Settled:** the four checks, that services rely only on the first two for now, and that levels 3 and 4 always include level 2. A perfect copy that also holds the key could pass everything except the sign-out check.

```mermaid
sequenceDiagram
    participant S as Service
    participant R as openAgent registry
    participant M as openMFA
    participant A as Agent and its wallet
    A->>S: Present agent ID
    S->>R: Check this ID at level 2, with my reference
    R->>M: Start the check
    M->>A: Random message naming this service
    A-->>M: Signature from the copy key
    M->>M: Verify the ID and signature
    M->>R: What is the status now?
    R-->>M: Signed status statement
    M-->>R: Signed result
    R-->>S: Signed result
    S->>S: Decide what to allow
```

The key check uses **signing**. The wallet signs a random message that names the service, and openMFA verifies it with the public key in openAgent's record. Nothing is encrypted or decrypted. This reuses openWallet's ratified [key possession profile](https://github.com/opensoft/openWallet-spec/blob/f32c695d6cbd05c54b4e0de20deb9b58b832483b/openspec/changes/add-challenge-proof-runtime/specs/wallet-challenge-proof/spec.md) and openMFA's ratified [challenge and receipt profile](https://github.com/opensoft/openMFA-spec/blob/5e20a6b862b506de929a9793b53d0f4578adeb66/openspec/changes/add-challenge-receipt-core/specs/mfa-challenge-receipt/spec.md), which limits a receipt to 60 seconds. That receipt covers possession only, so level 2 needs an openMFA change, now in a [draft proposal](https://github.com/opensoft/openMFA-spec/blob/a2ec76b6bfdbfb1f9f07f436939369618363d45b/openspec/changes/add-agent-baselines-and-checks/proposal.md).

**Status comes last.** An agent can take up to two minutes to answer. If the registry gave its status first, openMFA could pass an agent that was suspended in the meantime.

The result names the outcome, the level, the agent's name and number, the service, the service's own reference, the time and the expiry. It lists each check that ran, with its outcome and whether openMFA checked it or the registry stated it, and each check that did not run. It carries no baseline, score or test question. A refused check has no signed result, so nobody can mistake a signed refusal for a pass.

**How a service is named.** The agent's wallet signs only if the message names the service it is really connected to. Both sides must therefore use the same name.

**Settled:**

- Use the service's domain name, which its connection already proves. The registry verifies the name before the first check.
- Do not serve a service without a verified name until there is a safe way to name one.
- When the registry needs a check for itself, for example for a renewal, it names itself as the service.

**Checking without openAgent comes later. Settled.** A service could verify the issuer's signature and the agent's signature by itself. The ratified possession profile accepts keys only from a trusted registry, so this needs an openWallet change first. It would never show current status. In the first version every check goes through openAgent.

### 5. Report sign-out honestly

One copy of an agent is active at a time. The wallet's main key stays off the node where the copy runs.

1. The owner signs a copy out. The main key authorizes a short-lived **copy key** and gives the sign-out a higher number than any before. A copy that runs longer than its key needs a fresh one, with its own authorization and number.
2. The owner reports the sign-out. The registry verifies the authorization and makes that copy key current.
3. The owner confirms the sign-out at a set interval, every 15 minutes in tests, until it reports check-in. After two confirmations in a row are missed, the answer becomes unknown.
4. At check-in the copy key ends, even if it had time left.

| What the registry knows | Level 2 answer |
| --- | --- |
| ID active, sign-out confirmed in time (within 30 minutes in tests), copy key matches | Passed |
| ID active, but two confirmations in a row were missed | **Status unknown** |
| Checked in, replaced by a newer sign-out, or copy key expired | Refused |
| ID suspended, expired or retired | Refused |

Level 1 does not ask which copy is answering. An older copy that was not checked in can still pass it until its copy key expires, so level 1 suits only low-risk uses. An ID that openAgent knows is suspended, expired or retired passes at no level.

Unknown never counts as active. The service decides what to do with an unknown result, and the registry never upgrades it. **Settled:** one active copy at a time, signed out by the factory, with the main key kept off the node, a short-lived key for the running copy, an unknown answer when reports stop, and the limits on level 1.

### 6. Keep one ID across versions

Each verified version gets a new baseline under the same name and number. The registry accepts one only when the owner requests it, the agent passes level 2 first, and openMFA signs the result. Until then the record still names the last verified version. Earlier baselines stay in the history and are no longer current.

Permissions in the agent's wallet depend on its latest verified version, so the wallet must know which version that is. **Settled:** the owner sends a fingerprint of the agent's declared setup with each version. The registry records it as the owner's statement and returns a reference to the new baseline. Neither one proves the setup, which stays a level 3 check for later.

A baseline mismatch opens a review. It never suspends or retires an ID by itself, because the error rates of these comparisons are unknown. **Settled.**

### 7. End IDs deliberately

- **Expiry.** Every ID has an end date. Renewal needs an active record and a fresh key check, not a new set of tests.
- **Suspension.** The owner or the issuer can suspend an ID at once, for example after a lost key. An authorized review can lift it. The registry tells the owner, who then suspends the agent's wallet too. A suspension never waits for that notice.
- **Key replacement.** A new main key ends the old one, its copy keys and the ID that names it. The new ID keeps the name, number and status.
- **Retirement.** Permanent. The name and number stay reserved forever.

The master signing key stays offline and only signs shorter-lived issuing keys. An issuing key signs new IDs until its lifetime ends. After that it signs nothing, but the IDs it already signed can still be checked until they expire.

**Settled:** a new main key proves itself by signing a copy key authorization, which the registry verifies. It never answers a check. A lost key can then be replaced while the ID is suspended and no check can pass.

**Settled for tests.** These are starting values and stay adjustable. Real IDs need their own approved values.

| Setting | Value in tests |
| --- | --- |
| Agent ID | 1 year |
| Issuing key | 90 days |
| Copy key | 24 hours |
| Sign-out confirmation | Every 15 minutes, unknown after two in a row are missed |

### 8. Keep IDs separate from permission

An agent ID says who the agent is. It never says what the agent may do. It grants no room, session, assignment, tool or job, and a checked ID in a message still authorizes no work. agentTower keeps its own session registration and proof. Letting Tower consider a check result would be a separate change.

### 9. Let anyone check the history

When openAgent issues an ID and also keeps its record, nobody outside could tell if that record were quietly changed. A public blockchain fixes that. The registry adds every change to a history that only grows, then publishes a **fingerprint** of the whole history. Changing any past entry would change the fingerprint.

```mermaid
flowchart LR
    change["Change to a record"] --> history["Registry history<br/>private, only grows"]
    history --> print["Fingerprint<br/>no names or numbers"]
    print -->|"Within seconds"| kaspa["Kaspa"]
    print -->|"Daily and monthly"| bitcoin["Bitcoin"]
    history -->|"Signed copy and proof"| owner["Owner"]
```

- **What is covered.** Organizations registered or renamed, IDs issued, renewed, suspended or retired, keys replaced, baselines added, and copies signed out or checked in.
- **What goes on the chain.** Only the fingerprint, the history's length and a format marker. Never a name, number, key, baseline or legal record.
- **Why two chains.** The design note reports that Kaspa confirms in seconds, but that its ordinary nodes discard old data after about a day. Daily and monthly commitments on Bitcoin keep the proof. These facts need rechecking before the build.
- **What an owner gets.** A signed copy of each entry about its agents, with a proof that the entry is under a published fingerprint.
- **What it does not do.** It shows that history was not rewritten. It cannot show that an entry was right when it was made, and it does not answer whether an ID is active now.

A missed or delayed write never holds up a suspension and never makes an ID active. The registry records the gap and tries again.

This reuses the [blockchain log design](https://github.com/opensoft/openWallet-spec/blob/d08d445246149792b6e9e75e7b45c6a59dc311d2/ideation/brainstorm/wallet-event-log-and-anchors.md) that the project owner chose for openWallet on 2026-12-09. That design is a brainstorm and nothing is built. openAgent keeps its own history and should share openWallet's log format, writer and checking tool instead of building a second set.

**Settled:** use blockchain, and start with fingerprints of the history. Putting each agent's current status on the chain stays a later pilot. Test with recorded data and test networks first. Live writes must work before the first real ID, after a review of who holds the fee money and which laws apply.

## Later: accredited organizations and federation

**Settled:** only openAgent issues IDs in the first version. Each ID names its issuer from the start, so these settled rules can follow without a new format:

- An organization accredited by openAgent can issue IDs.
- An accredited organization can issue only for its own agents, under its own name. A [proposed openWallet change](https://github.com/opensoft/openWallet-spec/blob/f32c695d6cbd05c54b4e0de20deb9b58b832483b/openspec/changes/add-trust-anchors-and-machine-holders/specs/openxwallet/spec.md) limits issuers in the same way.
- A certified organization may run its own registry, and openMFA can check against it.
- An ID held only in an organization's registry works in that organization, in systems that respect it and in systems federated with it.
- An agent registered with openAgent is recognized anywhere that trusts openAgent.
- Federation does not extend to a partner's partners.
- An agent may hold both kinds of ID, and the openAgent one needs its own fresh baseline.

For example, Example Clinic East keeps its own registry. Its partners accept those IDs, and Example Clinic West does not. If the same agent is registered with openAgent, both clinics can recognize it. Each still decides what the agent may do.

## Risks / Trade-offs

| Risk | Response and what remains |
| --- | --- |
| A test set is mistaken for a safety approval | Results never contain a grade. Documentation says what a baseline is for. |
| Someone copies an agent together with its current copy key | Short key lifetimes and a non-exportable key where the node supports one. Levels 1 and 2 cannot tell two holders of the same key apart. |
| openAgent changes a record it also signs | Published fingerprints and owners' signed copies make the change visible. openMFA also signs each baseline. |
| A blockchain is unavailable, or its rules or costs change | Checks keep working because they never read the chain. Two chains are used, and the writer sits behind a small interface so that one can be replaced. |
| Two organizations have the same legal name | Tell them apart by place of registration and registration number, never by spelling alone. Hold an unclear case for review. |
| Someone applies in the name of a company it does not represent | A public registration record cannot rule this out. Settle how an applicant proves its authority before any real ID. |
| An owner stops reporting | The answer becomes unknown, never active. With the test values, a copy can still pass level 2 for up to 30 minutes after the last confirmation. |
| A restored backup brings back a retired ID or an old sign-out | Stop issuing until history is reconciled. Give openMFA no status, so that no check passes and no result is signed. |
| A registry outage blocks services | Each service sets its own fallback. openAgent never returns a stale pass. |
| Checks reveal where an agent is used | Keep check logs restricted and short-lived, with no public search or directory. |

## Migration Plan

1. Open the openMFA and openWallet proposals.
2. Build the registry in isolation with synthetic owners, agents and signing keys.
3. Demonstrate levels 1 and 2, recovery and refusal cases. Run the starter test set on synthetic agents.
4. Seek separate approval to measure baselines and live challenges on the project's own agents.
5. Seek separate approval for any real ID, including key custody, lifetimes, the IANA company number, live blockchain writes and hosting.

**Rollback:** stop issuing and answer unknown. Keep the history, the reserved IDs and the ability to retire. Rooms and Tower continue unaffected.

## Open Questions

None of these blocks building the registry in isolation with synthetic agents.

- How does an applicant prove that it may act for an organization?
- How does an organization with no public registration, such as some government bodies, prove its legal record? What happens when a company moves its registration to another place?
- Who keeps the offline master key, and who can use it?
- How is a service named when it has no domain name that its connection can prove?
- Which lifetimes and confirmation interval should real IDs use, once tests show how the starting values behave?
- Which questions belong in the starter test set, and how is it updated without losing older baselines?
- How often do live challenges reject the right agent or accept the wrong one? No prototype exists.
- Who holds the money for blockchain fees, and what legal review do live writes need?
- What must an organization show to become accredited, and who can withdraw it?
- Does an ID from an accredited organization always go into openAgent's registry, or only when its owner asks?
