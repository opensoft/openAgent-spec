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

## Negotiation

Tower and Rooms negotiate separately. A client reads `GET /capabilities`, then compares the major version, authorization profile and operations it needs from each component. It sends no conversation data for an operation the component does not advertise. It ignores descriptive fields it does not recognize. The browser is served by the service itself. It declares major 1 and `bound-v1` without reading `/capabilities`, so a page left open across an upgrade is refused by the service.

| Request header | Rule |
| --- | --- |
| `X-API-Major` | One line, equal to the component's advertised major |
| `X-Authorization-Profile` | One line, equal to the component's advertised profile |
| `X-Require` | Optional. Comma-separated operations on one or more lines. The component must advertise all of them. |

Anything else receives HTTP 409 with `{"error": "incompatible"}`. The refusal comes before the service resolves an identity, reads a conversation or writes a record. It applies to reads as well, because the first poll can record an assignment. A repeated version or profile line is refused even when one of the values is supported. When one component changes its major or profile, clients of the other are unaffected.

A request must also carry exactly one `Authorization` line. A missing or repeated line receives HTTP 401 with `{"error": "sign_in"}`, also before any record changes.

The code leg's `tests/test_negotiation.py` sends 11 unsupported declarations to every API route during a complete exchange and compares every stored row before and after. Each request then succeeds with supported headers. A route missing from the exchange fails the test.

### Open with the contract owners

Task 1.2 stays open until the owners settle these points. The openAgent project owner accepted [a recommendation for each](../../openspec/changes/establish-openagent-architecture/negotiation.md) on 2026-12-31 for isolated testing. The other owners have not answered, and the code still behaves as described above. The [upstream draft](https://github.com/opensoft/openXfactory/blob/b47a6c3e8524a92be1973c8f9f0668e7a1ed2cd2/openspec/changes/standardize-agent-collaboration-tools/design.md) has not been adopted.

| Question | openAgent today | Other positions |
| --- | --- | --- |
| Can a component serve several majors at once? | Advertises one major. The client matches it. | The upstream draft has the client send its supported majors and the service return the negotiated one. The openAgent design also says "supported major versions". |
| What is a receipt mode? | Not advertised, although the ratified requirement calls for it. | Upstream separates idle wake, end-of-turn hook, prompt-time alert and manual read. The openAgent ledger separates accepted, delivered, acknowledged and answered. |
| How much does a refusal explain? | One fixed error. The client consults `/capabilities`. | AgentTower's local app contract returns both versions. Upstream limits diagnostics to the caller's authorized scope. |
| Who defines `bound-v1`? | A name local to openAgent. | No neutral authorization profile has been published. |
