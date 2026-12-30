---
description: Swap tokens on Alcor using the current WAX swap path.
---

# 🔁 Alcor Swaps

Last reviewed: Dec 2026

Open [alcor.exchange/v/wax/swap](https://alcor.exchange/v/wax/swap). The older `/swap` URL redirected there on 30 Dec 2026.

<figure><img src="../../../.gitbook/assets/image (184).png" alt="Alcor swap interface"><figcaption><p>The Alcor Swap UI</p></figcaption></figure>

1. Connect Anchor or My Cloud Wallet.
2. Choose the token you sell and the token you buy. For PXJ, confirm the contract is `pixeljourney`.
3. Enter an amount and read price impact and slippage.
4. Sign the transaction in your wallet. On WAX this is a signed swap action, not an ERC-20 “approve unlimited tokens” step.
5. Check the new balances and the transaction on [waxblock.io](https://waxblock.io).

<div><figure><img src="../../../.gitbook/assets/image (1) (1) (1) (1).png" alt="Alcor swap showing 1.6 percent price impact"><figcaption><p>1.6% price impact swap</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/image (2) (1) (1) (1).png" alt="Alcor swap showing 49 percent price impact"><figcaption><p>49% price impact swap</p></figcaption></figure></div>

<figure><img src="../../../.gitbook/assets/image (4) (1) (1).png" alt="Alcor swap slippage and hop settings"><figcaption><p>Transaction settings for slippage and hops.</p></figcaption></figure>

Slippage is how far the price may move before the swap fails. More hops can use more CPU. If the account is short of CPU or NET, the transaction fails even though WAX has no Ethereum-style gas field.

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-automated-slippage-tolerance-optimizer](https://github.com/pixel-journey/wax-automated-slippage-tolerance-optimizer) — Learning demo. Walks asks you already have. Not an Alcor quote and not a swap.
- [wax-alcor-orderbook-depth-radar](https://github.com/pixel-journey/wax-alcor-orderbook-depth-radar) — Learning demo. Splits a fixture book around a mid. Not an Alcor depth snapshot. A mid is not a fill.
- [px-token-dex-differentiated-tax](https://github.com/pixel-journey/px-token-dex-differentiated-tax) — Learning demo. Listed DEX accounts receive the exact amount; wallet transfers shrink. No live DEX.

More public labs are listed on [Open-source examples](../../../developers/open-source-examples.md).
