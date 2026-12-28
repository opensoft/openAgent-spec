# Delivery sequence

Work begins only after the project owner ratifies the [proposal](proposal.md). Use synthetic owners, agents and signing keys throughout sections 1 to 5. Those sections issue no real ID.

## 1. Settle the decisions

- [ ] 1.1 Review the choices marked "Recommended" in the [design](design.md) and record each as accepted, changed or rejected.
- [ ] 1.2 Decide the open questions that block building: the component's name, how an owner's name is verified, the lifetimes used in tests and the sign-out reporting interval.
- [ ] 1.3 Record the scope change that allows openAgent to issue agent IDs. Confirm that standing access, workload credentials and dispatch remain outside.
- [ ] 1.4 Link the change from the specification README files and align "registration" wording with any live communication pilot in progress.

## 2. Agree on upstream changes

- [ ] 2.1 Propose a holder type to openWallet for an agent that continues across versions. Show that grants still depend on the latest verified version and that the existing agent type is unchanged.
- [ ] 2.2 Propose signed baselines to openMFA, plus a result that covers status and sign-out. Keep the ratified possession profile intact.
- [ ] 2.3 Ask the openMFA and openWallet owners to record openAgent as the official agent record, and decide whether openWallet's event log acts as an outside witness.

## 3. Define the starter test set

- [ ] 3.1 With openMFA, define the first question kinds, how fresh wording is generated and what counts as complete. Keep the questions out of public repositories.
- [ ] 3.2 Run the set repeatedly on synthetic agents. Choose the number of repeats from the measured variation and record the method.
- [ ] 3.3 Verify that an incomplete run issues nothing and that no output reads as a grade.

## 4. Build the registry in isolation

- [ ] 4.1 Create the separate database, service role and migrations. Verify that Tower and Rooms roles cannot read it and that registry failure leaves conversations working.
- [ ] 4.2 Implement application, issue, renewal, suspension and retirement. Interrupt each before and after commit and verify one outcome on retry.
- [ ] 4.3 Store sealed baselines. Verify that registry operators, owners and services cannot read one and that a changed baseline is refused.
- [ ] 4.4 Implement sign-out, confirmation and check-in. Race two sign-outs, let reports lapse and present an older copy.
- [ ] 4.5 Restore a backup that predates a retirement, a key replacement and a sign-out. Verify that no check passes until the history is reconciled.

## 5. Demonstrate levels 1 and 2

- [ ] 5.1 Check a synthetic agent end to end through the wallet, openMFA and the registry. Verify the signed result against each requirement scenario.
- [ ] 5.2 Exercise the refusals: copied ID, replayed signature, wrong service, wrong issuer, expired result, suspended ID and unsupported level.
- [ ] 5.3 Verify that a passed check grants no room, session, assignment or work.
- [ ] 5.4 Record isolated evidence separately from any live claim.

## 6. Ask for separate decisions

- [ ] 6.1 Request approval to record baselines and measure live challenges on the project's own agents. Report how often the right agent is rejected and the wrong one accepted.
- [ ] 6.2 Request approval for any real ID, with the key custodian, lifetimes, hosting, recovery drill and stop conditions.
- [ ] 6.3 Propose accreditation, organization registries and federation as a later change.
