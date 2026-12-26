# Feature 002 · Isolated acceptance

**2026-12-26 · Code revision `11d64962e69580d7db58a4a9ffc155fa75d1d1fa` · Live deployment on hold**

The [Feature 001 baseline](../001-isolated-communication/evidence.md) was retested at `ce64a74d433bf963aac63908268b333831c1015c` after the quality fixes. All 19 tests and the separate restore exercise passed. The local assembly at `6dca6db1b89872830c5bff252ce1f6b2513e0865` paired it with the existing specification. Hosted quality checks and merges have their own evidence.

The expanded suite passed **32 tests** and a separate PostgreSQL dump and restore drill. To repeat it, follow `code/README.md` and run `tests/run.sh` from the matching code leg. Use the [tested AgentTower source](https://github.com/opensoft/AgentTower/tree/8a27d21613fc127681d4c5aa2c5b063618276545) read-only. The tests use its local registry, socket API and agent service. They run inside a disposable, loopback-only container network with PostgreSQL 17, Chromium and independent Python HTTP clients.

## Communication matrix

A and B model two runtime families on one device. C models the same runtime family as A on a second logical device. Each has a distinct approved registration, session and grant. The devices and identities are synthetic. The idle responder handles only test challenges. These cases exercise the transport and authorization contracts without invoking a model or a real desktop session.

| Cases | Initiator and recipient | Result |
| --- | --- | --- |
| 1–2 | A → B and B → A | Both initiated independently and received the expected response. |
| 3–4 | A → C and C → A | Both same-runtime exchanges passed across logical device labels. |
| 5–6 | B → C and C → B | Both mixed-runtime exchanges passed across logical device labels. |
| 7–9 | Browser user → A, B and C | Three direct conversations received fresh replies and showed an answered receipt without manual refresh. |
| 10 | Browser user, A, B and C in General | All four authored messages. Three questions and three replies remained visible in one room. |

For cases 1–6, `tests/test_mvp.py` starts the receiver before sending, retries the question with the same key, checks the reply's challenge, parent and author, then repeats a terminal acknowledgement. The initiator receives no follow-on notification. Cases 7–10 use `tests/mvp-browser.cjs`.

## Additional checks

- **Session choice and delivery.** Chromium selected one of two receiving sessions. The other session received no event. A lost HTTP response led to a retry under the original key. Transfer invalidated the previous generation.
- **Room access.** Two isolated browser contexts exercised branching, invitations, thread replies, search and revocation. The test revokes access between the room list and membership reads and checks that the restricted title, message and roster disappear.
- **Policy.** The suite covers missing grants, withdrawn or expired bindings, changed peers, changed retry content, suspension and exhausted budgets. An exhausted grant stops the automatic fetch before the responder runs. A declined command-like message produces no answer or execution.
- **Upgrade.** `tests/test_upgrade.py` installs the exact Feature 001 schema, accepts a question, applies the extended schema twice and retrieves the original pending question. A retry returns the existing receipt.
- **Recovery.** A separate database restore preserved one completed answer, reconciled one pending delivery, rejected stale access and allowed a new session to complete the pending question once.

## Remaining qualification

The [delivery checklist](../../openspec/changes/deliver-operational-communication-mvp/tasks.md) keeps native runtime wake, real identity-provider binding, physical cross-device connectivity, hosting, operational rollback and pilot acceptance open. The [technical design](../../openspec/changes/deliver-operational-communication-mvp/design.md) and `code/OPERATIONS.md` describe the required boundaries. The existing board stays in place. No pilot, live account, workload or deployment is part of the isolated result.
