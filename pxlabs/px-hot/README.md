# 🔥 PxHot — Real-Time Pixal Arena Battles

> **⚠️ DEVELOPMENT STATUS (June 2026, corrected December 2026)**  
> PxHot is in late-stage development. Core battle logic and voting exist in current builds. Smart contract finalization, advanced cross-portal state synchronization, and final polish are still ongoing. A vote saved in the browser is not on-chain until it is signed for a match that is still open.

**PxHot** is the prediction and battle arena for the Pixel Journey ecosystem. Vote on live or scheduled Pixal matchups, climb the leaderboard, and — where a signed transaction actually does it — connect that activity to the rest of the ecosystem.

## 🎮 Core Experience

- **Live & Scheduled Arena Battles** — Real-time or timed Pixal vs Pixal matchups.
- **Prediction Voting** — Back a side with whatever asset the action you are about to sign actually names. Read that action.
- **Reward Distribution** — A paid pool is value-bearing. On WAX, randomness for that pool is `orng.wax`, not the transaction id. A social pairing may use a transaction id plus a finalized block header. Anyone can recompute that seed, and the sender can retry before inclusion.
- **Arena Power System** — Accuracy and participation are product stats. A multiplier on staking exists only if the staking transaction you sign includes it.
- **Leaderboards & History** — Accuracy, streaks, and rank, once the product records them.
- **Offline** — You may draft a vote with no connection. On reconnect, rebuild it against the current match. Do not auto-broadcast a queued vote.

## 🛠️ Key Features (Current Build)

- PWA-first design — installable, including on mobile
- Service worker caching for the app shell and assets you already loaded
- Push notification support where the platform allows it
- Demo / practice mode for trying the interface without a prize pool
- Anchor sessions for the transactions you do choose to sign. PxWallet is in development.

## 🔗 Pixel Journey Connection

PxHot is meant to sit next to staking, the wallet, and learning:

- Arena activity can be designed to affect staking. That link is real only in the transaction that performs it.
- Earnings, if any, show up as a token transfer you can read. The page does not create a balance by itself.
- Seasonal boards and achievements are product plans until the contract or the portal records them.
- PxLearn is where the mechanics are taught. Predicting well is not the same thing as the seed being fair.

## 📈 Arena Power & Yield Synergy

The intended loop is: show up, predict, build a record, and have that record matter in staking. Do not quote a multiplier from this page. Read the staking action.

## 🚀 What’s Coming Next

- On-chain resolution, with the entropy level matched to whether the pool pays
- Cross-portal display of Arena Power, once that value has a source
- Spectator mode and community pools
- Seasonal events
- Match history that names the transaction you can look up

**For Builders & Developers**: Patterns live in the **[PxDev Examples Vault](https://docs.pixeljourney.xyz/pxlabs/px-dev-examples/)**. A large set of these labs is already public at https://github.com/pixel-journey. The design system and some labs are still private.

**Stay in the loop on Discord** for test rounds. Early testers are how reward curves get checked before they are treated as final.

*Product description. A yield, an airdrop, or a multiplier on this page is design intent until a transaction you can read performs it.*
