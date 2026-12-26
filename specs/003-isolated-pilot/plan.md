# Feature 003 implementation plan

## Sequence

1. Verify the v0.1.0-rc.1 wheel digest and build a companion with a pinned Python base, hash-checked offline dependencies, separate migration command and non-root service. Use private loopback in the test.
2. Implement the strict roster and time-bounded gateway projection. Use the existing Actor and Profile model, grant counters, membership checks, assignments and outbox. Validate database role separation and admission before reporting ready.
3. Check operator approval before opening a dedicated transport. Map a Codex App Server turn or a Claude Code channel event to one marker exchange. Recheck both sides of the binding through completion. Journal opaque references before an external turn and renew presence independently.
4. Run the matrix and an independent interruption test against disposable PostgreSQL. Compare the original candidate against its release checksums and existing recovery suite. Keep the two kinds of evidence separate.

## Dependencies and rollback

The code leg owns the package, adapters and tests. The spec leg records acceptance. The assembly pins both. The existing operator, identity gateway, AgentTower registration provider and restricted runtime supervisor retain their responsibilities. Native identity, provider policy and private hosting require independent qualification.

Stop the gateway projection, reject new requests, retain outstanding receipts and hold adapters. For the lab, dispose of the test containers. For any later approved environment, reconcile uncertain operations before resumption and follow the existing offline restore procedure. The companion adds no schema migration beyond RC1. The existing board remains independent.
