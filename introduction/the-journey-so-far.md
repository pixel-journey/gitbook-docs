---
description: A sourced history of Pixel Journey on WAX, the community, the hard parts, and what is still in development.
---

# 📜 The journey so far

Pixel Journey is a long community project on WAX. Collecting pixel NFTs is part of it. Teaching people how the tools actually work is the other part.

This page is a history, not a sales sheet. Every date and count below comes from a cited source: this documentation repository, the [pixel-journey.github.io](https://github.com/pixel-journey/pixel-journey.github.io) homepage repository, other public `pixel-journey` repositories, or public WAX / AtomicAssets APIs checked on 30 December 2026. If a claim could not be sourced, it is left out.

<figure><img src="../.gitbook/assets/the-journey-so-far-timeline.svg" alt="Sourced Pixel Journey timeline from July 2023 to December 2026"><figcaption><p>Sourced timeline. Each point is listed again in the notes at the end of this page.</p></figcaption></figure>

## Origins

The AtomicAssets collection `pixeljourney` was created on **18 July 2023**. Its author account is `pigapigapiga`. The collection description still says the project is building a guiding journey through Web3, starting from WAX. ([AtomicAssets collection](https://wax.api.atomicassets.io/atomicassets/v1/collections/pixeljourney))

The WAX account `pixeljourney` was created on **10 October 2023**. The next day, **11 October 2023**, the redeemables schema existed and the first `$PXJ Token Coin` was minted. ([WAX `get_account`](https://wax.greymass.com), [AtomicAssets redeemables](https://wax.api.atomicassets.io/atomicassets/v1/assets?collection_name=pixeljourney&schema_name=redeemables&order=asc&sort=minted&limit=1))

The public homepage repository `pixel-journey/pixel-journey.github.io` begins on **1 November 2023**. The first `index.html` described Pixel Journey as a project where crypto education sits at the heart of the work, starting from WAX, with a PFP drop listed as coming soon. Early roadmap notes aimed at 10,000 PFP mints, recycling up to 80% of them into PixelPacks, a project token, and a WaxRocks Council. Those notes were plans. Later chain records show which of them actually happened. ([homepage git history](https://github.com/pixel-journey/pixel-journey.github.io))

The GitBook documentation in this repository starts on **4 August 2024**. The first synced pages already included Season 1 mechanics, Discord roles, and WAX setup guides. ([gitbook-docs commit `08a3204`](https://github.com/pixel-journey/gitbook-docs/commit/08a3204))

The project started as the work of **Henrik Piga**. The team page still describes that origin, and names community moderators who later helped keep Discord welcoming. ([The PXJourney Team](the-pxjourney-team.md))

## Pixals, collections, and Season 1

Season 1 is the WAX foundation: Pixal PFPs, the PXJ token, recycling, ingredients, staking experiments, and the first governance circle.

The `pixals` schema and the Pixal template were created on **11 February 2024**. **Pixal 00001** minted the same day, at 17:03 UTC. **Pixal 10000** minted on **9 May 2024**. The template issued supply is 10,000. The August 2024 docs record a mint price of 35 WAX and about 323 traits across 10 trait groups. The ten groups match the on-chain schema: Background, Head, Mouth, Eyes, Body, Glasses and Masks, Hats and Hair, Special Accessories, WaxRock, and PixelPet. The docs also record that the drop used NFTHive PFP-drop tools. ([AtomicAssets pixals](https://wax.api.atomicassets.io/atomicassets/v1/assets?collection_name=pixeljourney&schema_name=pixals&order=asc&sort=minted&limit=1), [The Pixal PFPs](../season-1/the-pixal-pfps/README.md))

On **19 May 2024** the homepage repository commit message reads “Website update post pixal sale,” and that day’s `index.html` said minting was live on NFTHive. ([homepage commit `fcfe63c`](https://github.com/pixel-journey/pixel-journey.github.io))

Other collection schemas followed:

- `pixelpacks` schema: 17 August 2023. The later **Pixel Ingredient Pack S1** template was created on 24 July 2024, and the first pack mint recorded here is **27 July 2024**.
- `ingredients` schema: **22 November 2024**.
- `events` schema: **22 November 2024**, including a Pixel Journey x WUFTOPIA paw-print template the same day.

On **30 December 2026**, AtomicAssets reported **2,515** burned Pixals and **7,485** still in circulation, plus 29,670 unburned ingredient NFTs. Recycling was designed so that up to 80% of the 10,000 Pixals could be burned for packs. The chain count is the current remainder, not a promise about future burns. ([The Pixal PFPs](../season-1/the-pixal-pfps/README.md), [Recycling and crafting](../season-1/recycling-and-crafting/README.md))

PXJ is issued by `pixeljourney`. On 30 December 2026 the token stats showed a max supply of **10,000,000,000 PXJ** and a current supply of **2,710,000,000 PXJ**. The August 2024 docs describe a distribution rule of 10% of remaining unallocated supply per season or year. On **6 January 2026**, an on-chain `issue` minted **810,000,000 PXJ** with the memo that this was 10% of unminted PXJ for the third year, to be split five ways among `defi.pxj`, `collect.pxj`, `dev.pxj`, `team.pxj`, and `dao.pxj` at 162 million each. Earlier yearly issues were not returned by the public Hyperion endpoints used for this check, so this page does not invent those earlier mint dates. ([`get_currency_stats`](https://wax.greymass.com), Hyperion `pixeljourney:issue`)

Some later docs pages list `craft.pxj` among yearly mint pools. The 6 January 2026 issue memo names `collect.pxj`, not `craft.pxj`. On 30 December 2026, `craft.pxj` was not a WAX account. `dao.pxj`, `council.pxj`, `team.pxj`, and `dev.pxj` were created on **15 March 2024**. `collect.pxj` and `defi.pxj` were created on **13 January 2025**. Those March 2024 accounts currently hold no contract code. They are project accounts, not proof that PxCraft or PxDAO contracts are live.

The docs record that the first Pixal WaxDAO farm started on **18 March 2024** at 0.25 PXJ per hour, later described as rising to 0.5 PXJ/h in June and 1 PXJ/h in October. That farm lived on WaxDAO. On 30 December 2026 the WaxDAO website returned HTTP 403, while farm contracts still processed claims. See [Ecosystem status](../ecosystem-status/ecosystem-status.md) and [Pixal WAXDAO staking](../season-1/the-pixal-pfps/pixal-waxdao-staking.md).

`$WPIXAL` is documented as launching in **March 2025** as an R-WAX wrap of Pixals. The WPIXAL docs page first appears in this repository on **16 July 2025**. `$KING` of Pixals is documented as created on **12 December**, bonding to Alcor on **7 January 2025**. The KING page first appears here on **19 January 2025**. Market-cap figures on that page are project notes from launch week; they are not re-checked here. ([WPIXAL](../season-1/usdwpixal-via-r-wax.md), [KING](../season-1/usdking-of-pixals.md))

Season 1 also used third-party WAX tools: Alcor and TacoSwap for swaps and farms, Pepperstake for single-token PXJ staking, NFTHive and AtomicHub for NFTs, and WaxDAO for NFT farms and blends. NFTHive and AtomicHub were still active marketplaces on 30 Dec 2026. The WaxDAO website returned HTTP 403 that day. The current picture is on the [ecosystem status](../ecosystem-status/ecosystem-status.md) pages.

## Community

Discord has been the daily room. The docs describe Arcane leveling, private lounges, Honeycomb wallet linking for ownership roles, and tip.cc for tips. The Pre-Season OG role closed on **31 December 2023**. ([Discord roles](discord-roles-lvl-ranks-and-lounges/README.md), [Pre-Season and OGs](discord-roles-lvl-ranks-and-lounges/pre-season-and-ogs.md))

WaxRocks began as a rare Pixal trait and as the name of the first community council. The August 2024 council page planned about 400 WaxRocks for Season 1, with trait holders taking part in Discord decisions. The live homepage on 30 December 2026 still describes the WaxRocks Council as the first governance tier, with monthly votes over a 25% share of creator market fee earnings. ([The Rock Council](../season-1/the-rock-council.md), [pixeljourney.xyz](https://pixeljourney.xyz))

**WaxRocks Discord XP is inconsistent across official pages.** This needs a human check before anyone treats a number as current:

- The August 2024 and current [Rock Council](../season-1/the-rock-council.md) docs say WaxRocks holders get a **30%** XP boost.
- The Discord roles page says Pixal, WaxRocks, and booster roles give **10–30%** boosts that can stack, and separately that Honeycomb roles give **10–80%**.
- The live homepage on 30 December 2026 says WaxRocks holders get a **10%** Discord XP boost.

No Discord export or bot config was available for this check, so the docs now flag the mismatch instead of picking a winner.

Staking and leaderboard pages still exist at [stake.pixeljourney.xyz](https://stake.pixeljourney.xyz) and [lb.pixeljourney.xyz](https://lb.pixeljourney.xyz). On 30 December 2026 both hosts returned a frameset pointing at `pixeljourney.xyz/staking.html` and `pixeljourney.xyz/journeyLB.html`.

## Education mission

From the first homepage text, the stated aim was a guided tour of WAX and then the wider Web3 space, with milestones people could actually finish. The docs grew into WAX setup guides, marketplace walkthroughs, and later Antelope, EVM, and Solana notes.

This GitBook is the public classroom. It is not a school, and it is not affiliated with one. The 16 December 2026 docs corrections removed inflated claims such as private-preview vaults, invented package names, and a running census of days, NFTs, and fees. Those claims stay out of this history.

Public tools the project actually shipped or hosted include:

- the homepage, staking page, and leaderboard in `pixel-journey.github.io`
- these docs
- a pack unpacker hostname `pixelpack.pixeljourney.xyz`, which on 30 December 2026 redirected to a NeftyBlocks packs URL and returned HTTP 503
- a large set of public educational repositories under [github.com/pixel-journey](https://github.com/pixel-journey), including standards, templates, and WAX / Px lab sketches. Many of those lab repositories describe themselves as educational and not deployed.

## Ups and downs

The happy path is easy to write: a collection, a token, a Discord, a docs site, years of continued work.

The harder path is also part of the story. Season 1 depended on other people’s front ends. Some of those sites later went dark, parked, or changed operators, while contracts sometimes kept running. This page does not retell each case. Use the dated snapshot:

- [Ecosystem status](../ecosystem-status/ecosystem-status.md)
- [Abandoned dApps: what to do with your assets](../ecosystem-status/abandoned-dapps.md)
- [How to check who controls a contract](../ecosystem-status/check-who-controls-a-contract.md)

Examples that Season 1 pages still mention: WaxDAO’s website, NeftyBlocks’ website, PFPWizard’s original domain, WaxOnEdge, the old Pepperstake domain, and the old TacoSwap domains. Always re-check the live status page before you sign.

Roadmaps also slipped. The November 2023 homepage hoped for an October 2023 PFP drop. Pixal 00001 minted on 11 February 2024. January 2024 homepage notes talked about Season 2 in early 2025. Season 1 on WAX continued well past a single year. That is a fact of the calendar, not a failure to hide.

Docs themselves had a hard year in 2026: navigation cleanup hid large guide trees, then later work restored navigation and added status pages. History that only lists launches would be incomplete.

## What’s ahead

Upcoming portals are **in development**. They are not available products. Names use a capital P, a small x, and no space. WAX contract accounts, when they exist, end in `.pxj`.

Watch [pixeljourney.xyz](https://pixeljourney.xyz) for updates. Discord and [@PxJourney](https://x.com/PxJourney) are where announcements actually land.

**Featured next: PxLanding.** The planned central hub. It is in development.

Also in development:

- **PxMarket** — marketplace work. An alpha path exists under the homepage repository; that is not a finished public market.
- **PxSwap** — swap portal, in development.
- **PxHive** — flagship roguelike idle beehive simulator. Prestige currency: royal jelly. In development.
- **PxTD** — tower-defence crossover concept, in development.
- **PxHot** — community hot-or-not voting and sentiment game. Details at launch. No financial-return promises.
- **PxWallet** with **PxVault** — key and passkey generation and storage, in development.
- **PxCraft** — crafting. Planned contract name `craft.pxj`. That account was not on chain on 30 December 2026.
- **PxDAO** — governance. Planned contracts `dao.pxj` and `council.pxj`. Those accounts exist from 15 March 2024 and had no contract code on 30 December 2026.
- Mini games, including work already sketched in public homepage folders such as PxDie, PxTap, and PxTD.

Do not treat a lab page, an alpha URL, or a contract name as a launch.

## Another thousand days

The first public homepage already asked people to learn the tools together. That is still the work.

There will be more closed websites, more rebuilt plans, and more ordinary days of collecting, reading a transaction before signing it, and helping the next person set up a wallet. Then another thousand or more days. Endless journeys.

## Sources and notes

| Event | Date | Source |
| --- | --- | --- |
| Collection `pixeljourney` created | 18 Jul 2023 | AtomicAssets collection `created_at_time` |
| `pixeljourney` account created | 10 Oct 2023 | WAX `get_account` |
| Redeemables schema; first PXJ Token Coin mint | 11 Oct 2023 | AtomicAssets schema and first redeemable mint |
| Homepage repo first commit; drop listed as soon | 1 Nov 2023 | `pixel-journey.github.io` git `ecc1786` and `index.html` |
| Pre-Season / OG role closed | 31 Dec 2023 | GitBook Pre-Season page, present in `08a3204` (4 Aug 2024) |
| Pixal schema and template | 11 Feb 2024 | AtomicAssets |
| Pixal 00001 minted | 11 Feb 2024 | AtomicAssets `minted_at_time` |
| `dao.pxj`, `council.pxj`, `team.pxj`, `dev.pxj`, `pixals.pxj` created | 15 Mar 2024 | WAX `get_account` |
| Pixal WaxDAO farm start; 0.25 PXJ/h | 18 Mar 2024 | GitBook WaxDAO farm page in `08a3204` |
| Pixal 10000 minted; 10,000 issued | 9 May 2024 | AtomicAssets |
| Homepage “post pixal sale” | 19 May 2024 | homepage commit `fcfe63c` |
| First Pixel Ingredient Pack S1 mint | 27 Jul 2024 | AtomicAssets |
| GitBook docs sync begins | 4 Aug 2024 | gitbook-docs `08a3204` |
| Ingredients and events schemas | 22 Nov 2024 | AtomicAssets |
| KING page first in docs; page dates launch 12 Dec and Alcor bond 7 Jan 2025 | 19 Jan 2025 | gitbook-docs `e307388` and KING page |
| `collect.pxj` and `defi.pxj` created | 13 Jan 2025 | WAX `get_account` |
| WPIXAL page first in docs; page says launched March 2025 | 16 Jul 2025 | gitbook-docs `049805b` |
| PXJ issue 810,000,000 with third-year memo | 6 Jan 2026 | Hyperion `pixeljourney:issue` |
| PXJ supply 2,710,000,000 / max 10,000,000,000 | 30 Dec 2026 | `get_currency_stats` |
| Pixals burned 2,515 / remaining 7,485 | 30 Dec 2026 | AtomicAssets `_count` |
| `craft.pxj` account missing; `dao.pxj` and `council.pxj` have no code | 30 Dec 2026 | WAX `get_account` |
| WaxRocks XP 10% vs 30% | 30 Dec 2026 | homepage vs GitBook pages listed above |

Left out for lack of a source in this check: a Discord server creation date; a PXJ token `create` action date; earlier yearly PXJ issues before 2026; a verified WaxRock trait census; whether standalone WaxRock NFTs were airdropped; current staking APRs; homepage marketing totals such as dollars of PXJ distributed; and any claim that upcoming Px portals are live.
