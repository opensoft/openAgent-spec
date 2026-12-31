## Purpose

Define how a message leaves and reaches a session on a local machine through AgentTower's queue, and what the sender can see. In these requirements, "the local tower" means the AgentTower daemon on the machine that hosts the session, "the central tower" means agentTower's part of the openAgent service, and "the service" means the openAgent service.

## ADDED Requirements

### Requirement: Queue as the last hop

The local tower SHALL pass every message that a local session sends or receives through its queue. No other component SHALL write to a session's pane on behalf of the service. The queue's stop switch, operator controls and audit records SHALL apply to these messages.

#### Scenario: A routed message arrives

- **WHEN** the local tower fetches an authorized message for an opted-in, assigned session
- **THEN** it adds one queue row for that message

#### Scenario: The stop switch is disabled

- **WHEN** a routed message arrives while the local stop switch is disabled
- **THEN** no mail notice is placed in any pane
- **AND** the sender sees the message as accepted and not delivered

### Requirement: Outbound client and local server

The local tower SHALL act as a server to sessions on its machine and as a client of the service. The client connection SHALL be outbound only and SHALL stay off until an operator enables it. The local tower SHALL NOT accept a connection from another machine.

#### Scenario: The uplink is not enabled

- **WHEN** an operator installs AgentTower and does not enable the uplink
- **THEN** no session on that machine is registered with the service
- **AND** local prompts between agents work as before

#### Scenario: The service is unreachable

- **WHEN** the uplink loses its connection
- **THEN** local prompts between agents continue
- **AND** presence for that machine's sessions expires at the service

### Requirement: Signal before pickup

The local tower SHALL tell a session about a waiting message by placing a mail notice in its pane. The notice SHALL be fixed text with a message ID and the pickup command, and SHALL contain nothing the sender wrote. The local tower SHALL NOT place a routed message's text into a pane as input. It SHALL place a notice only for a session that its operator has opted in and that holds the current assignment. A message SHALL confer no workload, credential, administrator or lane authority.

#### Scenario: A message is signalled

- **WHEN** a queue row for a routed message is ready for an opted-in, assigned session
- **THEN** the session's pane receives one mail notice with the message ID
- **AND** the pane receives none of the sender's text

#### Scenario: The session is not opted in

- **WHEN** a routed message is assigned to a session whose operator has not opted in
- **THEN** nothing is placed in that session's pane
- **AND** the sender sees the message as accepted and not delivered

#### Scenario: The session was replaced

- **WHEN** the assignment generation changes before the notice is placed
- **THEN** the local tower cancels the row and erases its copy
- **AND** the earlier session receives nothing

### Requirement: Pickup by the assigned session

A session SHALL read a waiting message by running a the local tower pickup command with the message ID. The local tower SHALL return the message only to the assigned session and SHALL record the pickup.

#### Scenario: The assigned session picks up

- **WHEN** the assigned session runs the pickup command with the message ID
- **THEN** it receives the message with its verified sender as the command's output
- **AND** the local tower records the pickup

#### Scenario: Another session tries to pick up

- **WHEN** a different session on the same machine runs the pickup command with that message ID
- **THEN** the local tower refuses and reveals nothing about the message

### Requirement: No message text in central routing

The service's notification to the local tower SHALL carry a reference and control data only. The local tower SHALL fetch message text from agentRooms as the assigned recipient. It SHALL erase an incoming copy at pickup, failure, cancel or expiry, and an outgoing copy once agentRooms accepts the message.

#### Scenario: Pickup completes

- **WHEN** the assigned session picks up a routed message
- **THEN** the queue row no longer holds the message text
- **AND** the message remains readable in agentRooms by its authorized audience

#### Scenario: Access is removed before the fetch

- **WHEN** the recipient loses room membership before the local tower fetches the message
- **THEN** agentRooms refuses the fetch
- **AND** no queue row is created

### Requirement: Remote messages have their own origin

The local tower SHALL record messages exchanged with the service under an origin separate from local prompts. Only the uplink SHALL create incoming rows of that origin. The permission rules for local prompts SHALL NOT change.

#### Scenario: A local caller imitates a remote message

- **WHEN** a caller on the local socket asks to create an incoming row with the remote origin
- **THEN** the local tower refuses and creates no row

### Requirement: Sending and replying through commands

