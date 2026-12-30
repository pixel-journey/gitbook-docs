# 🏚️ Abandoned dApps: what to do with your assets

A WAX dApp can lose its website, its company, or its domain while the contract account still holds deposits. Work from the chain and from keys you already control.

Check the current snapshot on [Ecosystem status](ecosystem-status.md). Check who can change a contract with [How to check who controls a contract](check-who-controls-a-contract.md).

## 1. Withdraw while the contract still accepts withdrawals

If you still have tokens, LP, staked NFTs, wrapped NFTs, or farm rewards in a contract:

1. Confirm the contract account name from an old transaction on **your** account, not from a new website.
2. Open that account on [waxblock.io](https://waxblock.io) and read recent actions. A recent `claim`, `withdraw`, `unstake`, `redeem`, or `instaredeem` shows the contract is still processing exits.
3. If the official site still loads, use that site.
4. If the official site is down, use an explorer action only when you understand every field. See the contract-control guide.
5. Withdraw a small amount first. Then withdraw the rest if the first exit lands in your account.

Examples checked on 30 Dec 2026, with the product site failing or moved:

- `farms.waxdao` processed `claim` while [waxdao.io](https://waxdao.io) returned HTTP 403.
- `dapp.fusion` processed `instaredeem` while [waxfusion.io](https://waxfusion.io) returned HTTP 403.
- `pepperstake` processed `withdraw` while `pepperstake.com` redirected to a domain-sale page. [pepperstake.online](https://pepperstake.online) still loaded.
- `rwax` processed `redeem` while `rwax.io` failed to load. [r-wax.io](https://r-wax.io) loaded.
- `neftyblocksp` processed `claim` while [neftyblocks.com](https://neftyblocks.com) timed out.

These examples can change. Re-check before you sign.

Assets that never left your WAX account do not need a withdrawal. Confirm the balance on an explorer.

## 2. Verify contract owners before you send anything else

Before a new deposit, listing, or wrap:

- Read `owner` and `active` on the contract account.
- Follow any admin account listed there.
- Look for recent `updateauth` or `setcode`.
- If the owner is unknown, keep the amount small or wait.

A live contract with an unknown owner can still pay a withdrawal today and change rules tomorrow.

## 3. Beware impersonation sites

After a front end dies, lookalike sites appear. In the 30 Dec 2026 check:

- `www.wombat.app` and `dungeon.wombat.app` redirected to `survey-twist.com`.
- `tacoswap.com` was a parked sale page. The Taco Swap app loaded at [swap.tacocrypto.io](https://swap.tacocrypto.io).
- `pepperstake.com` redirected to HugeDomains. The staking app title loaded at [pepperstake.online](https://pepperstake.online).
- `wuffi.io` redirected to a Giphy page.
- `pfpwizard.com` showed an AI avatar product named PFP Studio. That is not confirmation that the old WAX PFPWizard site moved there.

Type the domain yourself. Do not use a link from a DM, a reply, or a “support” ticket you did not open.

`wax.bloks.io` now redirects to the XPR Network explorer. Use [waxblock.io](https://waxblock.io) or [wax.eosauthority.com](https://wax.eosauthority.com) for WAX accounts.

## 4. Never enter keys on an unknown front end

Your private key, owner key, and recovery phrase stay in the wallet you already use.

Do not type them into:

- a redirected old domain
- a new “recovery portal”
- a Google Form, Discord bot, or Telegram bot
- a site that asks you to “verify” or “migrate” a wallet

Connecting a wallet is enough for a site to ask you to sign. Read every action. If the prompt includes `updateauth`, stop.

If you already typed a key into an unknown page, treat that key as public. From a clean device, move remaining assets to a new account if you still can, and stop using the exposed key.

## 5. Wallet-specific leftovers

**Wombat.** If you created a WAX account in Wombat and later claimed or exported the keys, those keys still control the account. Import them only into a wallet you already trust, such as Anchor, and only from your own backup. Do not recover them through a current wombat.app page.

**My Cloud Wallet.** Use [www.mycloudwallet.com](https://www.mycloudwallet.com). Current docs describe sign-in, a passkey, and a 12-word recovery phrase.

**Packs and drops.** If a pack site is down, the pack NFT is usually still in your account or already transferred to a pack contract. Identify the contract from the pack’s transfer history (`neftyblocksp` or `atomicpacksx` are common). Do not send a pack to a contract name from a random guide unless you have matched it to that pack’s own history.

## Short checklist

1. Find the assets on an explorer.
2. Identify the contract from your own history.
3. Check owner permissions and recent code updates.
4. Withdraw with the official site if it still loads.
5. Use an explorer only for an action you understand.
6. Ignore recovery links from strangers.
7. Never enter keys on an unknown front end.

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-neftyblocks-RAM-sweeper](https://github.com/pixel-journey/wax-neftyblocks-RAM-sweeper) — Recovery documentation, not a new product. Offline page for attempting withdrawals from legacy NeftyBlocks-class contracts. Live table reads and withdraws are marked untested.
- [wax-ram-cleanup-garbage-collection-assistant](https://github.com/pixel-journey/wax-ram-cleanup-garbage-collection-assistant) — Learning demo. Byte estimate and unsigned RAM buy or sell plan. No table is scanned.
- [wax-account-permission-auditor](https://github.com/pixel-journey/wax-account-permission-auditor) — Learning demo. Flags risky permission trees, such as owner controlled by the same account's active. Scores are not chain enforcement.

More public labs are listed on [Open-source examples](../developers/open-source-examples.md).
