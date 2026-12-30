---
description: Use Alcor analytics and portfolio pages on the current WAX paths.
---

# 📉 Analytics on Alcor

Last reviewed: Dec 2026

On 30 Dec 2026 these paths returned HTTP 200:

- [alcor.exchange/v/wax/analytics](https://alcor.exchange/v/wax/analytics)
- [alcor.exchange/v/wax/portfolio](https://alcor.exchange/v/wax/portfolio)
- [PXJ token analytics](https://alcor.exchange/v/wax/analytics/tokens/pxj-pixeljourney)

Use analytics to inspect pool liquidity, token pages, and your own positions. Treat displayed APRs and volumes as that site’s figures for that moment.

WAX On Edge did not serve its product on 30 Dec 2026, so this page no longer sends you there.

Connect a wallet only on `alcor.exchange`. Analytics pages do not need your keys.

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-nft-wash-trading-pattern-flag](https://github.com/pixel-journey/wax-nft-wash-trading-pattern-flag) — Learning demo. Flags a reversed pair inside a time window. Not a market scan.
- [wax-wash-trading-volume-deduplicator](https://github.com/pixel-journey/wax-wash-trading-volume-deduplicator) — Learning demo. Round-trip volume is separated from organic volume. No market is scanned.
- [wax-lp-behavioral-profiler](https://github.com/pixel-journey/wax-lp-behavioral-profiler) — Learning demo. Counts add, remove, and hold moves into empty, steady, or churn. Not an Alcor history parse.
- [wax-market-cap-bubble](https://github.com/pixel-journey/wax-market-cap-bubble) — Learning demo. Supply times price, divided by 10^decimals, with the remainder kept. Not a live market cap.
- [wax-collection-velocity-scatter-plot](https://github.com/pixel-journey/wax-collection-velocity-scatter-plot) — Learning demo. Hold days and velocity become a quadrant label. No market is scanned. wash_suspect is not a finding.

More public labs are listed on [Open-source examples](../../../developers/open-source-examples.md).
