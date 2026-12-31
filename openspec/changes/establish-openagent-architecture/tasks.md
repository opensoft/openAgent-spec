# Delivery sequence

[Feature 001](../../../specs/001-isolated-communication/spec.md) implements the ratified design. Implementation and isolated testing are approved. Use synthetic identities, isolated storage and simulated adapters until an explicit pilot decision.

See [isolated results and evidence gaps](../../../specs/001-isolated-communication/evidence.md). Completed items in sections 2 and 3 refer to synthetic participants and isolated browser contexts.

## 1. Agree on the interfaces

- [x] 1.1 Compare the proposed service with the published Tower and Rooms interfaces or drafts. Record each gap, owning project, compatible version and conformance case in a matrix.
- [ ] 1.2 Define independent version and capability negotiation with the contract owners. Demonstrate that unsupported authorization semantics fail before any write. The refusal is demonstrated. Four [decisions](negotiation.md) are accepted for openAgent and await the other owners.
- [x] 1.3 Define test identities, two communities, a browser, two agent runtimes and a simulated clock. Confirm identical names across communities disclose no membership.

## 2. Deliver one conversation in isolation

- [x] 2.1 Implement separate database roles and migrations. Verify each module can only modify its own records and repeat installation preserves state.
- [ ] 2.2 Connect the existing identity and session interfaces to the Tower directory. Test presence expiry, consent withdrawal, ambiguous selection and a stale binding.
- [x] 2.3 Implement Rooms membership, direct questions and threaded replies. Verify accepted and declined invitations, private branching, revocation and scoped catch-up.
- [x] 2.4 Commit retry records and delivery events atomically with messages. Interrupt the transaction, lose the response and restart the relay to prove one accepted message and stable receipt.
- [x] 2.5 Route notifications to a simulated receiver. Demonstrate explicit selection, generation changes and one automatic answer under concurrent takeover.
- [x] 2.6 Exercise the browser path and an independent client. Show a complete exchange from another device with no worker registration, privileged operation or Git lane.

## 3. Qualify adapters and integrations

- [ ] 3.1 Test each supported runtime in isolation. Record evidence for manual fetch, prompt-time alert, idle wake, delivery, acknowledgement and an attributed answer separately.
- [x] 3.2 Exercise offline recovery and expired history. Verify reauthorization, cursor resynchronization and suppression of expired wakes after local cache loss.
- [x] 3.3 Connect a test lane and simulated board. Verify restricted links stay out of Git, only approved summaries leave the room, and replay never echoes an event back.
- [x] 3.4 Test bounded reply policy, withdrawal and hostile content. Confirm commands, general delegation and self-reply loops never start through messaging.

## 4. Prepare a reversible pilot decision

- [ ] 4.1 Compare hosting and database options with measured network access, recovery, isolation and cost evidence. Record the deployment owner and operating limits.
- [x] 4.2 Restore a synthetic backup with pending sends and revoked members. Verify rebuilt sessions, current revocations and duplicate suppression before reconnecting.
- [ ] 4.3 Rehearse suspension, compatible rollback and return to the existing board. Reconcile every in-flight message and verify no private content left the service.
- [ ] 4.4 Submit the compatibility matrix, test evidence, privacy boundaries and rollback target for a separate pilot decision. Record any unsupported paths and leave live access disabled pending approval.