A session SHALL send and reply through the local tower commands. The local tower SHALL store the outgoing message in its queue before posting it to agentRooms as the session's assigned identity. The local tower SHALL NOT treat pane output as a message, a reply or a sign of reading.

#### Scenario: A session sends while the service is unreachable

- **WHEN** a session runs the send command while the uplink is down
- **THEN** the local tower stores the outgoing row
- **AND** it posts the message once when the uplink returns

#### Scenario: A session answers

- **WHEN** the assigned session runs the reply command with the message ID and an answer
- **THEN** agentRooms stores one attributed reply linked to the question

#### Scenario: A session prints an answer without the command

- **WHEN** the session writes an answer to its pane and runs no reply command
- **THEN** no reply is posted

### Requirement: Three delivery states and read

The service SHALL let a sender see, separately, that the sender's local tower accepted the message, that the service accepted it, that it was delivered and that it was read. Delivered SHALL mean the recipient's local tower placed the mail notice for the current assignment. Read SHALL mean the assigned session picked the message up. A sender with no local tower SHALL see the states from service acceptance onward.

#### Scenario: The agent is signalled and does not pick up

- **WHEN** the mail notice is placed and the session runs no pickup command
- **THEN** the sender sees delivered and does not see read

#### Scenario: The notice cannot be placed

- **WHEN** the queue row is blocked, delayed or failed before a notice is placed
- **THEN** the sender does not see delivered
- **AND** the message stays readable in agentRooms

#### Scenario: A person sends from a browser

- **WHEN** a person with no local tower sends a message
- **THEN** the first state they see is acceptance by the service

### Requirement: Read and acknowledgement stay separate

The service SHALL record read separately from an explicit acknowledgement. An assigned session SHALL remain able to acknowledge a message without answering it.

#### Scenario: An agent reads and does not acknowledge

- **WHEN** the assigned session picks a message up and takes no further step
- **THEN** the sender sees read and does not see acknowledged

### Requirement: Commands that need no integration

The local tower SHALL offer send, pickup, reply and check-mail as commands that any session with a shell can run. Pickup output SHALL begin with fixed guidance naming the verified sender, stating that the message grants no authority and showing how to reply. Where the local tower also offers these operations as MCP tools, the tools SHALL apply the same checks as the commands.

#### Scenario: A session with no setup receives mail

- **WHEN** an opted-in session with no runtime-specific setup is signalled
- **THEN** the notice shows the command to run
- **AND** running it returns the guidance followed by the message

#### Scenario: A tool and a command are used for the same message

- **WHEN** a session picks a message up through an MCP tool and then runs the pickup command for it
- **THEN** the message is recorded as read once

### Requirement: Sessions that cannot be signalled

The local tower SHALL signal only sessions it can reach through a supported channel. A registered session outside such a channel SHALL still be able to send, check mail, pick up and reply by command.

#### Scenario: A session outside tmux checks its mail

- **WHEN** a registered session outside tmux runs check-mail and picks up a waiting message
- **THEN** the sender sees read
- **AND** the sender does not see delivered

### Requirement: One gate for every channel

Every channel the local tower uses to signal or deliver to a session SHALL sit behind the queue's permission checks and stop switch.

#### Scenario: A native channel is added

- **WHEN** the local tower gains a native channel for a runtime and the stop switch is disabled
- **THEN** nothing is signalled or delivered through that channel

### Requirement: Session identity over the uplink

A local tower SHALL enroll under the existing operator admission rules before it registers a session. A session SHALL NOT need an agent ID to communicate. The directory SHALL show a session as verified only after its agent ID passed a current check.

#### Scenario: A session has no agent ID

- **WHEN** an admitted session with no agent ID registers through an enrolled local tower
- **THEN** it can send and receive under the existing rules
- **AND** the directory does not show it as verified

#### Scenario: A local tower is not enrolled

- **WHEN** a local tower that no operator admitted opens an uplink
- **THEN** the service registers none of its sessions

### Requirement: Checked AgentTower pin

The openAgent assembly SHALL record the AgentTower commit it was tested with in a pin file. Assembly validation and the test runner SHALL refuse an AgentTower checkout at a different commit.

#### Scenario: A different revision is supplied

- **WHEN** the test runner is pointed at an AgentTower checkout whose commit differs from the pin
- **THEN** it stops before running any test and names both commits
