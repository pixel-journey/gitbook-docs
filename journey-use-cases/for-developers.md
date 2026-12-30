---
description: >-
  The Pixel Journey is here to help guide developers entering our ecosystem
  spaces as well!
---

# 🖥️ For developers

Start with the [developer path](../developers/README.md): contracts, the pinned CDT toolchain, local testing, deploy and permissions, AtomicAssets, WharfKit, CI, then the open-source examples.

Pixel Journey has been building on WAX since 2023. The labs are how that work is shared: one rule, a test or a clearly labeled non-claim, and a link to the contract or the library that rule depends on.

## Hands-on path

The [PxDev Examples Vault](https://docs.pixeljourney.xyz/pxlabs/px-dev-examples/) is the index. The repositories themselves are on [github.com/pixel-journey](https://github.com/pixel-journey).

A large set of those labs is already public. The design system, and some labs that are not ready to read without a tour, are still private. If a public README still says "private preview", that line is stale.

Clone a lab whose README states what it will not do. Run the test it names. Do not treat an educational mock as a production vault.

## Guides

- [WAX / Antelope](https://docs.pixeljourney.xyz/education/antelope-ecosystem-guides/wax/developer-guides/) — `SessionKit` from `@wharfkit/session`. Not `eosjs`, and not `@wharfkit/react` (that package is not on npm).
- [Solana](https://docs.pixeljourney.xyz/education/solana-ecosystem-guides/developer-guides/) — `@solana/kit` for new code.
- [EVM](https://docs.pixeljourney.xyz/education/evm-ecosystem-guides/developer-guides/) — `viem` on the v2 line until the registry says otherwise. Do not copy `useContractRead` from old guides.
- [WAX 101](https://docs.pixeljourney.xyz/education/getting-set-up-on-wax/wax-101) — CPU, NET, RAM, and PowerUp. No stale network census.

## How to take part

- Public labs already take issues and pull requests. Read the non-claim first.
- Search the org before you open a new repository for a topic that already has a lab.
- Teachers, researchers, and people showcasing a pattern are welcome. Pixel Journey is not a school and is not affiliated with one. Cite the repository and the commit you ran.
- Follow [@PxJourney](https://x.com/PxJourney) for what shipped.

*These pages are educational. A lab that says it does not broadcast does not broadcast.*

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [pixel-journey-standards](https://github.com/pixel-journey/pixel-journey-standards) — Standards codex: entropy levels, dependency denylist, and claim rules. A handbook, not a deployed service.
- [pixel-journey-templates](https://github.com/pixel-journey/pixel-journey-templates) — Build patterns, scaffolds, and AI collaboration templates. The README calls projects production-ready; treat that as a goal, not an audit.
- [px-orng-v3-randnotify-starter](https://github.com/pixel-journey/px-orng-v3-randnotify-starter) — Learning demo. Pending ORNG job that resolves once. Does not call orng.wax. Official oracle repo is worldwide-asset-exchange/wax-orng.
- [px-memo-action-router](https://github.com/pixel-journey/px-memo-action-router) — Learning demo. Transfer-memo grammar for blend, stake, and claim. A memo is never authorization. Does not broadcast.
- [discussions](https://github.com/pixel-journey/discussions) — Written map of Pixel Journey lab discussion topics. The README says it is not a milestone tracker.

More public labs are listed on [Open-source examples](../developers/open-source-examples.md).
