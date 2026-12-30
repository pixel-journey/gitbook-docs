# ⚛️ AtomicAssets integration

AtomicAssets is the NFT standard used by Pixals and many WAX collections. On WAX the contract account is `atomicassets`. The market contract is `atomicmarket`. Confirm both on an explorer before you integrate. Ownership of the AtomicHub site changed; see [Ecosystem status](../ecosystem-status/ecosystem-status.md).

## Pieces

- A **collection** has an author, a market fee, authorized accounts, and notify accounts.
- A **schema** is the attribute format. Replacing a schema replaces the descriptor list.
- A **template** belongs to a schema and can cap supply.
- An **asset** is a minted NFT. Mutable data can change after mint. `setassetdata` replaces the mutable map, so a one-field update must write the full map.

Collection notify authority is powerful. Read [AtomicAssets permissions and notify authority](../education/common-guides/atomic-assets-permissions-and-notify-authority.md).

## Learning demos

These public labs do not broadcast:

- [wax-atomic-collection-config-visualizer](https://github.com/pixel-journey/wax-atomic-collection-config-visualizer) — collection fee, auth lists, and notify lists. Actions are unsigned.
- [wax-atomic-template-and-schema-explorer](https://github.com/pixel-journey/wax-atomic-template-and-schema-explorer) — schema, template, and mint rules.
- [px-aa-mutable-safe-partial-updater](https://github.com/pixel-journey/px-aa-mutable-safe-partial-updater) — one mutable key changes only when the full previous map is copied.
- [wax-atomicassets-v2-action-previews](https://github.com/pixel-journey/wax-atomicassets-v2-action-previews) — AtomicAssets v2 action shapes. Not compiled.

Contract source published by the AtomicAssets maintainers: [atomicassets-contract](https://github.com/pinknetworkx/atomicassets-contract). AtomicHub's 2 Sep 2026 post about AtomicAssets v2 is linked from the ecosystem status page.

Uncertain: marketplace fees and supported actions can change. Read the current contract ABI rather than an old screenshot.

Next: [WharfKit front ends](../education/antelope-ecosystem-guides/wax/developer-guides/README.md).
