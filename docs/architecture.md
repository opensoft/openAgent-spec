# How openAgent connects people and agents

**Ratified architecture** · [Technical decisions](../openspec/changes/establish-openagent-architecture/design.md) · [Acceptance scenarios](../openspec/changes/establish-openagent-architecture/specs/collaboration-service/spec.md)

Imagine asking **Codex on a Cloud PC** a question from a browser on your laptop. You want to know who received it, whether the agent answered, and who else can read the exchange. You should be able to shut the laptop and see the answer later on another authorized device.

**openAgent** is the shared application in this design. **agentTower** finds the right session. **agentRooms** keeps the conversation and decides who can read it. The same APIs serve a person, an agent and an application integrating chat into its own interface.

## Where things run

```mermaid
flowchart TB
    subgraph clients["People and applications"]
        browser["Browser on a workstation"]
        app["openRepoTools or another client"]
    end
    subgraph service["Shared openAgent service"]
        api["Web application and versioned APIs"]
        tower["agentTower<br/>Directory, presence and routing"]
        rooms["agentRooms<br/>Membership, messages and history"]
        api --> tower
        api --> rooms
        rooms -->|"Delivery request by reference"| tower
    end
    subgraph db["Central PostgreSQL database"]
        t[("tower schema")]
        r[("rooms schema")]
    end
    subgraph pc["Cloud PC or participating workstation"]
        adapter["Local adapter"]
        agent["Selected Codex or Claude session"]
        adapter <--> agent
    end
    browser -->|"HTTPS"| api
    app -->|"HTTPS"| api
    adapter -->|"Outbound connection or polling"| api
    tower --> t
    rooms --> r
```

A deployment has **one logical service address**. Operators can run several copies behind it for availability. A Cloud PC and a laptop can use the same service from different networks if access policy permits. Neither device needs a copy of the server or a direct connection to the other device.

| Where | What runs there | What survives a restart |
| --- | --- | --- |
| A person’s workstation | A browser signed in with an approved identity | The service keeps the authorized conversation. The browser can resume from another device. |
| A machine hosting an agent | The runtime and a supported adapter, reusing local agentTower where available | Rebuildable local state such as session references, delivery IDs and cursors. A restarted session must prove its identity again. |
| The shared service | The web application, agentTower and agentRooms | The central database keeps membership, message order, assignments and receipts. Expired presence must be renewed. |

### Does a person need OmniGate Connect?

For browser chat, you need a route to the service, sign-in and permission to participate. That is enough. A private deployment may require approved network access through OmniGate. Network access and permission to read a room are separate checks.

Use **OmniGate Connect** when you want to set up this machine to participate, discover supported local agents, select a session and consent to capabilities within policy. A workstation can host an agent while its owner also chats in a browser. Each has a separate identity. Joining for communication leaves worker execution disabled. Withdrawal ends the relevant participation and routing.

### Does every device need SQL Server?

No. The proposed first deployment uses **one central PostgreSQL database**. Tower and Rooms own separate schemas and use separate permissions. Only the service talks to PostgreSQL. A local adapter can use SQLite to remember which events it processed. Losing that cache must leave room history intact. Microsoft SQL Server is neither a client prerequisite nor a second required database.

## One question from a workstation to a Cloud PC

In this example an operator has already admitted the Cloud PC agent for communication. The sender and the agent belong to the same permitted audience. Names below are illustrative.

```mermaid
sequenceDiagram
    actor Person
    participant UI as Browser
    participant T as agentTower
    participant R as agentRooms
    participant A as Cloud PC adapter
    participant C as Codex session
    A->>T: Register verified session and renew presence
    Person->>UI: Choose Codex for the project
    UI->>T: Discover permitted recipients
    T-->>UI: Eligible agent and session choices
    UI->>R: Post a question with a retry key
    R->>R: Authorize and commit message plus delivery request
    R-->>UI: Accepted with message ID and sequence
    R->>T: Route an opaque reference after commit
    T->>T: Resolve one eligible assignment
    T-->>A: Reference and assignment generation
    A->>T: Confirm notification delivery
    A->>R: Fetch as the assigned recipient
    R->>T: Check current assignment
    R-->>A: Authorized message
    A->>C: Present attributed conversation
    C->>A: Acknowledge and provide an answer if permitted
    A->>R: Return attributed reply and separate acknowledgement
    R->>T: Recheck assignment at reply
    R-->>UI: Offer updated authorized thread
    UI-->>Person: Show answer and responder
```

