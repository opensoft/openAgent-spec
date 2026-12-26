## Context

The RC1 wheel exposes create_app, Tower, Rooms, Delivery and Receiver. Keep its committed database, API and release artifacts intact. The existing communication MVP's native and deployment qualifications remain open.

## Goals / Non-Goals

Package a single service with separate database roles, a trusted participant projection and short-lived consent. Implement both runtime protocols, independent supervision and synthetic verification. Live provider calls, enrollment, worker execution, transcript forwarding, public distribution and deployment are excluded.

## Decisions

- Use a separately versioned companion. Build against the pinned RC1 wheel with an offline dependency set. Separate offline migration from non-root serving. Make both database checks and current admission prerequisites for readiness.
- A trusted gateway verifies sign-in, enrollment and current session proof. Compare its read-only, short-lived projections to the independent operator plan on each request. A participant cannot submit an actor, authority or binding with a message. An empty, stopped, expired or inconsistent plan refuses traffic.
- Bind one local stdio connection to one approved runtime. Codex uses App Server turns. Claude Code uses the MCP channel extension with one constrained response tool. Pass only bounded synthetic markers. Never execute tools from content. Correlate a single outstanding request with the exact runtime response and reauthorize at completion.
- Run a heartbeat independently of slow model output. Persist local in-flight references before invoking a runtime. Hold uncertain operations for reconciliation. Continue to use the RC1 question key, assignment generation and transactional outbox.

## Risks / Trade-offs

The external gateway and runtime supervisor remain trusted dependencies. Fixtures cannot prove real enrollment, native tool restriction, remote reachability or measured provider latency. Communication stops when proof expires. The operator must independently verify the proof renewal schedule.

## Migration Plan

Use the original schema in a fresh disposable database. Stop automation and reject writes before recovery. Preserve pending receipts, recheck admission and use the existing offline reconciliation procedure before resumption. Leave the board unchanged.
