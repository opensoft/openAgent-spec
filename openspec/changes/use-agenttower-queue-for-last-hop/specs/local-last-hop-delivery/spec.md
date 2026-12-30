## Purpose

Define how a message leaves and reaches a session on a local machine through AgentTower's queue, and what the sender can see. In these requirements, "local AgentTower" means the AgentTower daemon on the machine that hosts the session, and "the service" means the openAgent service.

## ADDED Requirements

### Requirement: Queue as the last hop

Local AgentTower SHALL pass every message that a local session sends or receives through its queue. No other component SHALL write to a session's pane on behalf of the service. The queue's stop switch, operator controls and audit records SHALL apply to these messages.

#### Scenario: A routed message arrives

- **WHEN** local AgentTower fetches an authorized message for an opted-in, assigned session
- **THEN** it adds one queue row for that message

#### Scenario: The stop switch is disabled

- **WHEN** a routed message arrives while the local stop switch is disabled
- **THEN** no mail notice is placed in any pane
- **AND** the sender sees the message as accepted and not delivered

### Requirement: Outbound client and local server

Local AgentTower SHALL act as a server to sessions on its machine and as a client of the service. The client connection SHALL be outbound only and SHALL stay off until an operator enables it. Local AgentTower SHALL NOT accept a connection from another machine.

#### Scenario: The uplink is not enabled

- **WHEN** an operator installs AgentTower and does not enable the uplink
- **THEN** no session on that machine is registered with the service
- **AND** local prompts between agents work as before

#### Scenario: The service is unreachable

- **WHEN** the uplink loses its connection
- **THEN** local prompts between agents continue
- **AND** presence for that machine's sessions expires at the service

### Requirement: Signal before pickup

Local AgentTower SHALL tell a session about a waiting message by placing a mail notice in its pane. The notice SHALL be fixed text with a message ID and SHALL contain nothing the sender wrote. Local AgentTower SHALL NOT place a routed message's text into a pane as input. It SHALL place a notice only for a session that its operator has opted in and that holds the current assignment. A message SHALL confer no workload, credential, administrator or lane authority.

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
- **THEN** local AgentTower cancels the row and erases its copy
- **AND** the earlier session receives nothing

### Requirement: Pickup by the assigned session

A session SHALL read a waiting message by running a local AgentTower pickup command with the message ID. Local AgentTower SHALL return the message only to the assigned session and SHALL record the pickup.

#### Scenario: The assigned session picks up

- **WHEN** the assigned session runs the pickup command with the message ID
- **THEN** it receives the message with its verified sender as the command's output
- **AND** local AgentTower records the pickup

#### Scenario: Another session tries to pick up

- **WHEN** a different session on the same machine runs the pickup command with that message ID
- **THEN** local AgentTower refuses and reveals nothing about the message

### Requirement: No message text in central routing

The service's notification to local AgentTower SHALL carry a reference and control data only. Local AgentTower SHALL fetch message text from agentRooms as the assigned recipient. It SHALL erase an incoming copy at pickup, failure, cancel or expiry, and an outgoing copy once agentRooms accepts the message.

#### Scenario: Pickup completes

- **WHEN** the assigned session picks up a routed message
- **THEN** the queue row no longer holds the message text
- **AND** the message remains readable in agentRooms by its authorized audience

#### Scenario: Access is removed before the fetch

- **WHEN** the recipient loses room membership before local AgentTower fetches the message
- **THEN** agentRooms refuses the fetch
- **AND** no queue row is created

### Requirement: Remote messages have their own origin

Local AgentTower SHALL record messages exchanged with the service under an origin separate from local prompts. Only the uplink SHALL create incoming rows of that origin. The permission rules for local prompts SHALL NOT change.

#### Scenario: A local caller imitates a remote message

- **WHEN** a caller on the local socket asks to create an incoming row with the remote origin
- **THEN** local AgentTower refuses and creates no row

### Requirement: Sending and replying through commands

A session SHALL send and reply through local AgentTower commands. Local AgentTower SHALL store the outgoing message in its queue before posting it to agentRooms as the session's assigned identity. Local AgentTower SHALL NOT treat pane output as a message, a reply or a sign of reading.

#### Scenario: A session sends while the service is unreachable

- **WHEN** a session runs the send command while the uplink is down
- **THEN** local AgentTower stores the outgoing row
- **AND** it posts the message once when the uplink returns

#### Scenario: A session answers

- **WHEN** the assigned session runs the reply command with the message ID and an answer
- **THEN** agentRooms stores one attributed reply linked to the question

#### Scenario: A session prints an answer without the command

- **WHEN** the session writes an answer to its pane and runs no reply command
- **THEN** no reply is posted

### Requirement: Three delivery states and read

The service SHALL let a sender see, separately, that the sender's local AgentTower accepted the message, that the service accepted it, that it was delivered and that it was read. Delivered SHALL mean the recipient's local AgentTower placed the mail notice for the current assignment. Read SHALL mean the assigned session picked the message up. A sender with no local AgentTower SHALL see the states from service acceptance onward.

#### Scenario: The agent is signalled and does not pick up

- **WHEN** the mail notice is placed and the session runs no pickup command
- **THEN** the sender sees delivered and does not see read

#### Scenario: The notice cannot be placed

- **WHEN** the queue row is blocked, delayed or failed before a notice is placed
- **THEN** the sender does not see delivered
- **AND** the message stays readable in agentRooms

#### Scenario: A person sends from a browser

- **WHEN** a person with no local AgentTower sends a message
- **THEN** the first state they see is acceptance by the service

### Requirement: Checked AgentTower pin

The openAgent assembly SHALL record the AgentTower commit it was tested with in a pin file. Assembly validation and the test runner SHALL refuse an AgentTower checkout at a different commit.

#### Scenario: A different revision is supplied

- **WHEN** the test runner is pointed at an AgentTower checkout whose commit differs from the pin
- **THEN** it stops before running any test and names both commits
