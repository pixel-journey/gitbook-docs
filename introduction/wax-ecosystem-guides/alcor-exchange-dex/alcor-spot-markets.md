---
description: Place limit and market orders on Alcor WAX spot books.
---

# 📊 Alcor Spot Markets

Last reviewed: Dec 2026

Spot markets are order books. You can place a limit order at a chosen price, or take an existing order. That is different from an AMM swap, which fills against a pool.

On 30 Dec 2026, an old `/trade/...` URL redirected to a `/v/wax/spot/...` path. Open markets from [alcor.exchange](https://alcor.exchange) and confirm the pair, including the token contract.

Older notes about maker/taker fees and 0.2% markets may be stale. Read the fee shown on the market you are using.

<figure><img src="../../../.gitbook/assets/image (3) (1) (1) (1).png" alt="Alcor PXJ and WAX spot market chart"><figcaption><p>PXJ/WAX spot market on Alcor. Confirm the live pair before you trade.</p></figcaption></figure>

Connect a wallet, check open orders after you sign, and cancel orders you no longer want. A cancelled order is a new signed action.

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-alcor-orderbook-depth-radar](https://github.com/pixel-journey/wax-alcor-orderbook-depth-radar) — Learning demo. Splits a fixture book around a mid. Not an Alcor depth snapshot. A mid is not a fill.
- [wax-high-frequency-position-monitor](https://github.com/pixel-journey/wax-high-frequency-position-monitor) — Learning demo. A quote is fresh at 30 seconds and stale at 31. Nothing is polled.
- [wax-automated-slippage-tolerance-optimizer](https://github.com/pixel-journey/wax-automated-slippage-tolerance-optimizer) — Learning demo. Walks asks you already have. Not an Alcor quote and not a swap.

More public labs are listed on [Open-source examples](../../../developers/open-source-examples.md).
