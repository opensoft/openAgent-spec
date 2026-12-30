## Purpose

Define how openAgent issues, stores, checks and retires agent IDs so that a service can recognize an agent without treating its ID as permission. The part of openAgent that does this is agentRegistrar. In these requirements, "the registry" means agentRegistrar and the agent ID registry it keeps.

## ADDED Requirements

### Requirement: Separate registry

agentRegistrar SHALL be a separate part of openAgent with its own interface version, storage, service role and backups. agentTower and agentRooms SHALL NOT read or write its storage directly. An agent ID and an agentTower session registration SHALL be separate records, and neither SHALL create the other.

#### Scenario: A session registers without an agent ID

- **WHEN** an admitted session with no agent ID registers with agentTower
- **THEN** its session registration follows the existing Tower rules
- **AND** no agent ID or agent record is created

#### Scenario: The registry is unavailable

- **WHEN** the registry stops while Tower and Rooms are running
- **THEN** permitted conversations continue under their existing rules
- **AND** no check returns a pass from an earlier answer

### Requirement: Unique organizations

The registry SHALL register an organization before it issues an ID for that organization's agents. Each organization SHALL have a unique short name and a verified legal record. The legal record SHALL hold its full legal name, the county, state and country where it is registered, or the closest official equivalent, and its registration number there. An openAgent reviewer SHALL compare the organization's official registration record with the public register before the organization is registered, and the registry SHALL record who checked it and when. A mailing address SHALL NOT be used to tell organizations apart. The registry SHALL refuse a short name that another organization already has. It SHALL also refuse a place of registration and registration number that another organization already has. A short name SHALL NOT be reassigned to a different organization.

#### Scenario: A second organization asks for a used name

- **WHEN** an organization applies with a short name that is taken, or that differs only in letter case or punctuation
- **THEN** the registry refuses the name and changes no existing record

#### Scenario: Two organizations have the same legal name

- **WHEN** an applicant has the same legal name as a registered organization but is registered in a different county, state or country
- **THEN** the registry can register it under a different short name
- **AND** an applicant with the same legal name and place of registration but a different registration number is held for review

#### Scenario: An organization is already registered

- **WHEN** an applicant gives a place of registration and registration number that are already on record
- **THEN** the registry refuses the application and changes no existing record

#### Scenario: The registration cannot be confirmed

- **WHEN** the reviewer cannot match the registration record with the public register
- **THEN** the organization is not registered and none of its agents receives an ID

#### Scenario: An organization changes its name

- **WHEN** a registered organization changes its short or legal name after verification
- **THEN** its agents keep their numbers
- **AND** the earlier short name stays reserved

### Requirement: Agent name and number

Each agent SHALL have a name made of its organization's short name and a local name that the organization has not used before. Each agent registered with openAgent SHALL also have a number that openAgent assigns once and never reuses. The full number SHALL be an object identifier under a verified company number and SHALL be exchanged as text. A wallet identifier, key, machine, session or display name SHALL NOT serve as the agent's identity. The agent record SHALL resolve for an authorized reader without access to the agent's wallet.

#### Scenario: Two organizations use the same local name

- **WHEN** `example-works` and `example-labs` each register an agent they call `W-17`
- **THEN** the registry records `example-works/W-17` and `example-labs/W-17` with different numbers
- **AND** a request that gives only `W-17` is refused

#### Scenario: An organization repeats a local name

- **WHEN** `example-works` applies for a second `W-17`, or for one whose earlier agent was retired
- **THEN** the registry refuses the application and assigns no number

#### Scenario: Another registry has the same short number

- **WHEN** a system receives number `10427` under a different company number
- **THEN** the full numbers differ and openAgent does not treat it as its own agent

#### Scenario: An example number reaches real use

- **WHEN** a deployment that issues real IDs receives a full number under the example company number `32473`
- **THEN** it refuses the number

#### Scenario: An agent moves to a new owner

- **WHEN** a new owner takes over an agent, or a copy is set up to live separately
- **THEN** it needs its own name, number, wallet and baseline
- **AND** its record links to the earlier number without inheriting its status
- **AND** the earlier ID is retired if the agent has a new owner

### Requirement: Main key and copy keys

