{% hint style="info" %}
**Status (checked 30 Dec 2026):** Anchor is active at anchorwallet.io. See [Ecosystem status](../../../ecosystem-status/ecosystem-status.md).
{% endhint %}

# ⚓ Anchor Wallet — Primary Self-Custodial Power Wallet for WAX (2026)

**Anchor Wallet** is currently our top recommended wallet for most Pixel Journey users on WAX. It offers full self-custodial control, excellent security, desktop and mobile apps, and seamless integration with dApps, marketplaces, and tools across the ecosystem.

It is especially well-suited for collectors managing Pixals, traders, and anyone who values direct key control and reliability.

> **Current Recommendation**: Get a free Anchor Wallet easily through the onboarding flow on AtomicHub. This is the smoothest and most recommended path right now.

## Getting Started
Last reviewed: Dec 2026

1. Visit the official site: [anchorwallet.io](https://anchorwallet.io) (`greymass.com/anchor` redirects there)
2. Download the desktop app (recommended for most users) or mobile app.
3. Create a new account or import an existing one using your private keys or seed phrase.
4. Connect to the WAX mainnet.
5. (Easiest route) Go to AtomicHub → Onboarding section to create/import an account directly into Anchor for free.

## Key Features
- Full self-custodial key management with strong security defaults
- Excellent dApp browser and signing experience
- Built-in resource (CPU/NET/RAM) management tools
- Multi-account support
- Hardware wallet support (Ledger)
- Clean, reliable interface suitable for daily use and advanced operations

## Recommended Workflows for Pixel Journey Users
- **Daily use & trading**: Anchor for signing transactions on AtomicHub, Alcor, and other active platforms.
- **Large holdings or high-value Pixals**: Use Anchor with hardware wallet integration for maximum security.
- **Importing from other wallets**: Easy migration from Cloud Wallet or other options.
- **Resource management**: Monitor and stake/unstake CPU and NET directly in the app.

## Safety Best Practices
- Always back up your private keys or seed phrase securely (never store digitally in plain text or share with anyone).
- Enable all available security features.
- For significant holdings, combine with a hardware wallet.
- Double-check transaction details before signing.
- Start with small test transactions when trying new dApps.

## Common Questions
- **Can I use Anchor alongside Cloud Wallet?** Yes — many users keep both. Anchor for primary control and important actions; Cloud Wallet for quick browser-based interactions where convenient.
- **Is it free?** The wallet software is free. Creating a WAX account can still cost a one-time payment, and actions still need CPU, NET, and RAM. See [WAX 101](../../../education/getting-set-up-on-wax/wax-101.md).

**Pro Tip**: Anchor pairs beautifully with AtomicHub as your primary marketplace. Together they form a reliable, actively maintained foundation for your WAX activities in 2026.

## Where to go next

- [My Cloud Wallet](../cloud-wallet/README.md)
- [Getting set up on WAX](../../../education/getting-set-up-on-wax/README.md)
- [Start here](../../../getting-started/new-here-start-your-pixel-journey.md)
- [12-step progression path](../../../getting-started/your-pixel-journey-12-step-progression.md)

*Pixel Journey — Professional tools for serious explorers.*

<!-- merged-from:education/antelope-ecosystem-guides/wax/wallets/anchor.md -->

## Notes kept from the shorter status page

{% hint style="info" %}
**Status (checked 30 Dec 2026):** Anchor is active at anchorwallet.io. See [Ecosystem status](../../../ecosystem-status/ecosystem-status.md).
{% endhint %}

## Anchor Wallet on WAX

Last reviewed: Dec 2026

Anchor is a self-custody key manager from Greymass. You hold the keys. The official site is [anchorwallet.io](https://anchorwallet.io). Desktop release 1.4.0 was published on 18 Sep 2026.

## What it is for

- Signing WAX transactions from desktop, mobile, or the browser wallet described on anchorwallet.io
- Importing an account you already control
- Managing more than one account
- Hardware support where the installed Anchor build offers it

## Pixel Journey relevance

Anchor is a live wallet for Pixel Journey on WAX. PxWallet and PxMarket are in development; see [pixeljourney.xyz](https://pixeljourney.xyz) for status.

## Setup

Follow [Anchor Wallet 101](../../../education/getting-set-up-on-wax/creating-a-wallet/anchor-wallet-101.md), then the [desktop](anchor-desktop-app.md) and [mobile](anchor-mobile.md) notes.

## Safety

- Back up the keys or recovery material offline.
- Check the site name: `anchorwallet.io`.
- Read the contract account and action name in every prompt.
- WAX has no EVM-style token approval to revoke. A signed transfer or permission change is already done.

PxWallet is in development. Anchor is a wallet you can use today.

## Where to go next

- [My Cloud Wallet](../../../education/antelope-ecosystem-guides/wax/wallets/cloud-wallet.md)
- [Start here](../../../getting-started/new-here-start-your-pixel-journey.md)
- [Getting set up on WAX](../../../education/getting-set-up-on-wax/README.md)

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-hardware-wallet-integration-patterns](https://github.com/pixel-journey/wax-hardware-wallet-integration-patterns) — Learning demo. Five readiness checks, including keeping the seed off the page. Not a Ledger driver.
- [wax-wharfkit-session-keys-and-linked-permissions](https://github.com/pixel-journey/wax-wharfkit-session-keys-and-linked-permissions) — Learning demo. Limited dApp session keys as a custom permission plus linkauth. WharfKit is used for install. Unsigned until a wallet confirms.
- [wax-safe-key-rotation-assistant](https://github.com/pixel-journey/wax-safe-key-rotation-assistant) — Learning demo. Add the new key, verify, then drop the old key. Does not broadcast updateauth.

More public labs are listed on [Open-source examples](../../../developers/open-source-examples.md).
