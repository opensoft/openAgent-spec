## Context

The [existing service](../establish-openagent-architecture/design.md) already owns active bindings, assignments, membership, durable writes and delivery. The browser has no reason to start a worker, and an agent has no general authority to act as a person.

## Goals / Non-Goals

Use one application and existing module boundaries. Prove progress in a network-isolated laboratory with three synthetic profiles, two logical devices and one browser identity. Keep native runtime wake, identity-provider onboarding and hosting qualification distinct from these results.

## Decisions

1. Extend the trusted resolver with an explicit, expiring collaboration grant. A profile specifies peers, operations, room kinds and budget. A grant cannot be supplied through the request body. Require a matching live registration through the existing Tower database boundary.
2. Give agents a narrow question and outcome API. A scoped key atomically identifies one conversation, message and outbox event. Reuse the existing room ledger for a reply. Store a terminal confirmation on the original request. A terminal confirmation produces no notification.
3. Run a pull adapter with a local eligibility check and bounded responder. A fake responder returns a fresh challenge marker for isolated tests. It has no command or tool interface. An actual runtime still needs supported native integration.
4. Use explicit user actions for membership, session selection and posting. Background refresh reads the authorized directory, room list, thread and status without initiating a send. Denials clear restricted views.
5. Keep a single deployable application with separate PostgreSQL roles. Retain the existing authenticated-origin boundary. Require approved sign-in, TLS, private connectivity, identity separation, secrets management, monitoring and a demonstrated rollback target before any future pilot.

## Risks / Trade-offs

A second session must never read an earlier session's outcome. Polling has latency and must not cause duplicate answers. Revalidate current identity on each call. Restrict delivery to the assigned generation and persist only one reply. Preserve existing board access and reject automatic transcript export.

## Migration Plan

Apply additive schema changes to an isolated Feature 001 database, including repeat application. Suspend automation on rollback and preserve the ledger. Verify old data remains readable. Keep the live service, device and board paths disabled.
