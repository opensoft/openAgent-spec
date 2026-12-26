# openAgent proposals

The [architecture proposal](changes/establish-openagent-architecture/proposal.md) was [ratified for implementation and isolated testing](changes/establish-openagent-architecture/ratification.md). Keep the change open through feature integration.

From the root of `openAgent-spec`, or `spec/` in the assembly, run the following commands with the OpenSpec CLI.

```sh
openspec status --change establish-openagent-architecture
openspec validate establish-openagent-architecture --strict
```

Keep proposals in `changes/` and accepted specifications in `specs/`. A proposal can pass structural validation before the team decides whether to adopt it.
