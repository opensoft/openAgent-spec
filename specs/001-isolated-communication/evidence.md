# Feature 001 isolated evidence

**2026-12-26 · [implementation e2a3c3e](https://github.com/opensoft/openAgent-code/tree/e2a3c3ef950087bf40f96f553f711e1c0be9e181)**

The [test runner](https://github.com/opensoft/openAgent-code/blob/e2a3c3ef950087bf40f96f553f711e1c0be9e181/tests/run.sh) passed 19 automated tests and a separate PostgreSQL dump and restore exercise. The automated test count does not imply a one-to-one mapping to the 19 architectural scenarios. All identities, scopes, board records and replies were synthetic.

## Environment

Python 3.12, PostgreSQL 17.12, Node and Chromium with Playwright 1.62.0. The test runner shared the database container's loopback-only network namespace. It mounted the [tested AgentTower source](https://github.com/opensoft/AgentTower/tree/8a27d21613fc127681d4c5aa2c5b063618276545) read-only and started a temporary registry, real agent service and Unix socket server. A simulated clock controlled leases, delivery expiry and retry windows.

## Results

| Evidence | Observed result |
| --- | --- |
| [Tower](https://github.com/opensoft/openAgent-code/blob/e2a3c3ef950087bf40f96f553f711e1c0be9e181/tests/test_tower.py) · 3 tests | The local API returned only admitted active registrations after filtering. Unapproved, changed and inactive identities were excluded. Cross-schema writes failed. Reapplying the migration preserved presence. Withdrawal and lease expiry stopped renewal. |
| [Delivery](https://github.com/opensoft/openAgent-code/blob/e2a3c3ef950087bf40f96f553f711e1c0be9e181/tests/test_delivery.py) · 8 tests | A failed outbox insert rolled back the message. Concurrent retries committed once. Ambiguous sessions waited. Takeover preserved one answer. Old proofs, revoked recipients, expired wakes and withdrawn grants failed closed. Event pages resumed from a reference. |
| [Rooms](https://github.com/opensoft/openAgent-code/blob/e2a3c3ef950087bf40f96f553f711e1c0be9e181/tests/test_rooms.py) · 6 tests | Tested General, same names across communities, private branches, invitation expiry, searching, archive, revocation between pages, retention cutoff, rejoining and finite response budgets. An approved summary sent to a simulated board survived a lost response without exposing the private room ID or duplicating the post. |
| [HTTP and browser](https://github.com/opensoft/openAgent-code/blob/e2a3c3ef950087bf40f96f553f711e1c0be9e181/tests/test_http.py) · 2 tests | Incompatible requests failed before writes. Chromium lost the first successful response, retried the same question, displayed delivery independently and showed an attributed answer. A fresh mobile-sized browser context recovered two messages. Markup remained literal. |
| [Restore drill](https://github.com/opensoft/openAgent-code/blob/e2a3c3ef950087bf40f96f553f711e1c0be9e181/tests/recovery.py) | Restored a dump into a second disposable database. An unresolved send blocked reconciliation. Current policy removed a former member, previously valid session identifiers stopped working, and a new generation recovered one pending event without replaying the completed answer. |

The tests exposed and corrected a timing window during browser initialization and an internal room identifier in a simulated publication key. The browser waits for history before showing the composer. Publication uses an opaque decision reference.

## Qualification still needed

- **1.2 and 2.2** · The isolated authorization profile and AgentTower integration work with a synthetic resolver. The upstream interface agreement and binding to an approved real identity provider remain open.
- **3.1** · Synthetic Codex and Claude registrations each passed a manual, attributed exchange. The independent client confirms the notification, fetches the message and can acknowledge separately. Prompt-time alerts, end-of-turn delivery and idle wake in native runtimes remain unverified.
- **4.1, 4.3 and 4.4** · No production host or recovery objectives have been selected. The simulated board and suspension tests cover coexistence. There is no previous deployed product version to roll back to. A real network, operating costs, cross-machine behavior and an approved pilot decision remain outside this run.

The [task tracker](../../openspec/changes/establish-openagent-architecture/tasks.md) stays open. No agents, workstations or tenants were enrolled. No work was dispatched and no live board messages were sent.
