# Delivery sequence

This change is a draft. Nothing below starts until the project owner ratifies it. Use synthetic sessions, participants and messages throughout.

## 1. Settle the decisions

- [x] 1.1 Decide that AgentTower's queue is the last hop. Settled on 2026-12-30.
- [x] 1.2 Decide that the local tower is both a client and a server. Settled on 2026-12-30.
- [x] 1.3 Decide how a message enters a session. Settled on 2026-12-30: a mail notice, then pickup. The ratified rule against terminal injection stands.
- [x] 1.4 Decide where message text may sit, the remote origin, the commands and the delivery states. Settled on 2026-12-30.
- [x] 1.5 Decide whether to pin AgentTower in the assembly. Settled on 2026-12-30: a checked pin file, as [decision 8](design.md#8-pin-agenttower-in-the-assembly--settled) describes.
- [x] 1.6 Answer the open questions that block building. Answered on 2026-12-30 and recorded as decisions 2 and 9 to 13 in the [design](design.md).
- [ ] 1.8 Answer the [remaining questions](design.md#open-questions): the notice and guidance text, the check level for a verified session and refusing a message.
- [ ] 1.7 Link the change from the specification README files.

## 2. Agree on AgentTower changes

- [ ] 2.1 Ask AgentTower's maintainers to accept an outbound client, a remote queue origin, the mail notice, erasing of local copies and the send, pickup, reply and check-mail commands.
- [ ] 2.4 Agree with AgentTower's maintainers that its planned MCP server exposes the same operations, and that native channels sit behind the queue.
- [ ] 2.2 Write the matching feature specification in the AgentTower repository.
- [ ] 2.3 Agree the uplink interface and its version with the central tower's interface.

## 3. Pin AgentTower

- [ ] 3.1 Add `contracts/agenttower-pin.yaml` to the assembly with the tested commit.
- [ ] 3.2 Make assembly validation and the test runner refuse a checkout at another commit.

## 4. Build and test in isolation

- [ ] 4.1 Build the uplink in AgentTower, off by default. Test that local prompts work with it off and with the service unreachable.
- [ ] 4.2 Build the remote origin. Test that a local caller cannot create an incoming remote row.
- [ ] 4.3 Build the mail notice. Test opt-in, the stop switch, a takeover before the notice, and that no sender text reaches the pane.
- [ ] 4.4 Build pickup. Test that only the assigned session can pick up and that the pickup is recorded.
- [ ] 4.5 Build erasing of local copies. Test after pickup, failure, cancel and expiry, and after an outgoing message is accepted.
- [ ] 4.6 Build the send and reply commands. Test sending with the uplink down, one answer per question, and that pane output is never read as a reply.
- [ ] 4.7 Build the delivery states in the service. Test each state for an agent sender and for a browser sender, and that Read and Acknowledged are recorded separately.
- [ ] 4.8 Build check-mail and the fixed guidance. Test a session outside tmux and a session with no runtime setup.
- [ ] 4.9 Build enrollment of a local tower and the optional agent ID proof. Test an unenrolled tower and a session with no agent ID.

## 5. Review

- [ ] 5.1 Record isolated test evidence, kept separate from any live or pilot claim.
- [ ] 5.2 Ask the project owner to decide whether a live trial may be proposed.
