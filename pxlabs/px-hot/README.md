# PxHot

> **Status.** Core battle and voting flows exist in current builds. Contract finalization and cross-portal state are not finished. A queued vote is not an on-chain vote until the user signs a transaction built against the match that is still open.

**PxHot** is the prediction arena. You vote on Pixal matchups. Rewards, leaderboards, and any link to staking yields are product behavior. They are not guaranteed by this page, and they are not a lab you can import.

## What the page used to overclaim

- Votes do not "sync and resolve automatically" when you reconnect. Draft the vote offline if you want. On reconnect, rebuild it. If the match has closed or the pool has moved, discard the draft.
- "Verifiable resolution" for a social pairing can use a transaction id plus a finalized block header. That seed is recomputable, and the sender can retry before inclusion. A paid pool needs `orng.wax` on WAX, or the chain's published oracle. A transaction id is not that oracle.

## For builders

The [PxDev Examples Vault](https://docs.pixeljourney.xyz/pxlabs/px-dev-examples/) indexes the labs. A large set of them is already public at [github.com/pixel-journey](https://github.com/pixel-journey). The design system and some labs are still private. If a public README still says private preview, that line is stale.

Read the lab's non-claim before you wire it to a wallet.
