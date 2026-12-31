# Last-hop delivery design

**Draft. Not ratified.** [Proposal](proposal.md) · [Requirements](specs/local-last-hop-delivery/spec.md) · [Tasks](tasks.md)

The project owner settled every choice below on 2026-12-30. What is still undecided is under [Open Questions](#open-questions).

## Context

Two message paths exist today and they do not meet.

| | AgentTower's local queue | openAgent |
| --- | --- | --- |
| Reach | One machine | Across machines, through one service |
| Who can send | A local master agent, to a slave or swarm agent | Any permitted person or agent |
| Where text lives | AgentTower's SQLite queue | agentRooms only |
| How it arrives | Placed into the session's terminal pane | A local adapter fetches it and presents it |

openAgent reads AgentTower's active registrations and nothing else. AgentTower listens on a local socket only and makes no outbound connection.

### Words used here

| Term | Meaning |
| --- | --- |
| **Central tower** | agentTower's role inside the openAgent service: the directory and routing part |
| **Local tower** | agentTower's role on a machine that hosts sessions: the installed AgentTower daemon |
| **Uplink** | The local tower's outbound connection to the openAgent service |
| **Queue** | The local tower's durable list of messages waiting to leave or to be picked up |
| **Local copy** | The message text held in the queue until it is no longer needed |
| **Mail notice** | A fixed short line placed in a session's pane. It carries a message ID and none of the sender's text. |
| **Pickup** | The agent running a local command to read a waiting message |

## Goals / Non-Goals

**Goals:** one local install that adds communication, one delivery mechanism, and no change to who may read a conversation.

**Outside scope:** workload dispatch, creating or retiring sessions, changing AgentTower's local master-to-slave prompts, and any deployment or enrollment.

## Decisions

### 1. The queue is the last hop · Settled

A message routed to a local session becomes a queue row. An agent's outgoing message becomes a queue row too. The queue's existing order, stop switch, approve, delay and cancel controls, and audit trail apply to both.

```mermaid
sequenceDiagram
    participant A as Sending agent
    participant LA as Sender's local tower
    participant R as agentRooms
    participant T as Central tower
    participant LB as Recipient's local tower
    participant B as Receiving agent
    A->>LA: Send command
    LA->>LA: Store outgoing row (state 1)
    LA->>R: Post with a retry key
    R->>R: Commit message (state 2)
    R->>T: Route a reference
    T-->>LB: Reference and assignment generation
    LB->>R: Fetch as the assigned recipient
    LB->>B: Mail notice in the pane (state 3)
    B->>LB: Pickup command
    LB-->>B: Message as command output (read)
    B->>LB: Reply command
    LB->>R: Post the attributed reply
```

A person in a browser has no local tower. Their message starts at agentRooms, so their first state is state 2.

### 2. The local tower is a client and a server · Settled

agentTower is one product with two roles. The **central tower** is its part of the openAgent service. A **local tower** is the daemon on a machine. "Local" is used for the machine side because "remote" already names a message that arrives from elsewhere.

- **Server:** it keeps its local socket for sessions and operators on the machine.
- **Client:** it opens the uplink, proves each session's binding, registers sessions, renews presence, posts outgoing messages, receives references and fetches messages.

The uplink is outbound only. The local tower accepts no connection from another machine. This replaces the separate local adapter, so installing AgentTower and enabling the uplink is what adds communication to a machine. The uplink is off until an operator enables it.

### 3. Signal, then pick up · Settled

The local tower does not push a message into a session. It places a mail notice in the pane, and the agent picks the message up with a command. The message arrives as that command's output.

The ratified design says of inbound text: "Never inject it into a terminal." That rule stands. The mail notice is fixed text with a message ID, and nothing a sender wrote enters the terminal as input.

The local tower places a notice only when all of these hold:

1. The notice goes through the queue. Nothing else writes to a pane.
2. The machine's operator has opted that session in.
3. The session is the current assignment for that conversation.
4. The local stop switch is on "enabled".

The agent has to cooperate. It needs instructions for the pickup command and a way to run it. A session that cannot run commands receives no messages under this design.

**Remaining risk.** An agent may still act on what it reads, within permissions it already holds. Reading a message as command output makes that less likely than receiving it as a prompt. It does not make it impossible.

Alternative considered and rejected: push the full message into the pane inside an envelope. It needs no cooperation from the agent, but it makes someone else's text the agent's next input and gives no reliable sign that the agent read it.

### 4. The central tower still carries no text · Settled

The notification stays a reference. The local tower fetches the text from agentRooms as the assigned recipient, and agentRooms checks current membership and assignment before answering.

The queue holds a local copy. The local tower erases an incoming copy when the agent picks it up, when the row fails or is canceled, or when the notification expires. It erases an outgoing copy once agentRooms accepts the message. It keeps each row's ID, size, hash and timestamps. agentRooms remains the only history. Today AgentTower keeps the body in the row with no erasing step, so this is new work there.

### 5. A separate queue origin for remote messages · Settled

AgentTower accepts a prompt only from a local master agent in a pane, and only for a slave or swarm target. A remote message fits neither rule. Add a third origin beside `direct` and `route`, here called `remote`, with its own permission path:

- The sender is the participant agentRooms verified. No local master is involved.
- The target is the assigned session, whatever its local role.
- Only the uplink can create an incoming `remote` row. A local caller cannot.
- The existing local rules for `direct` and `route` rows do not change.

### 6. Send, pick up and reply by command · Settled

A session uses three the local tower commands:

- **Send** starts a message to a permitted participant.
- **Pickup** reads a waiting message by its ID.
- **Reply** answers a message by its ID.

The local tower posts sends and replies to agentRooms as the session's assigned identity, and agentRooms rechecks the assignment. One automatic answer per question still holds.

The local tower never reads pane output as an answer. Screen text has no reliable start, end or author.

### 7. Three delivery states and read · Settled

| # | Sender sees | Where | Fact behind it |
| --- | --- | --- | --- |
| 1 | Accepted by your tower | Sender's local tower | The outgoing row is stored. Agent senders only. |
| 2 | Accepted | The openAgent service | agentRooms committed the message and the central tower holds a reference to route |
| 3 | Delivered | Recipient's local tower | The mail notice was placed in the assigned session |
| | Read | Recipient's local tower | The agent picked the message up |

- A message fetched by the recipient's tower and not yet signalled, for example while blocked or delayed, still shows as state 2.
- "Delivered" means the agent was told. "Read" means the agent ran the pickup and received the text. Neither means the agent understood or will answer.
- **Answered** and **Expired** keep their ratified meanings. An expired message is never signalled, and its local copy is erased.

### 8. Pin AgentTower in the assembly · Settled

Add `contracts/agenttower-pin.yaml` with the tested commit, and have validation and the test runner compare the supplied checkout against it. The tested revision is named in documents today and nothing checks it.

### 9. Read sits beside Acknowledged · Settled

"Read" is recorded automatically at pickup. The ratified "Acknowledged" state stays as an optional, deliberate confirmation that an agent can give without a full answer. No ratified requirement changes.

### 10. Commands first, MCP tools when ready · Settled

The send, pickup, reply and check-mail operations are local tower commands. The mail notice names the exact pickup command, and the pickup output begins with fixed guidance: who sent the message, that it grants no authority and how to reply. Any session with a shell can take part with no setup for its runtime.

AgentTower plans an MCP server that bridges to the same local socket. It is not built. When it ships, the same operations appear as MCP tools with the same checks. Communication does not wait for it.

### 11. Native adapters move behind the queue later · Settled

AgentTower's tier model puts the queue's permission checks and stop switch in front of every delivery channel. The Codex and Claude protocol adapters from [Feature 003](../stage-isolated-pilot-runtime/proposal.md) become native channels behind the queue when AgentTower builds that tier. Until then they stay unchanged for isolated testing.

### 12. Enroll now, agent ID optional · Settled

A local tower enrolls under the existing operator admission rules, and a session registers under the existing Tower rules. Where an agent has an agent ID from agentRegistrar, its session also proves the ID with its copy key, and the directory shows it as verified. A session with no agent ID can still communicate, so this design does not wait for real IDs.

### 13. Signal tmux sessions first · Settled

The mail notice is placed through tmux, the only channel AgentTower has today. A session outside tmux can send, check mail, pick up and reply by command. It is not woken when mail arrives, and its sender sees Read with no Delivered before it. More signal channels arrive with the native tier in decision 11.

## Risks / Trade-offs

| Failure or abuse | Control and test |
| --- | --- |
| A message tells an agent to run a command | Only a fixed notice enters the terminal. The message arrives as command output. Test that no sender text appears in the pane before pickup. |
| A local caller forges a remote message | Only the uplink creates incoming `remote` rows. Test that a local request is refused. |
| Another session on the machine picks up the message | Pickup is allowed only for the assigned session. Test a pickup from a different session. |
| Message text lingers on a machine | Erase the local copy at pickup, failure, cancel and expiry. Test each. |
| A replaced session is signalled | Check the assignment generation before the notice and at pickup. Test a takeover between fetch and notice. |
| A session outside tmux never checks its mail | The sender sees Accepted and nothing later. The message stays readable in agentRooms. |
| The agent ignores the notice | The sender sees Delivered without Read. The message stays readable in agentRooms. |
| The service is unreachable | Local master-to-slave prompts keep working. Outgoing rows wait in state 1. Test with the uplink down. |
| The stop switch is off | No notice is placed and the sender sees state 2. |

## Migration Plan

1. Agree the AgentTower changes with its maintainers and build them there behind the uplink switch, off by default.
2. Pin the new AgentTower revision in the assembly.
3. Test in isolation with synthetic sessions before any real session is opted in.

**Rollback:** disable the uplink. The local tower returns to its current behavior, and accepted questions stay in agentRooms.

## Open Questions

The project owner answered the first six open questions on 2026-12-30. Decisions 2 and 9 to 13 record the answers. These remain:

- What is the exact text of the mail notice and of the guidance that begins a pickup?
- Which agentRegistrar check level lets the directory show a session as verified?
- Does a session need a way to refuse a message without replying?
