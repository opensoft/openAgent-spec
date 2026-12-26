# Implementation plan

Use the existing [service and adapter design](../../openspec/changes/deliver-operational-communication-mvp/design.md). Exercise agent initiation against a real local AgentTower registry and ephemeral PostgreSQL first. Run a browser and independent receivers in the same loopback-only network with distinct synthetic identities. Rehearse denial, failure and restore before recording results. Record native, cross-device and hosted acceptance separately in a future approved pilot.
