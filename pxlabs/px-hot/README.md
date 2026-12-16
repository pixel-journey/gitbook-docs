# PxHot — Pixal arena

> **Status (June 2026 note, corrected December 2026).** Core battle logic and voting exist in current builds. Contract finalization and cross-portal sync are not finished. A vote queued in the browser is not on-chain until someone signs a transaction for a match that is still open.

**PxHot** is the prediction and battle arena. Vote on Pixal matchups, climb a leaderboard, and — where the product actually wires it — connect that activity to staking. This page describes the product. It is not a smart contract, and it does not by itself pay anyone.

## Core experience

- **Live and scheduled matchups.** Timed Pixal vs Pixal rounds.
- **Prediction voting.** Back a side. What you stake, and in which token, is whatever the signed action says. Read that action.
- **Rewards.** A paid pool is value-bearing. On WAX the randomness for that pool is `orng.wax`, not the transaction id. A social pairing may use a transaction id plus a finalized block header. The sender can still retry before inclusion. Do not call that unmanipulable.
- **Leaderboards.** Accuracy and streaks, once the product records them.
- **Offline.** You may draft a vote with no connection. On reconnect, rebuild it against the current match. Do not auto-broadcast a queued vote.

## For builders

Labs that show the patterns live in the [PxDev Examples Vault](https://docs.pixeljourney.xyz/pxlabs/px-dev-examples/). A large set of those repositories is already public at [github.com/pixel-journey](https://github.com/pixel-journey). The design system and some labs are still private. If a public README still says private preview, that line is stale.

Read the lab's non-claim before you connect it to a wallet.

*Product description. Yields, airdrops, and multipliers on this page are design intent until a transaction you can read performs them.*