Every agent ID SHALL name the agent's current main key. The main key SHALL NOT answer a check or a test question. The registry SHALL accept a copy key only with an authorization that the current main key signed and that names the copy key, its sign-out number, its start and its end. The registry SHALL replace a main key only when the owner is authorized to replace it and the new main key has signed a copy key authorization for that replacement. The replacement SHALL end the earlier main key, every copy key it authorized and the ID that names it. The registry SHALL issue a new ID with the same name, number and status, and SHALL report the earlier one as expired.

#### Scenario: An agent replaces its main key

- **WHEN** the registry accepts a new main key for an agent
- **THEN** the name and number stay the same, and the earlier main key and its copy keys stop working
- **AND** the record keeps the earlier keys in its history

#### Scenario: A suspended agent replaces a lost key

- **WHEN** the main key is replaced while the ID is suspended
- **THEN** the new ID is suspended too, until an authorized review lifts the suspension

#### Scenario: A copy key has no valid authorization

- **WHEN** an owner reports a copy key that the current main key did not authorize
- **THEN** the registry refuses it and the current sign-out is unchanged

### Requirement: Required tests before the first ID

The registry SHALL issue an agent ID only after the owner proves authority over the agent, the application gives the agent's main key and a first copy key that the main key authorized, and openMFA returns a signed baseline for that application from the required test set version. The agent SHALL prove the copy key to openMFA before the first question. The registry SHALL refuse a baseline whose label names another application or key. The number, baseline and ID SHALL be committed together, and the registry SHALL confirm storage to openMFA only after that commit. The first copy key SHALL become the agent's first sign-out when the ID is issued. The test outcome SHALL be complete or incomplete. It SHALL NOT be recorded or reported as a safety, skill or quality grade.

#### Scenario: Tests are incomplete

- **WHEN** the agent stops before finishing the required test set
- **THEN** no agent ID is issued and no number is assigned

#### Scenario: A baseline belongs to another application

- **WHEN** a signed baseline names a different request reference or copy key
- **THEN** the registry refuses it and issues no ID

#### Scenario: The reply to a successful application is lost

- **WHEN** the owner repeats the same application after the ID was committed
- **THEN** the registry returns the original ID and number without a second agent record
- **AND** a changed application under the same request reference is refused

### Requirement: Protected baseline

The registry SHALL store each baseline sealed so that only openMFA can read it, with openMFA's signature and the test set version. It SHALL keep the newest lock that openMFA signed for each baseline beside it, and SHALL NOT be able to open either one. openMFA SHALL read a baseline only for a test or check in progress. It SHALL delete its own sealed copy when the registry confirms storage or when the run's deadline passes, whichever comes first. The registry, an owner or a service SHALL NOT receive its contents.

#### Scenario: A service asks for a baseline

- **WHEN** a service or owner requests the baseline or the test questions
- **THEN** the registry refuses without revealing any part of them

#### Scenario: The reply with the baseline is lost

- **WHEN** the registry asks for the baseline again before the run's deadline
- **THEN** openMFA returns the same sealed baseline and the agent takes no test twice
- **AND** a new run is needed if the deadline has passed

#### Scenario: A stored baseline is changed

- **WHEN** a stored baseline no longer matches openMFA's signature
- **THEN** openMFA refuses to use it and the record is held for review

### Requirement: Verified service names

The registry SHALL know each service by one name that it verified before the service's first check. The name SHALL be a domain name that the service's own connection proves. The registry SHALL take the name from the authenticated service and never from the text of a request. A service without a verified name SHALL NOT request a check. When the registry itself needs a test run or a check, it SHALL name itself as the service.

#### Scenario: A service gives another service's name

- **WHEN** the service verified as `app.example` asks for a check that names `portal.example`
- **THEN** the registry refuses and no message is sent to the agent

#### Scenario: The registry checks an agent for itself

- **WHEN** an owner asks to renew an ID or to record a new version
- **THEN** the message to the agent names the registry as the service

### Requirement: Key check by signing

Each check SHALL use a new, unpredictable message that names the requesting service by its verified name and expires. A copy key in the agent's wallet SHALL sign that message, and openMFA SHALL verify the signature with a public copy key from the agent record that has not expired or been ended. A public key supplied by the agent or the service SHALL NOT be used. A private key SHALL NOT leave its custody.

#### Scenario: A signature is replayed

- **WHEN** a signed message is presented a second time, after it expired, or to a service it does not name
- **THEN** the check is refused

#### Scenario: An ID is copied without its key

- **WHEN** a caller presents a genuine agent ID and cannot sign with a key from its record
- **THEN** the check is refused at every level

