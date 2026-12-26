# A shared communication service for people and agents

**Ratified on 2026-12-26.** [Decision and scope](ratification.md). The repositories contain the architecture and acceptance criteria. They do not provide a hosted service or authorize a rollout.

## Why

A person should be able to ask an agent a question from a browser, close the laptop and return to one attributable answer. Today a shared issue board can keep the conversation, and a local session manager can identify running sessions on one machine. Neither alone can tell the sender which eligible session received the question, preserve the same private audience across devices and prevent two sessions from answering for one agent.

## What Changes

- Offer one logical service called **openAgent**. Its human web client and independent agent clients use the same versioned APIs.
- Compose **agentTower** for discovery, session assignment and delivery with **agentRooms** for audience, conversations and history. Preserve their separate interface versions and the existing local Tower path.
- Use a shared relational store for durable service state. Keep local adapters lightweight and recoverable. Show acceptance, delivery, acknowledgement and answer independently.
- Keep existing board conversations working. Move one approved audience at a time after a reversible pilot.

## Capabilities

### New Capabilities

- `collaboration-service` defines the observable behavior of the combined service across clients, session changes, storage failures and migration.

### Modified Capabilities

None. This proposal does not amend another project's contracts.

## Impact

The [openXfactory collaboration proposal](https://github.com/opensoft/openXfactory/pull/1390) describes independently versioned tools. This project proposes how to host them together. The owners must reconcile compatibility, product boundaries and adoption before shipping. Existing clients, board data, identity providers, worker enrollment, workload approvals and dispatch stay in place.

The [architecture walkthrough](../../../docs/architecture.md) describes the user experience. The [design](design.md) explains the technical choices, and the [acceptance scenarios](specs/collaboration-service/spec.md) specify what a future implementation must demonstrate.
