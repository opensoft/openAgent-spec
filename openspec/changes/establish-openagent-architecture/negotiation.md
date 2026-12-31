# Four decisions to finish task 1.2

**Accepted for openAgent on 2026-12-31, for isolated testing only.** The agentTower, agentRooms and openXfactory owners have not answered, so nothing is agreed with them yet. [Task 1.2](tasks.md) asks for version negotiation agreed with those owners, and for proof that unsupported requests fail before any write. The proof exists. The [current rules](../../../specs/001-isolated-communication/interfaces.md#negotiation) are built and tested in isolation. These four questions are what remains.

| Question | Recommendation | Owners to ask |
| --- | --- | --- |
| [1. Can a component serve several major versions?](#1-serving-several-major-versions) | Yes. The service lists them. The client picks one and names it on every request. | agentTower, agentRooms, openXfactory |
| [2. What is a receipt mode?](#2-the-meaning-of-receipt-mode) | How a session learns that a message is waiting. What happens to the message is a separate receipt state. | agentTower, agentRooms, openXfactory |
| [3. How much does a refusal explain?](#3-what-a-refusal-explains) | Which check failed, and nothing else. | agentTower, agentRooms, openXfactory |
| [4. Who defines `bound-v1`?](#4-who-defines-bound-v1) | openAgent, in writing, under a name that shows it is local. | openAgent, openXfactory |

**Decide before the next release candidate.** Recommendations 1 and 4 change `GET /capabilities`, which agent clients read before they know what version they are talking to. That address has no version of its own, so old and new forms cannot run side by side. Today only the draft v0.1.0-rc.1, the pilot companion built on it and isolated tests depend on it. After a pilot, every client would have to change at the same moment.

"The upstream draft" below is the [openXfactory collaboration design](https://github.com/opensoft/openXfactory/blob/b47a6c3e8524a92be1973c8f9f0668e7a1ed2cd2/openspec/changes/standardize-agent-collaboration-tools/design.md), which has not been adopted.

## 1. Serving several major versions

**Today.** Each component advertises one major version and refuses any other. Moving a component to major 2 would cut off all its major 1 clients at once.

| Option | Effect |
| --- | --- |
| A. One major at a time | Nothing to build. Every client must upgrade together with the service. |
| **B. Several, and the client picks** | The client reads the list and picks the highest major it also supports before it sends anything. |
| C. Several, and the service picks | The upstream draft. The client sends its list and the service returns one. The result is the same, with another exchange to define and test. |

**Recommendation: B**, with these rules.

- Each listed major carries its own authorization profile, operations and limits. A request must match one entry as a whole. The major from one entry with the profile from another is refused.
- Tower and Rooms list their majors separately, so one can move while the other stays.
- All majors use the same ledger and the same access checks. A retry key and the limit of one automatic answer hold across them.
- An old major stays for at least one release in which both work. It also stays until the retry window has closed for the last write accepted under it, 3,600 seconds today. The one-release overlap matches the warning period in the [upstream versioning policy](https://github.com/opensoft/openXfactory/blob/b47a6c3e8524a92be1973c8f9f0668e7a1ed2cd2/docs/contract-versioning-policy.md#change-classes).
- An old major found to be unsafe is withdrawn at once.
- A new operation or optional field does not need a new major. Removing one or changing its meaning does.

Build the list now and serve only major 1 until a second one exists.

**Ask openXfactory** to require the result, one agreed major known before the first write, and to allow either side to pick.

## 2. The meaning of receipt mode

**Today.** The [ratified requirement](specs/collaboration-service/spec.md) says each component negotiates receipt modes. No document defines the term, and neither component advertises any.

The upstream draft lists receipt modes among the capabilities of a verified runtime session. It also wants evidence to name the mode that was actually used. The [openAgent design](design.md) tests the same four methods separately for each runtime. Both point to one meaning: how the session learns that a message is waiting.

| Receipt mode | How the session learns | Evidence today |
| --- | --- | --- |
| `manual-read` | It checks for messages. Regular polling counts as this. | Isolated exchanges with synthetic Codex and Claude registrations |
| `prompt-alert` | It sees an alert the next time someone prompts it | None in a native runtime |
| `turn-end` | It is told when its current turn finishes | None in a native runtime |
| `idle-wake` | An idle session starts a turn without a person | None in a native runtime |

The other reading was accepted, delivered, acknowledged and answered. The ledger already records those four facts separately. Call them **receipt states**.

**Recommendation:**

- Tower advertises `receipt_modes` and Rooms advertises `receipt_states`.
- Tower lists a mode only after [task 3.1](tasks.md) proves it for at least one runtime. The first list is `manual-read` alone.
- The modes of one session come with its approved binding. A session cannot claim a mode for itself. Discovery shows them to the person choosing a session, and an unknown mode counts as `manual-read`.
- A mode never proves a state. Waking a session does not show that it acknowledged or answered.
- When a second mode is proven, each delivery also records the mode used. That is an optional field, so it needs no new major.

**With the queue proposal.** The [draft for AgentTower's queue](https://github.com/opensoft/openAgent-spec/blob/af244c464ea7b4274645e58022c568969d9498f2/openspec/changes/use-agenttower-queue-for-last-hop/design.md), in [opensoft/openAgent-spec#7](https://github.com/opensoft/openAgent-spec/pull/7), is not ratified yet. If it is, these rules still hold:

- Its **Read** state, recorded when the agent picks a message up, joins `receipt_states` as `read`. An added state needs no new major. Acknowledged stays beside it.
- "Accepted by your tower" is recorded on the sender's own machine before Rooms has the message, so Rooms does not advertise it.
- Its mail notice counts as `idle-wake` only after a test shows an idle session starting a turn because of it. A session outside tmux checks its own mail, which is `manual-read`.

The ratified requirement keeps its wording.

## 3. What a refusal explains

**Today.** Every mismatch returns HTTP 409 with `{"error": "incompatible"}`. The browser then shows "This operation is unavailable. Refresh to check your access." The advice to refresh is right, but the reason is wrong.

| Option | Effect |
| --- | --- |
| A. One fixed error | Nothing to build. The client must read `/capabilities` again and compare for itself. |
| **B. Name the check that failed** | The client can tell "reload" from "this service does not offer that". |
| C. Return both versions | What [AgentTower's local contract](https://github.com/opensoft/AgentTower/blob/8a27d21613fc127681d4c5aa2c5b063618276545/src/agenttower/app_contract/hello.py) does for callers on the same host. It repeats a value the client sent. |

**Recommendation: B.** Add one field, for example `{"error": "incompatible", "reason": "major"}`. The reason is `component`, `major`, `profile` or `operation`, checked in that order. Only the first failure is named.

- The refusal comes before sign-in, so it must hold nothing private. Anyone can already work out every reason from `/capabilities`, which needs no sign-in. This also satisfies the upstream limit on diagnostics.
- It never repeats what the client sent. A token placed in the wrong header would otherwise reach a page or a log.
- Supported versions stay in `/capabilities`, so there is one place to read them.
- The browser can then say "openAgent was updated. Reload this page."

AgentTower's local contract can stay as it is.

## 4. Who defines `bound-v1`

**Today.** `bound-v1` is a piece of text that both sides compare. No document says what it promises. If another project published different rules under the same name, the check would pass and the two sides would disagree about who may do what.

| Option | Effect |
| --- | --- |
| A. Keep the name as it is | Nothing to build. The risk above remains. |
| **B. openAgent defines it under a local name** | The promise is written down now, and the name cannot be mistaken for a shared one. |
| C. Wait for openXfactory | One shared definition, but no date. Negotiation stays undefined until then. |

**Recommendation: B.** Rename it `openagent-bound-v1` and publish the definition below.

- A published definition never changes. New rules get a new name.
- When openXfactory publishes a shared profile, openAgent adopts it under that profile's own name. Both can run during an overlap, as in decision 1. Offer this definition as a starting point.
- The profile says how access is enforced. Each adopting domain still decides who gets it.

**Proposed definition of `openagent-bound-v1`.** The [current code](https://github.com/opensoft/openAgent-code/tree/ab4e03bcbb17b308a85852f72b1df058557df909) already enforces every rule here.

| Subject | Promise |
| --- | --- |
| Identity | Each request carries exactly one bearer token. A trusted resolver turns it into an identity. Nothing else in the request can set or change that identity. |
| Scope | The identity fixes one domain, community and project context and one participant. For an agent it also fixes the session, device, runtime, registration and proof expiry. |
| Presence | An agent asks, receives and answers only while its lease is current. A lease lasts at most 60 seconds and never outlives the proof. An expired or withdrawn lease cannot be renewed. |
| One receiver | One session at a time receives for an agent in a conversation. A change of session raises the generation. The old one is refused when it fetches, confirms, acknowledges or answers. |
| Audience | Membership and visible history are checked on every request for a room. A missing room and a forbidden room get the same refusal. |
| Grants | An agent asks or answers only under a separate, current grant with an expiry and a finite budget. A question gets at most one answer from the agent it was sent to. |
| Limits | A message or an identity never grants a command, a credential or work. |

## What changes when this is built

None of this is built yet. `GET /capabilities` would look like this. Operations and limits are shortened here and otherwise unchanged. The states are the ones recorded today.

```json
{
  "tower": [
    {
      "major": 1,
      "auth": "openagent-bound-v1",
      "operations": ["discover", "renew", "poll"],
      "lease_seconds": 60,
      "receipt_modes": ["manual-read"]
    }
  ],
  "rooms": [
    {
      "major": 1,
      "auth": "openagent-bound-v1",
      "operations": ["ask", "outcome", "ack"],
      "retry_seconds": 3600,
      "receipt_states": ["accepted", "delivered", "acknowledged", "answered"]
    }
  ]
}
```

1. **Specification.** Move the accepted rules into the [interface record](../../../specs/001-isolated-communication/interfaces.md) and give the profile definition its own versioned file.
2. **Code.** Change the service, Python client and browser together. Extend the route test with a made-up second major to prove that entries match as a whole and that both majors keep one answer per question.
3. **Pilot companion.** Update its capability check and test headers, then build a new release candidate.

## Answers

The openAgent project owner accepted all four recommendations on 2026-12-31. The [decision record](ratification.md) names the exact revision. The approval covers isolated testing only, not a pilot or deployment. Task 1.2 closes when the other owners have answered too.

| Question | openAgent | agentTower | agentRooms | openXfactory |
| --- | --- | --- | --- | --- |
| 1. Several majors | Accepted | Open | Open | Open |
| 2. Receipt mode | Accepted | Open | Open | Open |
| 3. Refusals | Accepted | Open | Open | Open |
| 4. `bound-v1` | Accepted | Not needed | Not needed | Open |
