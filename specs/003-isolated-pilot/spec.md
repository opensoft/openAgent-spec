# Feature 003 · Isolated pilot companion

**Status** — Implementation and isolated testing authorized. Live deployment remains on hold. This scope leaves the ratifications and open qualifications for Features 001 and 002 in force.

## User story

A person on one device needs to exchange a harmless challenge with two dedicated Codex sessions and one Claude Code session across two devices. Each session must also be able to initiate a scheduled question to each other agent. Nobody has to copy a prompt into an idle runtime. No communication authorizes work.

## Acceptance

1. Build a separate service image and participant package against the existing candidate. Keep the release wheel, API, SQL ownership and browser intact. Run only the service with the two runtime database roles. Migrate separately.
2. Bind one human, Codex and Claude Code on the first logical device and another Codex on the second. Require an independent plan, verified upstream identity projection, active registration, session proof, consent, separate grants and a matching local permit. Keep the real identities private.
3. Preserve the existing General and direct conversation model. Test all six agent directions, three direct human questions and three addressed General questions. Confirm every agent-originated question. Limit each agent to two starts and four answers. Reject concurrent questions, arbitrary message content and unauthorized peers.
4. Demonstrate an idle minute with renewed presence, a slow turn that exceeds one proof period and a separate consent withdrawal during a pending turn. Retain uncertain work for reconciliation without generating a second turn.
5. Keep the operator hold independent of the receiving runtime. Do not request model access, open a real thread, enable a channel, deploy a service, alter credentials, forward to the board or grant execution privileges in the tests.

See the [OpenSpec requirements](../../openspec/changes/stage-isolated-pilot-runtime/specs/isolated-pilot-runtime/spec.md), [plan](plan.md), [checklist](tasks.md) and [evidence](evidence.md).
