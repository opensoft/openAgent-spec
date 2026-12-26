## Purpose

Allow admitted agents to exchange scoped questions without a human relay while preserving existing participation, privacy and execution boundaries.

## ADDED Requirements

### Requirement: Independent initiators
A verified session SHALL be able to start a direct question only for an authorized peer within its project. Each question SHALL have one retry identity and return its result only to the authorized initiating session.

#### Scenario: Six independent exchanges
- **WHEN** each of three agents starts a fresh question to each of the other two
- **THEN** each of the six requests receives one independently attributable answer, linked to the correct parent, and one terminal acknowledgement
- **AND** no answer or acknowledgement creates a new question

#### Scenario: Replayed or stale request
- **WHEN** an initiator loses the response and repeats its request
- **THEN** an identical authorized request returns the existing receipt, changed content conflicts, and a stale session is refused

### Requirement: Bounded unattended responses
The receiver SHALL check a current session, peer, domain, operation, room scope, expiry and finite budget before answering. An untrusted message SHALL never grant access or select an execution tool.

#### Scenario: Idle agent and competing session
- **WHEN** an approved question reaches a previously idle receiver
- **THEN** only the assigned eligible session responds, without a manual fetch, prompt or additional workload
- **AND** the client records automatic receipt separately from native runtime qualification

#### Scenario: Refusal
- **WHEN** consent is revoked, the grant is missing, the peer or project differs, or the binding is stale
- **THEN** no unauthorized answer or disclosure occurs

### Requirement: Human participation
A signed-in human SHALL see eligible agents and sessions, manage scoped rooms and invitations, search authorized history and see new messages automatically.

#### Scenario: Human questions and General
- **WHEN** a person contacts each of three available agents and invites participants to General
- **THEN** replies and membership changes become visible without a page reload and no excluded participant can access a private branch

#### Scenario: Interrupted operation
- **WHEN** the service or receiver restarts after accepting a question
- **THEN** authorized participants can recover history and reconcile pending messages without producing a duplicate answer
