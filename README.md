# openAgent specification

**How does a question from a browser reach exactly the right agent session on another machine?** Start with the [illustrated walkthrough](docs/architecture.md). It follows a direct conversation through delivery, an offline recipient and a session handoff.

This repository describes a proposed service. **agentTower** resolves eligible sessions and routes notifications. **agentRooms** controls audiences and keeps the conversation. Both are accessible through one application, with independent API versions.

| For readers who need | Read |
| --- | --- |
| The hosting diagram, user journey and delivery states | [Architecture](docs/architecture.md) |
| Purpose, scope and relationship to existing tools | [Proposal](openspec/changes/establish-openagent-architecture/proposal.md) |
| SQL ownership, transaction boundaries, risks and rollback | [Technical design](openspec/changes/establish-openagent-architecture/design.md) |
| Observable behavior under failure, revocation and competing sessions | [Acceptance scenarios](openspec/changes/establish-openagent-architecture/specs/collaboration-service/spec.md) |
| Work sequence and checks before a pilot | [Proposed tasks](openspec/changes/establish-openagent-architecture/tasks.md) |

[Clone the project assembly](https://github.com/opensoft/openAgent) to work with the pinned specification and [code repository](https://github.com/opensoft/openAgent-code) together. Run the [OpenSpec checks](openspec/README.md) here from the specification root. Passing them validates the proposal's structure. Product testing and deployment remain separate.

## Scaffold attribution

This repository uses templates from [openRepoShape](https://github.com/opensoft/openRepoShape/tree/472b3914883bd11bbff3a3ff3efa3125e36191e8) under [Apache 2.0](LICENSE.openRepoShape). The original openAgent material has no project license selected yet.
