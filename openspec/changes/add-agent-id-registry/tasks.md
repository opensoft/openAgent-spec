# Delivery sequence

The project owner [ratified the proposal](ratification.md) on 2026-12-28. Implementation and isolated testing are approved. Use synthetic owners, agents and signing keys throughout sections 1 to 5. Those sections issue no real ID.

## 1. Settle the decisions

- [x] 1.1 Review the recommended choices in the [design](design.md) and record each as accepted, changed or rejected. All were accepted on 2026-12-28.
- [x] 1.2 Decide the questions that block building: the component's name, what proves an organization's legal record, the lifetimes used in tests and the sign-out confirmation interval. Recorded in the design on 2026-12-28.
- [x] 1.3 Record the scope change that allows openAgent to issue agent IDs. Confirm that standing access, workload credentials and dispatch remain outside. See the [decision record](ratification.md).
- [ ] 1.4 Request Opensoft's IANA company number. Once it is assigned, record the number, its contact and the branch reserved for openAgent. Keep using the example number until real IDs are approved.
- [ ] 1.5 Link the change from the specification README files and align "registration" wording with any live communication pilot in progress.
- [x] 1.6 Review the [changes of 2026-12-29](alignment.md) and record each new choice as accepted, changed or rejected. All were accepted that day.

## 2. Agree on upstream changes

- [x] 2.1 Propose a holder type to openWallet for an agent that continues across versions. Show that grants still depend on the latest verified version and that the existing agent type is unchanged. See the [openWallet draft](https://github.com/opensoft/openWallet-spec/blob/7391db3cf333f1553cfad8c67b6e0e5776a330be/openspec/changes/add-lasting-agent-wallet/proposal.md).
- [x] 2.2 Propose signed baselines to openMFA, plus a result that covers status and sign-out. Keep the ratified possession profile intact. See the [openMFA draft](https://github.com/opensoft/openMFA-spec/blob/a2ec76b6bfdbfb1f9f07f436939369618363d45b/openspec/changes/add-agent-baselines-and-checks/proposal.md).
- [ ] 2.3 Ask the openMFA and openWallet owners to record openAgent as the official agent record.
- [ ] 2.4 Agree with openWallet on one shared log format, blockchain writer and checking tool. Recheck the chain facts in its design, including how long ordinary Kaspa nodes keep data.
- [ ] 2.5 Record self-checking by services as a later openWallet change.
- [ ] 2.6 Publish draft formats for the agent ID, the application and the status statement. Agree on them with openMFA and openWallet. The three [signed formats](formats.md) were ratified on 2026-12-29. The application is not drafted yet.
- [ ] 2.7 Settle the matching changes that openMFA and openWallet still need. The [list](alignment.md#still-to-change-in-the-other-two) names them.

## 3. Define the starter test set

- [ ] 3.1 With openMFA, define the first question kinds, how fresh wording is generated and what counts as complete. Keep the questions out of public repositories.
- [ ] 3.2 Run the set repeatedly on synthetic agents. Choose the number of repeats from the measured variation and record the method.
- [ ] 3.3 Verify that an incomplete run issues nothing and that no output reads as a grade.

## 4. Build the registry in isolation

- [ ] 4.1 Create the separate database, service role and migrations. Verify that Tower and Rooms roles cannot read it and that registry failure leaves conversations working.
- [ ] 4.2 Implement organization registration, agent names and numbers. Try taken and look-alike short names, the same legal name in two places, a repeated registration number, an unconfirmed registration record, repeated local names, a retired name and the example company number.
- [ ] 4.3 Implement application, issue, renewal, suspension and retirement. Interrupt each before and after commit and verify one outcome on retry. Use a controllable clock to end an issuing key before an ID it signed. Replace a main key while an ID is active and while it is suspended.
- [ ] 4.4 Store sealed baselines. Lose the reply before and after the commit, and offer a baseline from another application. Verify that registry operators, owners and services cannot read one and that a changed baseline is refused.
- [ ] 4.5 Implement sign-out, confirmation and check-in. Race two sign-outs, miss one confirmation and then two, let a copy key expire, present an older copy, present a checked-in copy and report a copy key with no valid authorization.
- [ ] 4.6 Restore a backup that predates a retirement, a key replacement and a sign-out. Verify that openMFA receives no status and no check passes until the history is reconciled.
- [ ] 4.7 Build the append-only history and its fingerprints against recorded blockchain data, then a test network. Change a past entry and show that an owner can prove it. Verify that nothing published identifies an agent, and that a chain outage delays no suspension.

## 5. Demonstrate levels 1 and 2

- [ ] 5.1 Check a synthetic agent end to end through the wallet, openMFA and the registry. Verify the signed result against each requirement scenario.
- [ ] 5.2 Exercise the refusals: copied ID, replayed signature, wrong service, wrong service name, wrong reference, wrong issuer, expired result, suspended ID, a suspension during the check and unsupported level.
- [ ] 5.3 Verify that a passed check grants no room, session, assignment or work.
- [ ] 5.4 Record isolated evidence separately from any live claim.

## 6. Ask for separate decisions

- [ ] 6.1 Request approval to record baselines and measure live challenges on the project's own agents. Report how often the right agent is rejected and the wrong one accepted.
- [ ] 6.2 Request approval for any real ID, with proof of an applicant's authority, the key custodian, IANA company number, live blockchain writes, fee custody, legal review, lifetimes, hosting, recovery drill and stop conditions.
- [ ] 6.3 Propose accreditation, organization registries and federation as a later change.
