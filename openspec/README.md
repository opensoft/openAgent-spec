# openAgent proposals

The [architecture proposal](changes/establish-openagent-architecture/proposal.md) was [ratified for implementation and isolated testing](changes/establish-openagent-architecture/ratification.md). Keep the change open through feature integration.

[Feature 002](changes/deliver-operational-communication-mvp/proposal.md) is ratified for implementation and isolated testing. Track remaining pilot qualifications in the [delivery checklist](changes/deliver-operational-communication-mvp/tasks.md). Live deployment remains on hold.

[Feature 003](changes/stage-isolated-pilot-runtime/proposal.md) covers the separately packaged service, bound identities and two supervised runtime protocols. Its [isolated test record](../specs/003-isolated-pilot/evidence.md) leaves the Feature 002 live checks open.

From the root of `openAgent-spec`, or `spec/` in the assembly, run the following commands with the OpenSpec CLI.

```sh
openspec status --change establish-openagent-architecture
openspec validate establish-openagent-architecture --strict
openspec status --change deliver-operational-communication-mvp
openspec status --change stage-isolated-pilot-runtime
openspec validate --all --strict
```

Keep proposals in `changes/` and accepted specifications in `specs/`. A proposal can pass structural validation before the team decides whether to adopt it.
