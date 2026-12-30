# Record formats

**openAgent's three formats were ratified on 2026-12-29 for implementation and isolated testing only.** The [decision record](ratification.md) lists the exact files. openWallet and openMFA record their own. This page covers the signed records that openAgent, openWallet and openMFA exchange, and details the three that openAgent signs. [Requirements](specs/agent-id-registry/spec.md) · [Design](design.md)

## The eight records

| Record | Signed by | Used by | What it says |
| --- | --- | --- | --- |
| [Issuing key](../../../contracts/issuing-key-v0.schema.json) | Registry's offline master key | openMFA | This key may sign agent IDs until this date |
| [Agent ID](../../../contracts/agent-id-v0.schema.json) | Issuing key | Wallet, services, openMFA | This name and number belong to this main key |
| [Status statement](../../../contracts/status-statement-v0.schema.json) | Registry's status key | openMFA | How this ID and copy key stand right now |
| Copy key authorization (openWallet) | Agent's main key | Registry, openMFA | This copy key may act until this time |
| Test answer (openMFA) | Agent's copy key | openMFA | This is my answer to this question in this run |
| Agent baseline (openMFA) | openMFA's baseline key | Registry, openMFA | A sealed baseline and its readable label |
| Baseline lock (openMFA) | openMFA's baseline key | Registry, openMFA | The locked key that opens one baseline |
| Agent check result (openMFA) | openMFA's result key | Service | What was checked for you, and what was not |

The ratified challenge and challenge proof are used as they are. The application for an ID and the request for a status are not signed records. They travel over an authenticated connection and are left to the build.

## Rules for every record

- The signature covers a fixed label followed by every other field in [canonical JSON](https://www.rfc-editor.org/rfc/rfc8785.html), as in the ratified proof. The label is the project's name, the record's name and `v0`, then a zero byte, such as `openAgent.agent-id.v0\0`. A signature made for one record therefore fails for every other.
- `key_ref` names the key that signed. It is the SHA-256 of the raw public key, the spelling openWallet already uses.
- A digest of a record covers the complete record, including its signature.
- Times are whole seconds. A start time is included and an end time is not.
- An unknown field, a missing field or an unknown version is refused.

## How the ratified challenge and proof are filled in

| Field | Value for an agent |
| --- | --- |
| `issuer` | openMFA's name |
| `caller_ref` and `tenant` | The registry's short name, such as `openagent` |
| `audience` | The service's domain name. When the registry checks for itself, its own domain name. |
| `subject_ref` | The agent's full number, or `request:` and the request reference before it has one |
| `request_digest` | Null |
| `binding_ref` | Digest of the copy key authorization |
| `binding_revision` | The sign-out number |
| `key_ref` | The copy key |
| `custody_ref` | The custody model in the authorization |

## The order of a check

1. openMFA verifies the issuing key record with the master key that its operator configured, then the agent ID with the issuing key. The ID must have been signed while that key could sign.
2. The agent says which copy key it will use. The registry supplies that key's authorization, and openMFA verifies it with the main key in the agent ID.
3. openMFA sends the challenge. The wallet compares the service with its connection, then signs.
4. openMFA verifies the proof, then asks the registry for a status statement with a new random value.
5. The statement must repeat that value and name the same ID and copy key. openMFA then signs a result or refuses.

## Rules that the formats alone cannot enforce

- A status statement lasts at most 60 seconds.
- A replaced ID is reported as expired. A statement about the new ID never covers the old one.
- An ID that verifies but is not in the registry is refused. Someone who steals an old issuing key could backdate an ID, but the registry has no record of it.
- The example company number `32473` is refused in real use.

## Agreed choices

The project owner agreed to these choices on 2026-12-29.

| Choice | Why |
| --- | --- |
| Add `copy_key_usable` to the status statement | The earlier rule had no way to say that a key has just ended. A copy checked in between the key check and the status could still pass level 1. |
| Use a separate status key that openMFA's operator configures | The master key may sign only issuing keys, and an issuing key should not be in use for every check |
| Give a registry a short name for records and a domain name for its role as a service | Its web address can then change without replacing every ID |
| Write organization short names in lower-case letters, digits and hyphens | Names that differ only by case or punctuation are already refused |

openWallet's and openMFA's pages list the other agreed choices.

## Found while testing

**The first copy key cannot change its name today.** openWallet's existing reference registry ties each key to one subject. It refuses the first copy key when the agent's name changes from the request reference to the new number. The approved design needs that key to become the first sign-out. The build should allow this single change, once, when the ID is issued.

## Examples

The [examples](../../../tests/runtime_contracts/examples/) tell one story across all three repositories, with an invented agent and real signatures. The test keys are public on purpose. Each seed is the SHA-256 of `openAgent public test key: ` followed by its role, such as `main 1` or `registry issuing 1`. Never use one for anything real.
