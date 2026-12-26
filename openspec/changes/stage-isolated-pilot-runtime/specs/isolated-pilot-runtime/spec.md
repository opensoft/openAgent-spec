## Purpose

Provide an isolated, bounded service and native messaging integration for an approved communication pilot.

## ADDED Requirements

### Requirement: Immutable service composition
The companion SHALL run the approved wheel unmodified, separate migration from service access, and refuse readiness without the required roles, policy and schema.

#### Scenario: Operational hold
- **WHEN** a decision is missing, expired or suspended
- **THEN** the service refuses new traffic and reports unavailable while remaining observable

### Requirement: Independent identity binding
Each action SHALL be authorized against current gateway identity, participant policy, role, enrollment and session evidence. An agent SHALL have no worker authority.

#### Scenario: Changed proof
- **WHEN** proof changes or expires while an answer is pending
- **THEN** the invalidated receiver cannot deliver an answer or renew the stale binding

### Requirement: Restricted runtime communication
The adapter SHALL deliver only the admitted challenge, match the receiving runtime and transaction, support independently scheduled initiation and maintain presence while awaiting a reply.

#### Scenario: Two protocol families
- **WHEN** dedicated Codex or Claude peers answer an approved question on their supervised local transports
- **THEN** only the associated, exact marker can complete the matching conversation

#### Scenario: Failure or interruption
- **WHEN** the turn times out, the runtime requests an unrelated operation, or the client loses proof
- **THEN** the operation stops without performing that action or replaying an uncertain turn
