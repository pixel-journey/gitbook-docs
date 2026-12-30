# 📈 Alcor Exchange on WAX

Last reviewed: Dec 2026

{% hint style="info" %}
**Status (checked 30 Dec 2026):** Alcor is active. See [Ecosystem status](../../../ecosystem-status/ecosystem-status.md).
{% endhint %}

Alcor is a self-custodial exchange. On 30 Dec 2026 the homepage at [alcor.exchange](https://alcor.exchange) described swap and trade on XPR Network, WAX, Vaulta, and Telos, plus bridging from several other networks. The page title was “Alcor Exchange | Cross-chain DEX with its own bridge”.

This check did **not** confirm Hyperliquid perpetuals or a 50x leverage product. `https://alcor.exchange/v/hyperliquid/perp/btc` returned HTTP 404, and the homepage HTML did not mention Hyperliquid. Those claims are omitted here.

## What loaded on 30 Dec 2026

- Swap: [alcor.exchange/v/wax/swap](https://alcor.exchange/v/wax/swap)
- Spot books: paths under `/v/wax/spot/`
- Farms: [alcor.exchange/v/wax/swap/farms](https://alcor.exchange/v/wax/swap/farms)
- Liquidity positions: [alcor.exchange/v/wax/swap/positions](https://alcor.exchange/v/wax/swap/positions)
- Liquid staking: [alcor.exchange/v/wax/staking](https://alcor.exchange/v/wax/staking)
- Analytics: [alcor.exchange/v/wax/analytics](https://alcor.exchange/v/wax/analytics)
- Portfolio: [alcor.exchange/v/wax/portfolio](https://alcor.exchange/v/wax/portfolio)

Older URLs such as `/farms` and `/buy-crypto` returned 404.

## Guides

- [Swaps](alcor-swaps.md)
- [Spot markets](alcor-spot-markets.md)
- [Farms](alcor-farms.md)
- [Liquid staking (LSW)](alcor-lsw.md)
- [Analytics](analytics-on-alcor.md)
- [Wallet / portfolio](your-wallet-on-alcor.md)
- [Transferring tokens](transferring-tokens-via-alcor.md)

## Safety

Bookmark `alcor.exchange`. Read the tokens, amounts, and contract actions before you sign. WAX swaps use signed transfers and contract actions, not an ERC-20 approval.

PxSwap is unreleased. Use Alcor or another live DEX for swaps today.

<!-- merged-from:education/antelope-ecosystem-guides/wax/dexes-and-swapping/alcor.md -->

## Notes kept from the shorter status page

{% hint style="info" %}
**Status (checked 30 Dec 2026):** Alcor is active. See [Ecosystem status](../../../ecosystem-status/ecosystem-status.md).
{% endhint %}

## Alcor Exchange on WAX

Last reviewed: Dec 2026

Alcor is a self-custodial exchange at [alcor.exchange](https://alcor.exchange). On 30 Dec 2026 the homepage described swap and trade on XPR Network, WAX, Vaulta, and Telos.

Detailed guides: [Alcor Exchange DEX](README.md).

This page does not claim Hyperliquid perpetuals or 50x leverage. Those claims were not confirmed on alcor.exchange.

PxSwap and PxWallet are unreleased. Compare quotes with [TacoSwap](../../../education/antelope-ecosystem-guides/wax/dexes-and-swapping/tacoswap.md). Read token contracts before you sign. WAX swaps are signed contract actions, not ERC-20 approvals.

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [alcor-ui](https://github.com/pixel-journey/alcor-ui) — Public fork of alcorexchange/alcor-ui. The README is Alcor's own exchange README and still lists EOS, WAX, Telos, and Proton. Last push on this fork was 2 Apr 2025. Not a Pixel Journey product.
- [px-alcor-bridge-memo-and-credit-rules](https://github.com/pixel-journey/px-alcor-bridge-memo-and-credit-rules) — Learning demo. Alcor Bridge memo shape and credit rules. Pure TypeScript. Not a live bridge client.
- [wax-alcor-orderbook-depth-radar](https://github.com/pixel-journey/wax-alcor-orderbook-depth-radar) — Learning demo. Splits a fixture book around a mid. Not an Alcor depth snapshot. A mid is not a fill.
- [wax-alcor-pool-migration-tracker](https://github.com/pixel-journey/wax-alcor-pool-migration-tracker) — Learning demo. Moved-share math in basis points. Does not read an Alcor pool.
- [wax-automated-slippage-tolerance-optimizer](https://github.com/pixel-journey/wax-automated-slippage-tolerance-optimizer) — Learning demo. Walks asks you already have. Not an Alcor quote and not a swap.

More public labs are listed on [Open-source examples](../../../developers/open-source-examples.md).
