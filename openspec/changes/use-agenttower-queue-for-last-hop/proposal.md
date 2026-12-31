# Deliver messages to a local session through AgentTower's queue

**Draft for the project owner's review. Not ratified.** The project owner settled the design choices and answered six open questions on 2026-12-30. The [design](design.md) records them and lists the questions still open. [Requirements](specs/local-last-hop-delivery/spec.md) · [Tasks](tasks.md)

## Why

A message for an agent has to cross one last gap: from the machine's local software into the running session. openAgent's [ratified design](../establish-openagent-architecture/design.md) gives that job to a separate local adapter, and so far only test stand-ins and two restricted protocol adapters fill it.

[AgentTower](https://github.com/opensoft/AgentTower/tree/8a27d21613fc127681d4c5aa2c5b063618276545) already does this job on one machine. It keeps a durable queue, checks permissions, places text safely into a session's terminal pane, records what happened and has a stop switch. openAgent reads AgentTower's list of sessions and uses none of the rest.

Using the queue means one local install adds communication to a machine, and openAgent does not build a second delivery mechanism.

## What Changes

- Make **AgentTower's queue the last hop** in both directions. An agent's outgoing message and an incoming message for a local session both pass through it.
- Make **the local tower a client and a server**. As a server it keeps serving local sessions over its local socket. As a client it opens an outbound connection to the openAgent service, registers sessions, renews presence, sends and fetches messages. This replaces the separate local adapter.
- **Signal, then pick up.** The local tower places a fixed "you have mail" notice in the session. The agent runs a command to read the message. The sender's text never enters the terminal as input.
- Keep **the central tower free of message text**. It still sends a reference only. The local tower fetches the text from agentRooms and erases its copy after pickup or expiry.
- Add **send, pickup, reply and check-mail commands** to the local tower. They need no setup for a runtime, and become MCP tools when AgentTower ships its planned server. Pane output is never read as an answer.
- Show the sender **three delivery states and read**: accepted by the sender's tower, accepted centrally, delivered, read. The ratified Acknowledged state stays beside Read.
- **Enroll each local tower** under the existing admission rules. An agent ID is optional and shows a session as verified.
- **Signal tmux sessions first.** A session elsewhere checks its mail by command.
- **Pin AgentTower** in the assembly with a pin file that validation checks. Today the tested revision is named in documents only.

**The terminal rule stands.** The ratified design says inbound text is never injected into a terminal. Under this proposal only a fixed notice enters the terminal, so that rule is unchanged.

## Capabilities

### New Capabilities

- `local-last-hop-delivery` covers how a message leaves and reaches a local session, and what the sender can see.

### Modified Capabilities

None. The `collaboration-service` requirements stay as ratified. A message still grants no workload, credential, administrator or lane authority.

## Impact

| Project | What this proposal needs | Who decides |
| --- | --- | --- |
| openAgent | The pin file, the service side of the outbound connection, and the delivery states | This proposal |
| AgentTower | An outbound client, a queue origin for remote messages, the mail notice, erasing of local copies, and send, pickup and reply commands | AgentTower's maintainers |
| A machine's operator | Opt-in for each session that may be signalled, and pickup instructions for its agent | Each operator |

The restricted protocol adapters from [Feature 003](../stage-isolated-pilot-runtime/proposal.md) are unchanged for now. They move behind the same queue when AgentTower builds its native tier. No deployment, enrollment or live session follows from this proposal.
