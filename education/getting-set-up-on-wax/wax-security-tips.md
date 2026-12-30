---
description: What to read before you approve a WAX transaction, and what a signature can actually change.
---

{% hint style="info" %}
**Status (checked 30 Dec 2026):** Check a project on [Ecosystem status](../../ecosystem-status/ecosystem-status.md) and read [how to check who controls a contract](../../ecosystem-status/check-who-controls-a-contract.md).
{% endhint %}

# 🛡️ WAX security tips

Last reviewed: Dec 2026

One signature can move the tokens, the NFTs, or the permission that controls both. Read the transaction. The memo is the least important line.

WAX does not use EVM-style ERC-20 approvals. There is no infinite token allowance to revoke later. The risk is the actions in the prompt you sign, plus permission changes such as `updateauth` and `linkauth`, and AtomicAssets notify authority.

## What the wallet is asking you to sign

For every action, read:

- **Account.** The contract. `eosio.token` moves the system token. `atomicassets` moves NFTs. `eosio` changes permissions and resources. `eosio.msig` proposes or executes a multi-signature. If you do not recognize the account, stop.
- **Name.** `transfer` sends. `updateauth` replaces who can sign. `linkauth` lets another permission call a contract. Those are not a login.
- **Data.** Who it is from, who it is to, the quantity, and the asset ids. A login page that also includes a transfer is not a login.
- **How many actions.** A single prompt can contain a token transfer and an NFT transfer. Approve means all of them.

PowerUp and `delegatebw` rent or stake CPU and NET. They are not a gift, and they are not how you buy RAM.

## Keys and accounts

- Do not paste a private key or a seed into a website, a bot, or a support chat. Nobody on the Pixel Journey team needs it.
- My Cloud Wallet sign-in is only as safe as the email or Google/Apple account that can open it. The current wallet still needs the passkey to sign, and the 12-word recovery phrase can set up a new passkey. A password reset does not recreate the phrase. Protect the sign-in account, the passkey device, and the recovery words.
- Keep daily-use NFTs on an account you are willing to connect to sites. Keep the rest on an account you do not connect to strangers. Moving them is a real `atomicassets` transfer, with a RAM cost the first time the receiving account holds that collection.
- A session in a dApp is not the key. Logging out of the site does not undo a transaction that already landed.

## Links

Do not follow a mint, a claim, or an airdrop from a DM. Type the site yourself, or search the project's own domain and compare it character by character. Lookalike names are the usual trick. If you are unsure, do not connect the wallet.

The screenshot in the older version of this page showed a prompt that tried to take both a WAX balance and NFTs in one approval. That shape is still the one to refuse: several transfers, a contract you did not mean to call, or a permission change hiding under a short memo.

<figure><img src="../../.gitbook/assets/image (138).png" alt="A wallet prompt that bundles a token transfer and NFT transfers" width="188"><figcaption><p>A scam prompt trying to move a WAX balance and NFTs in one approval. Read every action, not the memo.</p></figcaption></figure>

## What this page will not do

It will not list a price you "might miss" by being careful. It will not tell you a transaction id is a fair raffle. If a site pays a prize from a pool, the randomness on WAX is `orng.wax`, and you should still read the transfer that follows.

More on resources: [WAX 101](wax-101.md). More on how a real login is built: [the developer guide](https://docs.pixeljourney.xyz/education/antelope-ecosystem-guides/wax/developer-guides/).

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-account-permission-auditor](https://github.com/pixel-journey/wax-account-permission-auditor) — Learning demo. Flags risky permission trees, such as owner controlled by the same account's active. Scores are not chain enforcement.
- [wax-permission-visualizer-and-editor](https://github.com/pixel-journey/wax-permission-visualizer-and-editor) — Learning demo. Permission tree checks, including refusing linkauth of eosio::updateauth. Tests do not broadcast.
- [wax-social-recovery-and-key-backup-tools](https://github.com/pixel-journey/wax-social-recovery-and-key-backup-tools) — Learning demo. Social recovery is a threshold, not a shared seed. Threshold 1 is not recovery.
- [wax-safe-key-rotation-assistant](https://github.com/pixel-journey/wax-safe-key-rotation-assistant) — Learning demo. Add the new key, verify, then drop the old key. Does not broadcast updateauth.
- [px-orng-v3-randnotify-starter](https://github.com/pixel-journey/px-orng-v3-randnotify-starter) — Learning demo. Pending ORNG job that resolves once. Does not call orng.wax. Official oracle repo is worldwide-asset-exchange/wax-orng.
- [wax-wharfkit-session-keys-and-linked-permissions](https://github.com/pixel-journey/wax-wharfkit-session-keys-and-linked-permissions) — Learning demo. Limited dApp session keys as a custom permission plus linkauth. WharfKit is used for install. Unsigned until a wallet confirms.

More public labs are listed on [Open-source examples](../../developers/open-source-examples.md).
