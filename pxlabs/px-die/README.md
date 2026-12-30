# 🎲 PxDie — Dice & Chance Mini-Game

> **⚠️ DEVELOPMENT STATUS (June 2026)**  
> PxDie is in early-to-mid development. Core dice mechanics, chance systems, reward structures, and economic integration are being designed and prototyped. Many elements are still evolving.

**PxDie** is a planned chance-based mini-game. The named contract account is `dice.pxj`. On 30 Dec 2026 that account existed on WAX and had no contract code deployed. This page is not a randomness implementation.

If a mode pays from a pool, the seed is value-bearing. On WAX that is `orng.wax`: request randomness, then take the notify. A transaction id plus a block header is only a social seed. The sender can retry before inclusion. Do not use it to pick a paid outcome. `orng.wax` is a WAX contract. It is not on every Antelope chain.

## Core vision

- Dice and chance gameplay in the Pixel Journey visual style.
- Risk and reward tied to the economy only where a signed transaction actually moves tokens.
- Modes, events, and possible NFT extras (skins, special dice) as product ideas, not imported APIs.
- A lighter layer next to the more strategic portals.

## For builders

Chance and reward patterns are in the **[PxDev Examples Vault](https://docs.pixeljourney.xyz/pxlabs/px-dev-examples/)**. A large set of these labs is already public at https://github.com/pixel-journey. The design system and some labs are still private.

Feedback on risk, reward, and how tightly this should touch the economy is welcome on Discord.

*Design note. Nothing on this page pays anyone until a transaction you can read does.*

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [px-orng-v3-randnotify-starter](https://github.com/pixel-journey/px-orng-v3-randnotify-starter) — Learning demo. Pending ORNG job that resolves once. Does not call orng.wax. Official oracle repo is worldwide-asset-exchange/wax-orng.
- [px-orng-dice-multi-tier-payout](https://github.com/pixel-journey/px-orng-dice-multi-tier-payout) — Learning demo. Under/over dice with a bank reserve before the bet is accepted. No broadcast.
- [px-rng-fallback-commit-reveal](https://github.com/pixel-journey/px-rng-fallback-commit-reveal) — Learning demo. Commit-reveal fallback. The README says to prefer orng.wax when it is available. No broadcast.
- [px-orng-byte-slicer-multi-roll](https://github.com/pixel-journey/px-orng-byte-slicer-multi-roll) — Learning demo. Up to 8 uint32 rolls from one checksum, with rejection sampling. Entropy is an argument.

More public labs are listed on [Open-source examples](../../developers/open-source-examples.md).
