# Feature 002 · Operational communication MVP

[Ratified scope](../../openspec/changes/deliver-operational-communication-mvp/proposal.md) · [Requirements](../../openspec/changes/deliver-operational-communication-mvp/specs/operational-conversation/spec.md) · [Plan](plan.md) · [Tasks](tasks.md)

The project owner ratified the operational MVP on 2026-12-26. Implementation and isolated testing are authorized. Live deployment is on hold. The prerequisite is the integrated Feature 001 service with its browser, PostgreSQL and AgentTower adapter.

The acceptance matrix uses profiles A and B on device 1, C on device 2 and a human user. A and C model the same runtime and B a second runtime. Run A→B, B→A, A→C, C→A, B→C and C→B as separate questions. The person contacts A, B and C independently. All four participate in General. Record a unique challenge, one answer and a terminal acknowledgement for each agent exchange. Include an unselected competing session.
