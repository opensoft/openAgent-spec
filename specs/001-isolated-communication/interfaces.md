# Compatibility and responsibility matrix

The service profile here is local to openAgent. [The upstream collaboration design](https://github.com/opensoft/openXfactory/blob/b47a6c3e8524a92be1973c8f9f0668e7a1ed2cd2/openspec/changes/standardize-agent-collaboration-tools/design.md) remains independently governed.

| Owner and interface | Tested baseline | Conformance evidence | Remaining gap |
| --- | --- | --- | --- |
| AgentTower local registry | [8a27d21](https://github.com/opensoft/AgentTower/tree/8a27d21613fc127681d4c5aa2c5b063618276545), local `list_agents` | Real SQLite registry, service, socket client and server, active filter, registration timestamp and runtime match | The local registry cannot establish remote project admission. No session launch or termination is claimed. |
| openAgent Tower integration | Tower major 1, `bound-v1` | Scoped discovery, 60-second maximum lease, explicit assignment, one current generation, withdrawal and takeover races | Production admission, proof renewal and runtime hooks need qualification with their owners. |
| openAgent Rooms integration | Rooms major 1, `bound-v1` | Audience, branch membership, 50-item pages, 2,000-character posts, 300-second notices, 3,600-second retries | Real retention schedules, search scale and delivery latency require operational evidence. |
| openXfactory | Draft collaboration interfaces | Unknown major, required operation or authorization profile refused before mutation | Upstream compatibility agreement and any published neutral contract revision remain open. |
| Browser and independent client | Chromium in Playwright 1.62.0 and Python HTTP client | Independent sessions, response loss after commit, stable retry identity, one question and answer | Native sign-in, other browsers and real devices remain outside the evidence. |
| openRepoTools and existing board | Simulated lane and publication adapter | Only General can expose a lane reference. A reviewed summary crosses with an opaque ID. Retries deduplicate. | No live board access, repository edits in other projects, transcript imports or cutover. |

The trusted resolver supplies immutable domain/project scope, principal, session instance, device, runtime, registration revision, proof expiry and any independent reply grant. An adapter may discover an agent without being authorized to issue it a binding. Local registration data stays outside the message ledger.

The v1 profile advertises operations through `GET /capabilities`. Each API call specifies its component major and authorization profile. Missing or unsupported required semantics fail before the service accepts a mutation. Other clients can negotiate the two components independently.
