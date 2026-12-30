{% hint style="info" %}
**Status (checked 30 Dec 2026):** My Cloud Wallet is active. Current docs describe Google or Apple sign-in, email and password, a passkey, and a 12-word recovery phrase. See [Ecosystem status](../../../../ecosystem-status/ecosystem-status.md).
{% endhint %}

# My Cloud Wallet on WAX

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

Follow [My Cloud Wallet 101](../../../getting-set-up-on-wax/creating-a-wallet/cloudwallet-101.md) and the illustrated [Cloud Wallet guides](../../../../introduction/wax-ecosystem-guides/cloud-wallet/README.md).

## Safety

- Open the wallet from a saved bookmark.
- Never share the recovery phrase, a private key, or a verification code.
- Read every action in a signing prompt. A login page that also includes a transfer is not a login.
- Antelope accounts do not use EVM-style token approvals. Review the actions you sign, plus any `linkauth` or notify-authority change.

PxWallet is in development; see [pixeljourney.xyz](https://pixeljourney.xyz) for status. It is not a wallet you can use today. For a self-custody desktop or mobile key manager, use [Anchor](anchor.md).

## Where to go next

- [Start here](../../../../getting-started/new-here-start-your-pixel-journey.md)
- [Anchor on WAX](anchor.md)
- [WAX security tips](../security-tips/README.md)
