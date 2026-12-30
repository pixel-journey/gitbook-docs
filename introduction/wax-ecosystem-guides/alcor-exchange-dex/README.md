# Alcor Exchange on WAX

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
