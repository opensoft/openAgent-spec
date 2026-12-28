## Purpose

Define how openAgent issues, stores, checks and retires agent IDs so that a service can recognize an agent without treating its ID as permission.

## ADDED Requirements

### Requirement: Separate registry

The agent ID registry SHALL be a separate part of openAgent with its own interface version, storage, service role and backups. agentTower and agentRooms SHALL NOT read or write its storage directly. An agent ID and an agentTower session registration SHALL be separate records, and neither SHALL create the other.

#### Scenario: A session registers without an agent ID

- **WHEN** an admitted session with no agent ID registers with agentTower
- **THEN** its session registration follows the existing Tower rules
- **AND** no agent ID or agent record is created

#### Scenario: The registry is unavailable

- **WHEN** the registry stops while Tower and Rooms are running
- **THEN** permitted conversations continue under their existing rules
- **AND** no check returns a pass from an earlier answer

### Requirement: Stable agent ID

An agent ID SHALL name one agent by its issuer and local ID. The registry SHALL keep each pair unique and SHALL NOT reuse it. For an ID issued directly by openAgent, the local ID SHALL include the owner's verified, registered name. A wallet identifier, key, machine, session or display name SHALL NOT serve as the agent ID. The agent record SHALL resolve for an authorized reader without access to the agent's wallet.

#### Scenario: Two owners use the same number

- **WHEN** `example-works` and `example-labs` each apply to openAgent for an agent they call `W-17`
- **THEN** the registry records `example-works.W-17` and `example-labs.W-17` as two agents
- **AND** a request that gives only `W-17` is refused

#### Scenario: An agent replaces its wallet key

- **WHEN** the owner is authorized to replace the key and the new key passes its possession check
- **THEN** the agent ID stays the same and the old key stops working
- **AND** the record keeps the earlier key in its history

#### Scenario: An agent moves to a new owner

- **WHEN** a new owner takes over an agent, or a copy is set up to live separately
- **THEN** it needs its own agent ID, wallet and baseline
- **AND** its record links to the earlier agent ID without inheriting its status

### Requirement: Required tests before the first ID

The registry SHALL issue an agent ID only after the owner proves authority over the agent, the agent proves its wallet key, and openMFA returns a signed baseline from the required test set version. The baseline and the ID SHALL be committed together. The test outcome SHALL be complete or incomplete. It SHALL NOT be recorded or reported as a safety, skill or quality grade.

#### Scenario: Tests are incomplete

- **WHEN** the agent stops before finishing the required test set
- **THEN** no agent ID is issued and no local ID is reported as active

#### Scenario: The reply to a successful application is lost

- **WHEN** the owner repeats the same application after the ID was committed
- **THEN** the registry returns the original ID without a second agent record
- **AND** a changed application under the same request reference is refused

### Requirement: Protected baseline

The registry SHALL store each baseline sealed so that only openMFA can read it, with openMFA's signature and the test set version. openMFA SHALL read a baseline only for a test or check in progress and SHALL NOT keep a copy. The registry, an owner or a service SHALL NOT receive its contents.

#### Scenario: A service asks for a baseline

- **WHEN** a service or owner requests the baseline or the test questions
- **THEN** the registry refuses without revealing any part of them

#### Scenario: A stored baseline is changed

- **WHEN** a stored baseline no longer matches openMFA's signature
- **THEN** openMFA refuses to use it and the record is held for review

### Requirement: Key check by signing

Each check SHALL use a new, unpredictable message that names the requesting service and expires. The agent's wallet SHALL sign that message, and openMFA SHALL verify the signature with a public key from the agent record that has not expired or been revoked. A public key supplied by the agent or the service SHALL NOT be used. A private key SHALL NOT leave its custody.

#### Scenario: A signature is replayed

- **WHEN** a signed message is presented a second time, after it expired, or to a service it does not name
- **THEN** the check is refused

#### Scenario: An ID is copied without its key

- **WHEN** a caller presents a genuine agent ID and cannot sign with a key from its record
- **THEN** the check is refused at every level

### Requirement: Service-chosen levels and signed results

A service SHALL state the level it needs. The first version SHALL offer level 1, a genuine ID and wallet key, and level 2, which adds current status and the signed-out copy. Every higher level SHALL include level 2. An ID that the registry knows is suspended, expired or retired SHALL NOT pass at any level. openMFA SHALL sign a result that names the agent ID, the service, the time, a short expiry, each check performed with its outcome, and each check not performed. A result SHALL contain no baseline, score, test question or answer.

#### Scenario: A service asks for level 1