### Requirement: Status stated after the key check

The registry SHALL state an agent's status only when openMFA asks for it during a check that the registry started. The registry SHALL read the status when that request arrives and SHALL answer with a signed statement that expires shortly. The statement SHALL repeat the random value from openMFA's request and name the agent, the ID presented and the key. It SHALL say whether the ID is active, suspended, expired or retired, whether the key can still be used, whether the key belongs to the signed-out copy and whether the owner's confirmations are overdue. The registry SHALL NOT send a status before openMFA asks.

#### Scenario: An ID is suspended during a check

- **WHEN** a suspension is committed after the agent receives its message and before openMFA asks for the status
- **THEN** the statement says that the ID is suspended and the check is refused at every level

#### Scenario: openMFA has not asked

- **WHEN** the registry starts a check
- **THEN** its request carries no status that openMFA could use later

### Requirement: Service-chosen levels and signed results

A service SHALL state the level it needs and give its own reference for the check. The first version SHALL offer level 1, a genuine and active ID with a copy key that can still be used, and level 2, which adds the signed-out copy and its owner's confirmations. Every higher level SHALL include level 2. An ID that the registry knows is suspended, expired or retired SHALL NOT pass at any level. A check SHALL end as passed, unknown or refused. openMFA SHALL sign a result only when a check ends as passed or unknown. The result SHALL name the outcome, the level, the agent's name and full number, the service, the service's reference, the time and an expiry of at most 60 seconds. It SHALL list each check performed with its outcome, whether openMFA checked it or the registry stated it, and each check not performed. A result SHALL contain no baseline, score, test question or answer.

#### Scenario: A service asks for level 1

- **WHEN** an agent with a genuine ID passes the key check at level 1
- **THEN** the result reports that the registry stated the ID is active and that sign-out, setup and live behavior were not checked

#### Scenario: A service asks for a level that is not offered

- **WHEN** a service requests a setup check or live challenge in the first version
- **THEN** the request is refused as unsupported
- **AND** the registry does not substitute a lower level

#### Scenario: A check is refused

- **WHEN** a check is refused for any reason
- **THEN** the service receives a refusal and no signed result

#### Scenario: Another service reuses a result

- **WHEN** a result is presented to a service it does not name, carries a reference that service did not send, or has expired
- **THEN** that service can detect the mismatch from the signed result and reject it

### Requirement: Current sign-out

The registry SHALL recognize at most one signed-out copy of an agent at a time. A sign-out SHALL be authorized by the agent's main key, reported by its owner, bound to a short-lived copy key and given a higher number than every one before. A fresh key for a copy that is already running SHALL count as a new sign-out. The owner SHALL confirm the sign-out at a set interval until it reports check-in. Check-in SHALL end that copy's key. After two confirmations in a row are missed, the registry SHALL state that they are overdue and level 2 SHALL end as unknown. Unknown SHALL NOT be reported as active or as a level 2 pass.

#### Scenario: An older copy is still running

- **WHEN** a newer sign-out is current and the earlier copy asks to be checked
- **THEN** level 2 is refused even if the earlier copy key has not expired

#### Scenario: A checked-in copy keeps running

- **WHEN** a copy that its owner checked in asks to be checked
- **THEN** it is refused at every level, even if its copy key had time left

#### Scenario: The owner stops reporting

- **WHEN** two confirmations in a row are missed and no check-in was reported
- **THEN** level 2 ends as unknown
- **AND** the registry neither renews the sign-out nor chooses the service's response

#### Scenario: One confirmation is missed

- **WHEN** one confirmation is missed and the next one arrives on time
- **THEN** level 2 does not end as unknown

#### Scenario: A copy outlives its key

- **WHEN** a copy key expires and the agent's main key has not authorized a fresh one
- **THEN** the copy is refused at every level

#### Scenario: Two sign-outs race

- **WHEN** an owner reports two copies as signed out at the same time
- **THEN** at most one becomes current and the other is refused

### Requirement: One ID across verified versions

An agent SHALL keep its name and number when a new version is verified. The registry SHALL accept a new baseline only when its owner requests it, the agent has passed level 2 and openMFA has signed the baseline. The application and each later version SHALL carry a fingerprint of the agent's declared setup. The registry SHALL record it with the baseline as the owner's statement and SHALL give the owner a reference to that baseline that reveals none of its contents. Earlier baselines SHALL stay in the history and SHALL NOT remain current. A baseline mismatch SHALL open a review and SHALL NOT by itself change the agent's status.

