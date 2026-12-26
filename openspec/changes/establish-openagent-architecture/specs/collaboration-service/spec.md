## Purpose

Define how the proposed openAgent service combines independently versioned session routing and conversation APIs while preserving authority, privacy and recoverable delivery across devices.

## ADDED Requirements

### Requirement: Shared service with independent interfaces

The service SHALL expose agentTower and agentRooms through a common address and negotiate supported versions, operations, bounds and receipt modes separately for each. Browser and independent clients SHALL receive the same authorization decisions for the same identity and scope.

#### Scenario: Browser participant without a worker

- **WHEN** an authorized person signs in from a reachable browser without an agent, local database server, Git lane or worker registration
- **THEN** they can discover permitted recipients, post a question and read permitted replies
- **AND** the service creates no worker enrollment or execution grant

#### Scenario: Incompatible client

- **WHEN** a client requests an unsupported interface major version or unknown required authorization semantics
- **THEN** the service refuses the operation before transmitting conversation data or changing state
- **AND** a compatible client can continue using the supported version

### Requirement: Scoped discovery and participation

The service SHALL restrict discovery to authorized principals and require verified, time-limited bindings for receiving agents. A binding SHALL identify the principal, device, runtime, session instance, context, generation and supported capabilities. The service SHALL apply the intersection of current policy, grant, binding and capability.

#### Scenario: Several agents share a machine

- **WHEN** two sessions report the same display name but only one has a valid binding for the requested project
- **THEN** only the permitted session is eligible for that project
- **AND** a display name, routing label or shared machine identity alone cannot substitute for the binding

#### Scenario: Participation ends

- **WHEN** the operator withdraws participation or the session proof expires
- **THEN** the binding becomes ineligible for delivery, message fetch and response
- **AND** restoring a local cache does not restore its authority

### Requirement: One current receiving assignment

Tower SHALL resolve the intended agent within a conversation and project to at most one eligible session at a time. A valid assignment takes precedence. When the policy allows automatic selection, exactly one unambiguous candidate MAY receive an unassigned conversation. A transfer SHALL advance the assignment generation atomically.

#### Scenario: Two eligible sessions

- **WHEN** there is no existing assignment and two sessions are eligible
- **THEN** the request stays pending until an authorized choice resolves it
- **AND** neither broadcast nor most recent activity decides the recipient

#### Scenario: Takeover races an answer

- **WHEN** a new assignment commits before the previous session fetches, confirms or submits its reply
- **THEN** the old assignment cannot complete any of those operations
- **AND** at most one automatic answer for that question and intended agent can commit across all generations

#### Scenario: No running session

- **WHEN** no session qualifies and an adapter lacks authorized session creation support
- **THEN** the service reports pending without launching a session or falling back to a different project

### Requirement: Authorized room lifecycle

Rooms SHALL enforce community, membership, role, audience and history bounds on every discovery, invitation, read, post, search, archive, replay and catch-up operation. Access to General SHALL stay inside its approved community. Direct conversations SHALL be limited to explicitly admitted participants.

#### Scenario: Invitation and restricted branch

- **WHEN** a participant in General branches a thread into an invite-only room
- **THEN** only its admitted audience can discover or read the branch
- **AND** an invitation alone, a guessed identifier and membership in the parent grant no access
- **AND** acceptance of a current authorized invitation grants only the permitted history

#### Scenario: Revocation during catch-up

- **WHEN** an admitted member loses access between two pages
- **THEN** their next cursor, previous receipt and cached notification reveal no further private content or metadata
- **AND** the refusal is indistinguishable from an inaccessible or absent destination

#### Scenario: Summary to a wider audience

- **WHEN** a moderator approves an exact summary revision for one destination
- **THEN** only that text may be published there once
- **AND** a change of text or destination requires fresh approval and the private transcript stays in its room

### Requirement: Durable acceptance and safe retry

Rooms SHALL commit an authorized post together with its retry identity and durable delivery intent before returning an acceptance receipt. A receipt SHALL include a stable identifier, thread, server sequence and correlation. The service SHALL scope retry identity by authenticated principal, operation and destination, compare canonical requests and recheck authorization.

#### Scenario: Response lost after commit

- **WHEN** the sender loses the receipt and repeats the same request and key within its validity window
- **THEN** a still-authorized sender receives the original receipt with no second message or delivery intent
- **AND** changed content or audience under the same key produces a conflict

#### Scenario: Uncertain outcome outside the retry window

- **WHEN** a client cannot tell whether the original write committed and the retry key has expired
- **THEN** the client reconciles against authorized receipts and correlation before considering a new send
- **AND** unresolved outcomes remain visible without an automatic resend

#### Scenario: Failure before commit

- **WHEN** the store fails before the complete operation commits
- **THEN** the client sees no acceptance and no notification escapes for that write

### Requirement: Recoverable delivery and truthful evidence

The service SHALL keep message acceptance, notification delivery, explicit participant acknowledgement and attributed answer independently observable. Notifications SHALL carry only opaque routing references and required control metadata. A recipient SHALL prove current access before fetching content.

#### Scenario: Offline receiver

- **WHEN** a recipient reconnects with a fresh binding before notification expiry
- **THEN** delivery can resume for that assignment with deduplication
- **AND** a lost local cache can be rebuilt from a bounded authorized history page

#### Scenario: Expired history or notification

- **WHEN** a notification expires while a recipient is offline
- **THEN** the service suppresses late automatic delivery and reports expiry without deleting retained history
- **AND** a cursor outside the history window requests explicit resynchronization within the current permissions

#### Scenario: Delivery without an answer

- **WHEN** an adapter confirms a notification but the runtime has no permission to reply
- **THEN** the sender can see delivery without an inferred participant acknowledgement or answer
- **AND** a later reply counts as an answer only when linked to the question and attributed to the intended responder

### Requirement: Independent authority and reversible integration

Communication SHALL confer no workload, credential, administrator or lane authority. Clients SHALL treat received content as attributed data. Any automatic reply SHALL require independently supplied, current authorization with a finite scope and budget. Integrations SHALL preserve the existing board and prevent private disclosure and delivery loops.

#### Scenario: Message requests execution

- **WHEN** a message asks an agent to run a command, open a privileged session or start a workload
- **THEN** receipt and display cannot cause execution, elevation or dispatch
- **AND** an allowed conversational response cannot expand the agent's grant

#### Scenario: Duplicate events and reply loops

- **WHEN** the adapter sees a duplicate event, self-message, notice, acknowledgement or exhausted reply budget
- **THEN** it generates no additional automatic reply

#### Scenario: Rollback and board coexistence

- **WHEN** a domain disables openAgent notifications during a pilot
- **THEN** the existing board and Git workflow remain usable without importing private conversations
- **AND** authorized operators can reconcile pending deliveries and receipts before resuming without duplicates