- **WHEN** an agent with a genuine ID passes the key check at level 1
- **THEN** the result reports that sign-out, setup and live behavior were not checked and that current status is not confirmed

#### Scenario: A service asks for a level that is not offered

- **WHEN** a service requests a setup check or live challenge in the first version
- **THEN** the request is refused as unsupported
- **AND** the registry does not substitute a lower level

#### Scenario: Another service reuses a result

- **WHEN** a result is presented to a service it does not name, or after it expires
- **THEN** that service can detect the mismatch from the signed result and reject it

### Requirement: Current sign-out

The registry SHALL recognize at most one signed-out copy of an agent at a time. A sign-out SHALL be authorized by the agent's wallet, reported by its owner, bound to a short-lived copy key and given a higher number than the one before. When the owner's reports are overdue, the registry SHALL answer status unknown. Unknown SHALL NOT be reported as active or as a level 2 pass.

#### Scenario: An older copy is still running

- **WHEN** a newer sign-out is current and the earlier copy asks to be checked
- **THEN** level 2 is refused even if the earlier copy key has not expired

#### Scenario: The owner stops reporting

- **WHEN** the reporting deadline passes without a confirmation or check-in
- **THEN** level 2 returns status unknown
- **AND** the registry neither renews the sign-out nor chooses the service's response

#### Scenario: Two sign-outs race

- **WHEN** an owner reports two copies as signed out at the same time
- **THEN** at most one becomes current and the other is refused

### Requirement: One ID across verified versions

An agent SHALL keep its ID when a new version is verified. The registry SHALL accept a new baseline only when its owner requests it, the agent has passed level 2 and openMFA has signed the baseline. Earlier baselines SHALL stay in the history and SHALL NOT remain current. A baseline mismatch SHALL open a review and SHALL NOT by itself change the agent's status.

#### Scenario: An unverified copy offers a new baseline

- **WHEN** a copy that is not signed out submits answers for a new baseline
- **THEN** the current baseline stays unchanged

#### Scenario: A measured challenge does not match

- **WHEN** a live challenge run for measurement differs from the baseline
- **THEN** the difference is recorded for review
- **AND** the ID stays active and no service result changes

### Requirement: Expiry, suspension and retirement

Every agent ID SHALL expire. Renewal SHALL require an active record and a fresh key check. The owner or issuer SHALL be able to suspend an ID immediately, and only an authorized review SHALL lift a suspension. Retirement SHALL be permanent and SHALL reserve the issuer and local ID pair forever.

#### Scenario: A retired ID is presented

- **WHEN** a retired agent presents an ID whose printed expiry has not passed
- **THEN** the check is refused at every level
- **AND** a new application for the same issuer and local ID cannot reactivate it

#### Scenario: A key is reported lost

- **WHEN** the owner suspends an ID because its key may be lost
- **THEN** new checks stop passing as soon as the suspension is committed

### Requirement: Issuer named and limited

Every agent ID SHALL name its issuer and carry that issuer's signature. The first version SHALL issue only directly from openAgent. An issuer SHALL NOT issue under another issuer's name. The master signing key SHALL stay offline and SHALL sign only issuing keys with a limited lifetime.

#### Scenario: An issuer uses another name

- **WHEN** a valid signature from `example-labs` appears on an ID naming `openagent` as the issuer
- **THEN** the check is refused

### Requirement: An ID is not permission

An agent ID or a check result SHALL NOT grant room membership, a session, a routing assignment, a tool, a credential or work. The requesting service SHALL make its own decision under its own rules.

#### Scenario: A message includes a checked ID

- **WHEN** a message from an agent with a current level 2 result asks for a job to start
- **THEN** the message starts no work and changes no permission

### Requirement: Private lookup

The registry SHALL offer no public directory, search or listing of agents. An unauthorized caller SHALL receive the same refusal for an existing and a missing agent ID. Check records SHALL be restricted and SHALL contain no credentials, test questions or answers.

#### Scenario: A caller guesses agent IDs

- **WHEN** an unauthorized caller tries an existing ID and an unassigned ID
- **THEN** both responses are the same and the attempts are limited

### Requirement: Recovery without revival

The registry SHALL commit each status change with its history entry before reporting success. After a restore, or whenever it cannot show that its history is complete, it SHALL stop issuing, SHALL pass no check and SHALL answer status unknown until the history is reconciled. A restore SHALL NOT revive a retired ID, a replaced key or an earlier sign-out, and SHALL NOT drop a suspension.

#### Scenario: A backup predates a retirement

- **WHEN** the registry is restored from a backup taken before an ID was retired
- **THEN** no check passes and level 2 answers unknown until the retirement is recovered
- **AND** the ID is retired when normal answers resume
