---
description: WAX NFT and token bridge at bridge.mycloudwallet.com.
---

# ☁️ Cloud Wallet Bridge

Last reviewed: Dec 2026

The WAX NFT and token bridge is at [bridge.mycloudwallet.com](https://bridge.mycloudwallet.com/). The site title on 30 Dec 2026 was “The WAX NFT & Token Bridge”, and the homepage returned HTTP 200.

Bridging is two layers:

1. A collection owner enables the collection on the destination chain.
2. An NFT owner sends a specific asset across and claims it on the other side.

While an NFT is in transit from WAX it is held by `bridge.wax`. Check that account on [AtomicHub](https://atomichub.io/profile/wax-mainnet/bridge.wax?blockchain=wax-mainnet&order=desc&sort=transferred) or [waxblock.io](https://waxblock.io/account/bridge.wax).

On the destination chain, claiming can require that chain’s native fee. That fee is a destination-chain cost. It is not WAX CPU/NET/RAM.

You need a WAX account and a wallet on the other chain.

- [Token bridge](token-bridge.md)
- [NFT bridge](nft-bridge.md)
- [Collection setup](nft-collection-bridge-setup.md)

Older Medium post: [Bridging Worlds](https://medium.com/wax-io/bridging-worlds-introducing-the-new-wax-nft-token-bridge-414c928b9bed). Confirm the live bridge UI; supported chains can change.

<figure><img src="../../../.gitbook/assets/image (64).png" alt="Cloud Wallet Bridge homepage showing destination chains"><figcaption><p>Older bridge homepage. Confirm the live chain list on bridge.mycloudwallet.com.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (65).png" alt="Cloud Wallet Bridge token, NFT, and collection sections"><figcaption><p>Bridge sections for tokens, NFTs, and collection setup.</p></figcaption></figure>

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [px-alcor-bridge-memo-and-credit-rules](https://github.com/pixel-journey/px-alcor-bridge-memo-and-credit-rules) — Learning demo. Alcor Bridge memo shape and credit rules. Pure TypeScript. Not a live bridge client.

More public labs are listed on [Open-source examples](../../../developers/open-source-examples.md).
