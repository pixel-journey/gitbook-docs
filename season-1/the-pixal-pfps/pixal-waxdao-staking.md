---
description: Historical note on Pixal staking through WAX DAO.
---

{% hint style="warning" %}
**Status (checked 30 Dec 2026):** `waxdao.io` returned HTTP 403. `farms.waxdao` still processed a claim. See [Ecosystem status](../../ecosystem-status/ecosystem-status.md) and [Abandoned dApps](../../ecosystem-status/abandoned-dapps.md).
{% endhint %}

# 🏦 Pixal WAXDAO staking

Last reviewed: Dec 2026

This page is historical. The farm URL `https://waxdao.io/v2/farm/pixeljourney` returned HTTP 403 on 30 Dec 2026. Do not open it expecting a working staking screen.

The farm started on 18 March 2024 at 0.25 PXJ per hour per Pixal, later 0.5 PXJ/h, then 1 PXJ/h. Those rates describe the Season 1 farm as these docs recorded it. They are not a live quote.

The old page said the staking was non-custodial, so Pixals stayed in the staker’s wallet. Confirm that on the contract before you trust any remaining position. `farms.waxdao` still processed claims on 30 Dec 2026, so assets or rewards may still sit in the contract even though the website is down.

[stake.pixeljourney.xyz](https://stake.pixeljourney.xyz) loaded a frameset to the project staking page on 30 December 2026. After Season 1, the docs said it would be up to the [Rock Council](../the-rock-council.md) whether to keep boosting this farm.

Read [how to check who controls a contract](../../ecosystem-status/check-who-controls-a-contract.md) before you sign a claim or unstake.

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [px-stake-nft-noncustodial-scanner](https://github.com/pixel-journey/px-stake-nft-noncustodial-scanner) — Learning demo. Stake pointer without moving the NFT. Claim only if the chain owner still matches. No AtomicAssets RPC.
- [px-stake-nft-custodial-masterchef](https://github.com/pixel-journey/px-stake-nft-custodial-masterchef) — Learning demo. MasterChef acc-per-share accounting for custodial NFT stake. No wasm. Not deployed.
- [px-memo-action-router](https://github.com/pixel-journey/px-memo-action-router) — Learning demo. Transfer-memo grammar for blend, stake, and claim. A memo is never authorization. Does not broadcast.

More public labs are listed on [Open-source examples](../../developers/open-source-examples.md).