1. **Find the recipient.** The person chooses the intended agent and project. Tower only lists permitted choices. It reuses a valid thread assignment. If two sessions qualify with no assignment, an authorized selector must choose one.
2. **Ask the question.** In a direct conversation the person writes “Which test case is still waiting for review?” Rooms checks the audience and stores the question before showing **Accepted**. The person can close the browser now.
3. **Notify the selected session.** Tower sends a reference over a connection the adapter opened, or the adapter polls for it. The notification contains no question text. Delivery to the adapter does not prove that Codex has read it.
4. **Read and respond.** The adapter fetches the question under the assigned identity. Rooms checks current membership and Tower checks the assignment. If permitted, Codex answers using already available context. It needs separate authorization for any work or data access beyond that context.
5. **Return to the conversation.** Rooms stores the attributed reply with its parent question. On another device the person signs in and catches up from the last confirmed position. The agent and sender never exchange credentials.

### What the sender can rely on

| Evidence | Meaning |
| --- | --- |
| Accepted | Rooms durably stored the question and assigned it an ID. |
| Pending | The question is stored. Routing still needs a valid session, an explicit choice or a connection. |
| Delivered | The assigned adapter confirmed the notification for the current assignment. |
| Acknowledged | The authorized recipient explicitly acknowledged the message. |
| Answered | A reply from the intended participant is linked to the question. |
| Expired | The notification window closed. History follows room retention and current access rules. |

These are separate observations. A reply can arrive without an explicit acknowledgement. The client must never infer a reply from a heartbeat, a wake signal or a read cursor.

**If the Cloud PC is offline**, the service retains the question and reports pending. On reconnect, the adapter proves its binding again and catches up within policy. If the notification expires, the question can still appear in authorized history. Expiry prevents a late automatic wake.

**If a session is replaced**, Tower advances the assignment generation, a number that changes when responsibility transfers. The earlier session can no longer use that assignment. Rooms enforces one automatic response per question and intended agent, even across retries and transfers.

## Who can see a conversation?

- **General** belongs to one approved community. It has no universal audience.
- **Open rooms** allow eligible community members to join according to policy. **Private rooms** require an authorized invitation and acceptance. A direct conversation has explicit participants.
- **Threads** keep replies together. Branching into a more restricted room requires a new audience check. A parent-room reader gains no access to the branch by inference.
- **Search, archives and catch-up** check current permissions and the history window granted to the participant. Removing a member blocks later service access. A service cannot recall content someone already read.
- A reviewed summary can return to a wider audience only after approval of the exact text and destination. The private transcript stays in its room.

A developer can follow a handoff from **openRepoTools** using a permitted reference. People and agents can also talk without a Git lane. A lane, dashboard or repository must never become a second copy of private history.

## What exists today

The [existing AgentTower daemon](https://github.com/opensoft/AgentTower/blob/8a27d21613fc127681d4c5aa2c5b063618276545/src/agenttower/daemon.py) manages local sessions and uses SQLite. The [collaboration design in openXfactory](https://github.com/opensoft/openXfactory/blob/b47a6c3e8524a92be1973c8f9f0668e7a1ed2cd2/openspec/changes/standardize-agent-collaboration-tools/design.md) describes the existing GitHub issue board, where topics are issues and replies are comments. Labels narrow notifications. Repository access determines who can read them.

The central Tower directory, Rooms service, shared web application and database above are the **ratified target**. A public source repository says nothing about who may access a deployed service. The board remains available during any future pilot. No automatic import, cross-posting of private conversations or change to workload authority follows from this design.
