# 🎨 PxUI

PxUI is the name for the shared components and themes across Pixel Journey portals.

It is not a published npm package. The design system repository is still private. The rules you can follow today, without that package, are in [tokens/README.md](https://github.com/pixel-journey/pixel-journey-design-system/blob/main/tokens/README.md) and in the standards UI notes.

## What is specified

- Pixel art scales by whole numbers, with `image-rendering: pixelated`.
- Scanlines and flicker turn off under `prefers-reduced-motion`.
- A glass panel has to stay readable. If the label disappears into the background, the effect is wrong.
- Wallet, error, and empty states use the same components as the rest of the screen.

## What is still a product idea

Unlockable themes, achievement skins, and seasonal themes are ideas for the portals. They are not an API you can import. Do not write a quest that claims `px-ui` exposes them.

## Where the code lives when it exists

Shared packages belong in PxPackages, under the names that repository actually publishes. Do not invent `@px/design-tokens` or `@pxjourney/ui` until `npm view` shows them.

Portals that should eventually share one look: PxLanding, PxLearn, PxWallet, PxMarket, PxStaking, PxSwap, PxHot. Sharing the look is the goal. It is not evidence that a single component package already wraps them.

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-reduced-motion-dashboard](https://github.com/pixel-journey/wax-reduced-motion-dashboard) — Learning demo. A reduced-motion flag collapses frames and turns autoplay off. The browser is not asked.
- [wax-seizure-safe-animations](https://github.com/pixel-journey/wax-seizure-safe-animations) — Learning demo. Flash-rate count inspired by WCAG 2.3.1. Nothing flashes, and it is not a medical safety claim.
- [wax-seizure-safe-pack-opening-canvas](https://github.com/pixel-journey/wax-seizure-safe-pack-opening-canvas) — Learning demo. More than three reveals per second collapses to one pose. Nothing is animated.
- [wax-haptic-feedback-simulator](https://github.com/pixel-journey/wax-haptic-feedback-simulator) — Learning demo. Pulse timings for confirm, warn, and fail. Does not call vibrate.
- [wax-localized-language-metadata-dictionary](https://github.com/pixel-journey/wax-localized-language-metadata-dictionary) — Learning demo. Locale fallback to English when a string is blank. Nothing is fetched.
- [wax-immersive-3d-nft-explorer](https://github.com/pixel-journey/wax-immersive-3d-nft-explorer) — Learning demo. CSS 3D NFT layout, with a flat list when reduced motion is preferred.

More public labs are listed on [Open-source examples](../../developers/open-source-examples.md).
