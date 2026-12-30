# ☁️ My Cloud Wallet guides

Last reviewed: Dec 2026

{% hint style="info" %}
**Status (checked 30 Dec 2026):** My Cloud Wallet is active. Current docs describe a passkey, a 12-word recovery phrase, and sign-in with email, Google, or Apple. See [Ecosystem status](../../../ecosystem-status/ecosystem-status.md).
{% endhint %}

These pages cover the current My Cloud Wallet at [www.mycloudwallet.com](https://www.mycloudwallet.com). Setup uses a sign-in, a passkey, and a 12-word recovery phrase. See [Create a wallet](https://docs.mycloudwallet.com/guides/create-a-wallet).

The passkey unlocks the signing vault. Signing in alone does not approve a transfer. If you lose the passkey, the recovery phrase is how you set up a new one. Anyone with those 12 words may be able to control the accounts they protect.

Current docs do not describe this wallet as custodial. Older Cloud Wallet accounts used a different model. If you still have a legacy wallet, use [Migrating a legacy wallet](claiming-your-cloud-wallet-account-keys.md).

- [Creating a Cloud Wallet](creating-a-cloud-wallet.md)
- [Migrating a legacy wallet and keys](claiming-your-cloud-wallet-account-keys.md)
- [Settings](cloud-wallet-settings.md)
- [Resources](managing-wallet-resources-on-cloudwallet.md)
- [NFT inventory](nft-inventory-on-cloud-wallet.md)
- [Staking and voting](staking-rewards-via-cloud-wallet.md)
- [dApp explorer](dapp-explorer.md)

The older WAX Social / Uncut page is not in this list. `uncut.network` did not resolve on 30 Dec 2026.

Start with [My Cloud Wallet 101](../../../education/getting-set-up-on-wax/creating-a-wallet/cloudwallet-101.md).

## After the wallet exists

- Confirm the WAX account name on the dashboard.
- Buy RAM and make sure the account has CPU and NET. See [WAX 101](../../../education/getting-set-up-on-wax/wax-101.md).
- Read [WAX security tips](../../../education/getting-set-up-on-wax/wax-security-tips.md) before you connect to a marketplace.

## Where to go next

- [Start here](../../../getting-started/new-here-start-your-pixel-journey.md)
- [Anchor Wallet](../anchor-wallet/README.md)
- [Getting set up on WAX](../../../education/getting-set-up-on-wax/README.md)
- [12-step progression path](../../../getting-started/your-pixel-journey-12-step-progression.md)

<!-- merged-from:education/antelope-ecosystem-guides/wax/wallets/cloud-wallet.md -->

## Notes kept from the shorter status page

{% hint style="info" %}
**Status (checked 30 Dec 2026):** My Cloud Wallet is active. Current docs describe Google or Apple sign-in, email and password, a passkey, and a 12-word recovery phrase. See [Ecosystem status](../../../ecosystem-status/ecosystem-status.md).
{% endhint %}

## My Cloud Wallet on WAX

Last reviewed: Dec 2026

My Cloud Wallet is the browser wallet at [www.mycloudwallet.com](https://www.mycloudwallet.com). Current docs do **not** describe it as a custodial wallet. You sign in, save a 12-word recovery phrase, and unlock the wallet with a passkey. Anyone with the recovery phrase or a private key may be able to control assets without signing in.

Sources: [Create a wallet](https://docs.mycloudwallet.com/guides/create-a-wallet), [Understand wallet security](https://docs.mycloudwallet.com/guides/wallet-security).

## What the current wallet uses

- Sign-in: Google, Apple, or email and password
- Passkey: unlocks the wallet and approves transactions
- 12-word recovery phrase: restores the wallet if the passkey is lost
- Optional private-key import for an account you already control
- Legacy migration for older Cloud Wallet accounts

Google or Apple sign-in is still offered, together with email and password.

## Setup

Follow [My Cloud Wallet 101](../../../education/getting-set-up-on-wax/creating-a-wallet/cloudwallet-101.md) and the illustrated [Cloud Wallet guides](README.md).

## Safety

- Open the wallet from a saved bookmark.
- Never share the recovery phrase, a private key, or a verification code.
- Read every action in a signing prompt. A login page that also includes a transfer is not a login.
- Antelope accounts do not use EVM-style token approvals. Review the actions you sign, plus any `linkauth` or notify-authority change.

PxWallet is in development; see [pixeljourney.xyz](https://pixeljourney.xyz) for status. It is not a wallet you can use today. For a self-custody desktop or mobile key manager, use [Anchor](../../../education/antelope-ecosystem-guides/wax/wallets/anchor.md).

## Where to go next

- [Start here](../../../getting-started/new-here-start-your-pixel-journey.md)
- [Anchor on WAX](../../../education/antelope-ecosystem-guides/wax/wallets/anchor.md)
- [WAX security tips](../../../education/antelope-ecosystem-guides/wax/security-tips/README.md)

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-social-recovery-and-key-backup-tools](https://github.com/pixel-journey/wax-social-recovery-and-key-backup-tools) — Learning demo. Social recovery is a threshold, not a shared seed. Threshold 1 is not recovery.
- [wax-safe-key-rotation-assistant](https://github.com/pixel-journey/wax-safe-key-rotation-assistant) — Learning demo. Add the new key, verify, then drop the old key. Does not broadcast updateauth.
- [wax-offline-transaction-queue](https://github.com/pixel-journey/wax-offline-transaction-queue) — Learning demo. Client-side FIFO of action drafts. Plan offline, confirm later. The queue does not broadcast.

More public labs are listed on [Open-source examples](../../../developers/open-source-examples.md).
