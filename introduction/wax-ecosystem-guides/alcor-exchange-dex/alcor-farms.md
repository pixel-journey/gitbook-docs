---
description: Provide liquidity and review Alcor farms on the current WAX farms path.
---

# 🌾 Alcor Farms

Last reviewed: Dec 2026

Alcor farms let you stake LP tokens from a pool to earn extra rewards. Liquidity provision can lose value when the two token prices move apart.

On 30 Dec 2026:

- [https://alcor.exchange/v/wax/swap/farms](https://alcor.exchange/v/wax/swap/farms) returned 404
- [https://alcor.exchange/v/wax/swap/farms](https://alcor.exchange/v/wax/swap/farms) returned 200
- The homepage Earn menu linked to Farms and Liquidity positions

1. Open [alcor.exchange/v/wax/swap/farms](https://alcor.exchange/v/wax/swap/farms).
2. Connect a wallet.
3. Add liquidity to the pool if you do not already hold the LP tokens.
4. Stake those LP tokens in the farm if the farm is open.
5. Read the reward token, end time, and whether the farm is still funded.

This page does not quote APRs. Read the live farm.

See also [Alcor farms overview](../../../education/antelope-ecosystem-guides/wax/defi-and-yield/alcor-farms.md) and [Season 1 PXJ farms](../../../season-1/kickstarting-the-pxj-economy/staking-and-lp-rewards/alcor-usdpxj-farms.md).

<!-- merged-from:education/antelope-ecosystem-guides/wax/defi-and-yield/alcor-farms.md -->

## Notes kept from the shorter status page

{% hint style="info" %}
**Status (checked 30 Dec 2026):** Alcor is active. See [Ecosystem status](../../../ecosystem-status/ecosystem-status.md).
{% endhint %}

## 🌾 Alcor Farms and Yield on WAX

Last reviewed: Dec 2026

> **⚠️ Important Safety Note**  
> Yield farming and liquidity provision carry risks including impermanent loss, smart contract vulnerabilities, and changing APYs. Always DYOR thoroughly, start with small positions, and never invest more than you can afford to lose. Monitor your positions regularly.

Alcor offers various liquidity pools and farming opportunities, many of which are relevant to the Pixel Journey economy (especially $PXJ pairs and related tokens).

## What Alcor Farms Offer

Alcor Farms allow users to:

- Provide liquidity to token pairs and earn trading fees
- Stake LP tokens in farms to earn additional rewards (often in $PXJ or other ecosystem tokens)
- Participate in yield-generating activities tied to the WAX DeFi ecosystem
- Support liquidity for important pairs like those involving $PXJ

These opportunities let users earn yield on their tokens while contributing to the overall liquidity and stability of the WAX token economy.

## Key Alcor Yield Opportunities

### $PXJ Related Pools and Farms
Alcor has historically hosted important liquidity pools and farms for $PXJ and ecosystem tokens. These are often used by Pixel Journey participants for earning yield while supporting the token economy.

### Other Major Pools
Alcor supports many other WAX ecosystem tokens with varying liquidity and reward structures.

## Pixel Journey Relevance
Participating in Alcor farms and liquidity pools can be a way to generate additional yield on tokens while staying within the WAX ecosystem. Your primary focus should remain on core Pixel Journey activities (collecting, crafting, staking NFTs, etc.).

PxSwap and PxStaking are in development and are not current tools. See https://pixeljourney.xyz for status.

## Best Practices

- Compare current APYs and risks across available pools.
- Understand impermanent loss, especially on volatile pairs.
- Start with very small test positions.
- Monitor positions frequently — DeFi moves fast.
- Use hardware wallets for larger liquidity positions when possible.
- Read every signed action. WAX has no ERC-20 approval to revoke.

## Security Tips

- Always verify you are interacting with the official Alcor contracts.
- Be extremely cautious of new or very high-APY farms (often higher risk).
- Read every signed action before you confirm. WAX has no ERC-20 allowance to approve or revoke.
- Keep some WAX available for RAM, staking, or PowerUp. WAX does not use an Ethereum-style gas fee.

## Recommendation
Alcor farms can be a useful part of a diversified WAX DeFi strategy. However, they should be approached with caution and used as a complement to (not a replacement for) core Pixel Journey staking and activities. Always prioritize safety and understanding over chasing high yields.

*Educational content only. DeFi involves significant risk. Always DYOR. Not financial advice.*

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-lp-impermanent-loss-heat-map](https://github.com/pixel-journey/wax-lp-impermanent-loss-heat-map) — Learning demo. Full-range impermanent loss in basis points. Not a live heat map.
- [wax-lp-fee-lifecycle-auditor](https://github.com/pixel-journey/wax-lp-fee-lifecycle-auditor) — Learning demo. Labels the move after a collect as compound, extract, or idle. Does not read a pool.
- [wax-alcor-v2-range-efficiency-backtester](https://github.com/pixel-journey/wax-alcor-v2-range-efficiency-backtester) — Learning demo. Truncating product of principal, fee rate, and time in range. Not a live Alcor backtest.
- [wax-concentrated-liquidity-roi-matrix](https://github.com/pixel-journey/wax-concentrated-liquidity-roi-matrix) — Learning demo. Caller-supplied fees minus full-range impermanent loss. Not concentrated liquidity and not a forecast.

More public labs are listed on [Open-source examples](../../../developers/open-source-examples.md).
