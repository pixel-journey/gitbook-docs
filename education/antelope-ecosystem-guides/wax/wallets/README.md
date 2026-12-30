{% hint style="info" %}
**Status (checked 30 Dec 2026):** See [Ecosystem status](../../../../ecosystem-status/ecosystem-status.md) for Anchor, My Cloud Wallet, and Wombat.
{% endhint %}

# 👛 Wallets on WAX

Last reviewed: Dec 2026

A WAX wallet holds or unlocks the keys that sign for an account. Read every action before you approve it.

## Current options

### Anchor

Anchor is a self-custody key manager. The keys stay with you. Official site: [anchorwallet.io](https://anchorwallet.io).

[Anchor guide](anchor.md) · [Anchor 101](../../../getting-set-up-on-wax/creating-a-wallet/anchor-wallet-101.md)

### My Cloud Wallet

Browser wallet. Current docs describe Google or Apple sign-in, email and password, a passkey, and a 12-word recovery phrase. It is not described as custodial in those docs.

[My Cloud Wallet guide](cloud-wallet.md) · [My Cloud Wallet 101](../../../getting-set-up-on-wax/creating-a-wallet/cloudwallet-101.md)

### OKX

OKX offers a WAX wallet in its extension and apps. Confirm you are on the official OKX site before you install anything.

[OKX wallet guide](../../../getting-set-up-on-wax/creating-a-wallet/okx-extension-wax-wallet-guide.md)

## Not available

- **Wombat.** Front ends did not serve the wallet on 30 Dec 2026. See [Wombat Wallet 101](../../../getting-set-up-on-wax/creating-a-wallet/wombat-wallet-101.md).
- **PxWallet.** In development; see [pixeljourney.xyz](https://pixeljourney.xyz) for status. Do not treat it as a wallet you can install today.

## Safety

- Never paste a private key or recovery phrase into a website, bot, or support chat.
- Bookmark the wallet site.
- On WAX, review the contract account, action name, and data in each prompt. There is no ERC-20 infinite approval to revoke later.

## Where to go next

- [Start here](../../../../getting-started/new-here-start-your-pixel-journey.md)
- [Getting set up on WAX](../../../getting-set-up-on-wax/README.md)
- [WAX security tips](../security-tips/README.md)

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-wharfkit-session-keys-and-linked-permissions](https://github.com/pixel-journey/wax-wharfkit-session-keys-and-linked-permissions) — Learning demo. Limited dApp session keys as a custom permission plus linkauth. WharfKit is used for install. Unsigned until a wallet confirms.
- [wax-hardware-wallet-integration-patterns](https://github.com/pixel-journey/wax-hardware-wallet-integration-patterns) — Learning demo. Five readiness checks, including keeping the seed off the page. Not a Ledger driver.
- [wax-social-recovery-and-key-backup-tools](https://github.com/pixel-journey/wax-social-recovery-and-key-backup-tools) — Learning demo. Social recovery is a threshold, not a shared seed. Threshold 1 is not recovery.
- [wax-safe-key-rotation-assistant](https://github.com/pixel-journey/wax-safe-key-rotation-assistant) — Learning demo. Add the new key, verify, then drop the old key. Does not broadcast updateauth.
- [wax-offline-transaction-queue](https://github.com/pixel-journey/wax-offline-transaction-queue) — Learning demo. Client-side FIFO of action drafts. Plan offline, confirm later. The queue does not broadcast.

More public labs are listed on [Open-source examples](../../../../developers/open-source-examples.md).
