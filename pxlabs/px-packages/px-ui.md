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