#### Scenario: An unverified copy offers a new baseline

- **WHEN** a copy that is not signed out submits answers for a new baseline
- **THEN** the current baseline stays unchanged

#### Scenario: A new version is accepted

- **WHEN** the registry accepts the baseline for a new version
- **THEN** the owner receives a baseline reference that new permissions in the agent's wallet can name
- **AND** no check result claims that the setup was checked

#### Scenario: A measured challenge does not match

- **WHEN** a live challenge run for measurement differs from the baseline
- **THEN** the difference is recorded for review
- **AND** the ID stays active and no service result changes

### Requirement: Expiry, suspension and retirement

Every agent ID SHALL expire. Renewal SHALL require an active record and a fresh key check. The owner or issuer SHALL be able to suspend an ID immediately, and only an authorized review SHALL lift a suspension. The registry SHALL tell the owner when an ID is issued, suspended, restored or retired. No change SHALL wait for that notice. Retirement SHALL be permanent and SHALL reserve the name and number forever. The lifetimes of IDs, issuing keys and copy keys and the sign-out confirmation interval SHALL be settings. Their values for real IDs SHALL need separate approval.

#### Scenario: A retired ID is presented

- **WHEN** a retired agent presents an ID whose printed expiry has not passed
- **THEN** the check is refused at every level
- **AND** a new application under the same name cannot reactivate it

#### Scenario: A key is reported lost

- **WHEN** the owner suspends an ID because its key may be lost
- **THEN** new checks stop passing as soon as the suspension is committed

#### Scenario: The issuer suspends an ID

- **WHEN** openAgent suspends an ID that its owner did not ask to suspend
- **THEN** the owner is told, so that it can suspend the agent's wallet
- **AND** the suspension already applies if the notice is delayed

### Requirement: Issuer named and limited

Every agent ID SHALL name its issuer and carry that issuer's signature. The first version SHALL issue only directly from openAgent. An issuer SHALL NOT issue under another issuer's name. The master signing key SHALL stay offline and SHALL sign only issuing keys with a limited lifetime. An issuing key SHALL sign no new ID after its lifetime ends. An ID it signed earlier SHALL remain checkable until that ID expires.

#### Scenario: An issuing key ends before an ID it signed

- **WHEN** an issuing key's lifetime has ended and an ID it signed earlier has not expired
- **THEN** the key signs no new ID
- **AND** the earlier ID can still pass if its record is active and the other checks pass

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

The registry SHALL commit each status change with its history entry before reporting success. After a restore, or whenever it cannot show that its history is complete, it SHALL stop issuing and SHALL give openMFA no status statement until the history is reconciled. No check can then pass and no result is signed. A service that asks SHALL be told that the status is unknown and nothing more. A restore SHALL NOT revive a retired ID, a replaced key or an earlier sign-out, and SHALL NOT drop a suspension.

#### Scenario: A backup predates a retirement

- **WHEN** the registry is restored from a backup taken before an ID was retired
- **THEN** no check passes and services are told that the status is unknown, with no signed result, until the retirement is recovered
- **AND** the ID is retired when normal answers resume

### Requirement: Publicly checkable history

The registry SHALL add each change to an organization, ID, key, baseline or sign-out to an append-only history. It SHALL publish a fingerprint of the whole history to a public blockchain soon after each change, with daily and monthly commitments to a second one. Published data SHALL contain only the fingerprint, the history's length and a format marker. An owner SHALL be able to get a signed copy of each entry about its agents, with a proof that a published fingerprint covers it. A check SHALL NOT read a blockchain to decide a result.

#### Scenario: A past entry is changed

- **WHEN** anyone, including a registry operator, changes or removes an entry that a published fingerprint covers
- **THEN** the history no longer matches that fingerprint
- **AND** an owner holding the signed copy and proof can show the difference

#### Scenario: Someone reads the published data

- **WHEN** a member of the public reads everything the registry wrote to a blockchain
- **THEN** they find no name, number, key, legal record, baseline or status

#### Scenario: A blockchain cannot be reached

- **WHEN** an ID is suspended while no fingerprint can be written
- **THEN** the suspension takes effect at once and checks continue
- **AND** the registry records the gap and publishes a later fingerprint that covers it
