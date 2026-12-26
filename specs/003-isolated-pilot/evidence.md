# Feature 003 · Isolated acceptance record

26 December 2026 · Scope limited to synthetic identities and deterministic stdio peers. **Live deployment on hold.**

## Initial isolated build

| Artifact | Verified revision or local digest |
| --- | --- |
| Original v0.1.0-rc.1 assembly | `9e8327912973b6f361009a6fdc30331728b26e31` |
| Original wheel SHA-256 | `60f3a71b2f65b67e1449e6c0ae145093dfd35a8218e9f2c00d79d9b6a49d4105` |
| Companion code revision | `cfb8d280bfae932fdaf5d9a96143690ab71bc2df` |
| Companion 0.1.0.dev3 wheel SHA-256 | `ae5d8fcb24359f54cd1ec7304be728d8704992bc047875235a799b590c1b5318` |
| Tested local image ID | `sha256:58134f06e5b684e58cad1a2922e4f5cfa8ac8047959bf9a76965842afd000ec1` |

The image ID identifies this local build. It is not a registry release or a signing record. The packaged pilot modules matched the source byte for byte. The companion adds no SQL migration or source patch to RC1.

## What ran

The code leg's `pilot/build.sh` used the verified wheel and an offline dependency cache. Each of `pilot/verify.sh matrix` and `pilot/verify.sh interrupt` used a separate network-disabled namespace, fresh PostgreSQL 17.12 in memory, read-only application containers, a non-root service, two migration passes and synthetic identities. No host ports were published. The test driver used HTTP for the human and launched only the installed adapters. Scripted stdio peers simulated both provider protocols.

| Check | Observed result |
| --- | --- |
| Focused suite | 16 distinct tests passed in both runs. These include incomplete or changed identity records, expired proof, ticket rotation, consent, endpoint and transport constraints, refused tool calls, invalid response correlation and restart behavior. |
| Central service | Distinct authorized database roles passed. Swapping them failed. Initial hold refused requests. Valid projections enabled readiness. Incorrect ticket and binding combinations failed. |
| Idle behavior | Three adapter processes remained present for 60 seconds without a prompt. A simulated 16-second Codex response completed while the synthetic gateway refreshed 14-second proofs. |
| Human requests | Three direct and three addressed General questions returned the expected attributed responses. Retrying each question with the same key returned its original ID. |
| Agent requests | All six directed pairs initiated their own questions, received a correlated answer and confirmed it. The three peers each handled two starts and four replies. An unscheduled question and a third start were refused. |
| Ledger | 12 questions, 12 answers, 12 completed notifications, six terminal agent confirmations. Three initiation counters at two and three reply counters at four. |
| Interruption | A concurrent question was refused. Removing consent during a slow turn left one incomplete notification, no acknowledgement and no answer. A startup with the original journal stopped before the protocol handshake. |
| Operator hold | The final hold refused traffic and readiness, kept liveness available and stopped all three adapters. Temporary test directories and running service containers were removed. |

A separate candidate rehearsal checked the original release checksums, installed the unmodified wheel and passed 38 tests, including the existing browser coverage and supplemental synthetic rehearsal cases. A separate PostgreSQL dump and restore preserved one completed answer, reconciled a pending event and refused stale access. This recovery result belongs to the original candidate.

## Integration verification

The follow-up build removed path arguments from the adapter. Each supervisor supplies a dedicated working directory with read-only input files and a separate persistent journal. The build also checks the candidate dependency hash at install time.

| Integration input | Observed value |
| --- | --- |
| Tested code revision | `3227b54e37849059ec2de4e7dff03768c1294ead` |
| Companion wheel SHA-256 | `16a634df4afe573df40bb279a526bff6edb4664b108c3332cf0ac788836a161a` |
| Local image ID | `sha256:fe29c5b7fb7fd4567caeea924a059c11a2f91692cd0763a8d19aaa9ea59fca9d` |

Both disposable PostgreSQL runs passed again on this image. The suite now has 18 distinct focused tests, including refusal of path arguments and symlinks. The matrix again completed all 12 deliveries and six confirmations following a 60-second idle interval. The independent interruption run withheld the answer and acknowledgement and refused to replay a pending turn.

The packaged adapter emitted four outbound Codex envelopes that passed an offline schema check against a local reference CLI. The Claude channel exercised four MCP negotiation versions with synthetic peers. These checks establish outbound format and fixture compatibility only. No assumption about a deployed client version follows from them.

## Remaining acceptance gates

The lab validated the service-side binding and adapter protocols. It did not contact an issuer, verify a real device, run Codex App Server or Claude Code, enroll anyone, approve an application, publish an image or deploy a host. The independent gateway must verify upstream identities, enrollment and renewable proof. The runtime supervisor must prove the selected native process is the approved session and enforce communication-only capabilities. Require evidence of actual idle delivery and initiation for each approved native installation.

The [Feature 002 live tasks](../../openspec/changes/deliver-operational-communication-mvp/tasks.md) remain open for those checks and for hosting, private routing, TLS, operational recovery, cost and a separately authorized pilot window. No message grants worker or administrator authority.
