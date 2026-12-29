# Changes to match openMFA and openWallet

**Approved by the project owner on 2026-12-29.** The [ratified proposal](ratification.md) was written before the [openMFA](https://github.com/opensoft/openMFA-spec/blob/a2ec76b6bfdbfb1f9f07f436939369618363d45b/openspec/changes/add-agent-baselines-and-checks/design.md) and [openWallet](https://github.com/opensoft/openWallet-spec/blob/7391db3cf333f1553cfad8c67b6e0e5776a330be/openspec/changes/add-lasting-agent-wallet/design.md) drafts. Reading all three together on 2026-12-29 showed where openAgent had to change. The [design](design.md) and [requirements](specs/agent-id-registry/spec.md) now include the changes below. The [decision record](ratification.md) covers them.

## New choices

These went beyond what the three proposals had already settled. All six were accepted as recommended.

| Choice | Why |
| --- | --- |
| A service is named by the domain name its connection proves. One without a verified name cannot ask for a check yet. | The wallet compares the name in the message with the service it is connected to. |
| When the registry needs a check for itself, it names itself as the service. | Every check must name a service, and a renewal has no outside one. |
| The first copy key becomes the first sign-out when the ID is issued. | Tests need a copy key before the agent has an ID. |
| A new main key proves itself by signing a copy key authorization. | openWallet's main key never answers a check, and a suspended agent cannot pass one. |
| The owner sends a setup fingerprint with each version and gets a baseline reference back. | openWallet ties permissions to the latest verified version, and nothing told it which one that is. |
| A new owner's arrival retires the earlier ID. | openWallet ends the earlier wallet at that point. |

## Changes that follow from choices already made

| openAgent said | It now says | Comes from |
| --- | --- | --- |
| The registry's record is there at the start of a check | openMFA asks for a signed status after the key check | openMFA |
| Every check gets a signed result | Only passed and unknown are signed | openMFA |
| A result lists each check and its outcome | It also gives the service's own reference and says who vouches for each fact | openMFA |
| openMFA keeps no copy of a baseline | It holds a sealed copy until storage is confirmed or time runs out | openMFA |
| After a restore, a level 2 check answers unknown | openMFA gets no status, so nothing is signed. The service is told that the status is unknown. | openMFA |
| The agent proves "its wallet key" | The ID names the main key, and copy keys answer checks and tests | openWallet |
| A replaced key stops working | Its copy keys and the ID that names it end too, and a new ID is issued | openWallet |
| A checked-in copy fails level 2 | Its key ends, so it fails every level | openWallet |
| The registry advances the sign-out number | The main key's authorization sets it, and every fresh key gets a higher one | openWallet |
| Suspension stops checks | The registry also tells the owner, who suspends the wallet | openWallet |

## Still to change in the other two

- **openMFA:** name the registry as the service during a test run, name the agent by its request reference until it has a number, and send the wallet the complete message.
- **openWallet:** let a proposed main key sign its first copy key authorization before the registry accepts it, even while the wallet is suspended. The authorization takes effect only once the registry accepts the key. Today the draft forbids both.
