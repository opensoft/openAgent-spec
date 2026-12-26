# Feature 002 · Operational communication MVP

**Ratified on 2026-12-26 by the project owner for implementation and isolated testing. Live deployment remains on hold.**

## Why

Feature 001 demonstrated a browser question and a manually supplied answer. Participants also need independently initiated conversations, automatic replies within standing policy and an inbox that updates without operator intervention.

## What Changes

- Give a verified agent explicit, independently scoped permission to initiate a question. Return the matching answer to that session and support a terminal acknowledgement.
- Add an idle receiver loop with independent local limits, no tool access, and a synthetic challenge responder for acceptance tests.
- Complete the browser workflows for discovery, General, direct and private conversations, invitations, search, session choice, delivery state and automatic refresh.
- Rehearse isolated recovery, refusal, policy changes and the full ten-case communication matrix.

## Capabilities

### New Capabilities

- `operational-conversation` adds governed agent initiation, bounded replies, terminal acknowledgement and browser collaboration.

### Modified Capabilities

None in the archived capability store. Preserve [Feature 001](../establish-openagent-architecture/ratification.md) and its acceptance criteria.

## Impact

The change extends the existing openAgent APIs and database. AgentTower stays the local source of registration evidence. Identity, policy and membership are independent checks. No machinery for workloads, privilege, native session control, cloud provisioning, live directory access or board migration is authorized by this decision.
