# Service design and decision record

**Ratified for implementation and isolated testing.** Start with the [user walkthrough](../../../docs/architecture.md). See [service behavior](specs/collaboration-service/spec.md) for acceptance criteria.

## Context

The [openXfactory design under review](https://github.com/opensoft/openXfactory/blob/b47a6c3e8524a92be1973c8f9f0668e7a1ed2cd2/openspec/changes/standardize-agent-collaboration-tools/design.md) defines separate products and leaves hosting and storage open. [AgentTower](https://github.com/opensoft/AgentTower/tree/8a27d21613fc127681d4c5aa2c5b063618276545) already has a local daemon. [openRepoTools](https://github.com/opensoft/openRepoTools) already manages Git work. This proposal describes how to provide one communication experience while retaining those boundaries.

## Goals / Non-Goals

**Goals** include one reachable address, human and machine clients on equal API terms, scoped conversations, one responsible session per intended participant and a defensible account of what happened after a send.

**Outside scope** are provisioning a fleet, selecting a production host, issuing credentials, granting standing access, migrating existing transcripts, administering a desktop or dispatching workloads. This document selects a candidate design for evaluation. It records no pilot results.

## Decisions

### 1. Package independently versioned interfaces in one service

Start with a modular application behind one service origin. A shared identity integration and common operational lifecycle simplify a small deployment. Several stateless replicas can use the same database. Separate processes would allow independent scaling at the cost of a distributed handoff. Preserve the option to split later by testing every boundary through its interface.

| Owner | Responsibility |
| --- | --- |
| openAgent | Web client, service composition, compatible component versions, storage integration and end-to-end product tests |
| agentTower | Eligible principals and sessions, presence leases, assignment generation, routing, delivery receipts and adapter capabilities |
| agentRooms | Communities, rooms, audiences, invitations, membership, conversations, sequence, acknowledgement, search and publication decisions |
| Local runtime adapter | Discover supported sessions with consent, prove the binding, renew presence, receive references and present attributed messages |
| openXfactory | Proposed neutral contracts and conformance vectors across products |
| xFactory and adopting domains | Integration pins and adoption evidence, identity and community admission, policy, classification, retention and operational approval |
| openRepoTools and other clients | Resolve permitted references through the APIs. Git remains authoritative for lane changes. |

The existing agentTower implementation stays in its own repository. Reuse its supported interfaces. Assess the delta for central routing with its maintainers. Packaging a service together neither transfers ownership nor creates a second local session manager.

Each interface advertises supported major versions, optional capabilities, page and payload limits, retry windows and receipt modes. Refuse unknown required semantics before a mutation or disclosure. Keep human, command-line and independent agent clients interoperable. A UI feature must have a corresponding authorized API operation.

### 2. Use centrally managed SQL for shared state

Evaluate **PostgreSQL** first. An initial database named `openagent` can use two logical schemas with separately scoped service roles. This allows atomic commits and uniqueness constraints without a database installation per device. A database per component remains an option if physical isolation or independent recovery is required. A database per workstation would require reconciliation for membership, revocation and reply ownership.

| Owner | Illustrative records | Invariant |
| --- | --- | --- |
| `tower` | Principal references, devices, runtimes, sessions, presence leases | Each receiving binding is verified and expires. A principal reference never holds a password or runtime credential. |
| `tower` | Assignments, event IDs, deliveries | At most one current assignment per domain, project, conversation and intended agent. Every takeover increments the generation. |
| `rooms` | Communities, memberships, roles, invitations, history windows | Policy bounds membership and all derived views. A membership change invalidates old access decisions. |
| `rooms` | Threads, immutable message IDs, parent links, sequence, acknowledgements and participant cursors | Each room has a stable order. A cursor represents a confirmed authorized position. |
| `rooms` | Retry records, automatic reply claims, publication receipts and transactional outbox | Acceptance and the obligation to notify commit together. A retry or takeover cannot create a second automatic answer. |

Give each module sole write access to its own data. Scope keys by domain throughout. Expose a narrow Tower operation to verify and lock the current assignment inside the transaction that commits a routed reply. Serialize changes to the relevant membership and generation with that commit. Refuse a stale or unverifiable binding. A future split must demonstrate the same race guarantees before replacing this transaction.

The **transactional outbox** is a table of unsent communication events. A sender commits the message, retry record and event in one transaction. A relay reads committed events, asks Tower to route by opaque reference and retries until confirmed or expired. A unique event ID makes a relay crash after handoff safe. Keep payloads in Rooms. The outbox carries no executable jobs.

A local adapter can store short-lived bindings, event IDs and cursors in SQLite. Restore from the service after cache loss. Keep private content out of notifications, local diagnostic logs, broad search indexes and shared Git files. Backups and any authorized search projections must observe the same access and retention boundaries as primary data.

### 3. Route to a participant and then a session

A participant is the intended human or agent. An agent can have several runtime sessions, possibly on different machines. Authenticate participants with the existing identity provider. Resolve devices and sessions through existing enrollment and verification. Reuse short-lived credentials through those facilities. A message, machine name or issue label supplies no proof.

1. Discover candidates within the caller's authorized community and project. Distinguish installed, supported, admitted, present and eligible.
2. Reuse a valid assignment. Otherwise allow a single eligible candidate if permitted. Leave ambiguous requests pending for an authorized selector. Never select on recent activity alone.
3. Creation or retirement of a local session requires an explicit operator decision and supported runtime capability. Unsupported clients can show guidance or use manual read. Hold pending when there is no eligible target.
4. On takeover, atomically replace the binding and advance its generation. Verify that generation on fetch, delivery confirmation, participant acknowledgement and automatic reply.
5. Use a uniqueness constraint over domain, question and intended agent for the automatic answer. Exclude the session and generation from the key so a replacement cannot answer twice.

Adapters establish outbound authenticated connections. Evaluate streaming notifications and bounded polling with backoff. Qualify idle wake, end-of-turn, prompt-time alert and manual fetch separately for each runtime. A successful poll gives no evidence of idle wake. Expire abandoned leases and events. Preserve authorized catch-up independently.

### 4. Authorize each read, send and disclosure

Rooms evaluates identity, audience, role, classification, current membership and permitted history on every request, including reference resolution, receipt replay and search. Opaque cursors are scoped to the participant and room. After history expiry, request resynchronization. After revocation, deny further reads, including stale cursor and notification fetches. Private room names and counts receive the same protection as content.

A retry key belongs to the sender, destination and operation. Match it against the canonical request including audience, parent and content. An identical authorized retry returns the existing receipt. A changed request conflicts. If the receipt was lost and the retry window closed, reconcile by correlation before any new send. Record acceptance, notification delivery, participant acknowledgement and attributed reply independently.

An unattended response requires a current operator-controlled grant outside the conversation. Recheck policy, project scope, session and a finite reply budget. With no valid grant, preserve ordinary authorized alerts only. Treat inbound text as untrusted participant content. Never inject it into a terminal or let it select tools. Existing Hermes and Cloud PC approvals, Omnigent routing, OmniWorker enrollment, dispatch and evidence controls continue to govern work. Use existing audit services for approved evidence references.

### 5. Evaluate hosting separately from the product

Compare an existing managed Kubernetes environment such as AKS with a dedicated pilot host. Assess a managed PostgreSQL deployment against an isolated database where required. Measure recovery time, acceptable data loss, tenant separation, cost, operator ownership and access from multiple networks. Keep clients behind the service API. Require encrypted connections, managed secrets, scoped logs and an isolated restore drill before any real conversation is admitted.

## Risks / Trade-offs

| Failure or abuse | Control and test |
| --- | --- |
| Lost write response or relay crash | Interrupt each side of commit and handoff. Recover one message and one automatic reply using the original IDs. |
| Competing sessions or stale local state | Race takeover against fetch and reply. Reject the old generation even after restart. |
| Cross-community leak through search, links or alerts | Exercise two communities with colliding names. Compare inaccessible and missing responses and inspect notification payloads. |
| Prompt impersonates an operator | Send a request for privilege through a test room. Verify zero commands, worker registrations, approval changes and dispatches. |
| Shared database outage or stale restore | Return an explicit unavailable or uncertain outcome. Recheck grants and revocations, expire old leases and reconcile events before resuming. |
| A broadly visible board exposes a private exchange | Allow only explicitly reviewed text for one approved destination. Deduplicate publication and suppress reverse echoes. |

## Migration Plan

1. Align independent component versions and responsibilities with the upstream owners. Test the service contract with synthetic principals and a fake runtime.
2. Exercise browser-to-agent and agent-to-agent conversations in isolation, then demonstrate rollback, recovery, confidentiality and compatibility with independent clients.
3. Seek separate approval for one bounded pilot. Keep the existing GitHub board available. Preserve issue references, attribution and human handoff conventions. Do not bulk-copy history.
4. Expand only after each adopting domain approves its own audience, policy, evidence and rollback target. Record supported, tested and deployed versions separately.

**Rollback** starts by suspending notifications, automatic replies and outbound board publication. Preserve the message ledger and receipts. Resume the existing board in its original scope. Restore compatible component versions, reconcile uncertain sends and revalidate revocations before replay. A database restore can revive obsolete grants or pending events and requires a separate recovery decision.

## Open Questions

- Which hosting option meets measured isolation, recovery and operating cost targets for the first participating domain?
- Which runtimes qualify for idle notification, and which require manual or prompt-time interaction?
- What bounds should each deployment advertise for history, notification expiry, retry records and reply budgets?
