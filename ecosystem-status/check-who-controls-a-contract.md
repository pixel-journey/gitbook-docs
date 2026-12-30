# 🔎 How to check who controls a contract before you use it

On WAX, a website can disappear while the contract account keeps running. The people who can replace that contract are the people who control the contract account’s `owner` permission. Check that before you stake, list, wrap, or send assets to the contract.

This page is about Antelope accounts on WAX in 2026–2027. It is not EVM advice.

See also: [Ecosystem status](ecosystem-status.md) and [Abandoned dApps](abandoned-dapps.md).

## What “who controls the contract” means

Every Antelope account has at least two permissions:

- **`owner`**: the root permission. Whoever satisfies `owner` can change `owner` and `active`, and can usually replace the contract code.
- **`active`**: the everyday permission. A contract account’s `active` permission almost always includes the special authority `account@eosio.code`, which lets the contract send inline actions as itself.

A contract is **updatable** when some key or account can satisfy `owner` (or another permission that is allowed to run `eosio::setcode` / `eosio::setabi`). A contract is **not updatable by a normal owner** only when no usable authority remains on `owner`. That is uncommon. Do not assume a contract is frozen just because the website is gone.

`eosio.code` on `active` does **not** mean the contract is locked. It means the contract code may act as that account. The `owner` permission is still the place to look for who can change the code.

Protocol background: [Accounts and permissions](https://docs.infrablockchain.net/infrablockchain-antelope/for-developers/overview/protocol/accounts-and-permissions).

## Read permissions on waxblock.io

1. Open the contract account, for example [https://waxblock.io/account/atomicmarket](https://waxblock.io/account/atomicmarket) or [https://waxblock.io/account/farms.waxdao](https://waxblock.io/account/farms.waxdao).
2. Find the permissions panel. Read `owner` first, then `active`.
3. Write down:
   - the **threshold**
   - every **public key**
   - every **account@permission** entry, including `eosio.code`
4. If `owner` lists another account, open that account and repeat. Control often sits one hop away. Example from 30 Dec 2026: `atomicmarket` owner is `admin.wax@owner` plus `pink.gg@owner`, and `pink.gg` owner is `facings@owner`.
5. Check **last code update** on the same account page. A recent `setcode` means someone who can update the contract did so.

[EOS Authority for WAX](https://wax.eosauthority.com) shows the same permission data if you want a second explorer.

## Read the same data with `get_account`

Any public WAX chain API can return the account. Example:

```bash
curl -s https://wax.greymass.com/v1/chain/get_account \
  -H 'Content-Type: application/json' \
  -d '{"account_name":"farms.waxdao"}'
```

Other public endpoints used in the 30 Dec 2026 check: `https://api.waxsweden.org` and `https://wax.eosusa.io`.

In the JSON:

- `permissions[]` is the list of named permissions.
- `required_auth.threshold` is how much weight is needed.
- `required_auth.keys` are public keys.
- `required_auth.accounts` are other account permissions.
- `last_code_update` is when the contract code last changed. `1970-01-01T00:00:00.000` means the account has no contract code.

Compare two endpoints if a result looks surprising.

## Spot recent permission changes

Permission changes are `eosio::updateauth` actions. Code changes are `eosio::setcode`.

On waxblock.io, open the contract account history and look for those action names. On Hyperion:

```bash
curl -s 'https://wax.eosrio.io/v2/history/get_actions?account=admins.nefty&filter=eosio:updateauth&limit=5&sort=desc'
```

A recent `updateauth` on a contract, or on the admin account that owns it, is a reason to pause. On 9 Nov 2025, `admins.nefty` added `sato.nefty@active`. That is a public fact. Who operates `sato.nefty` after that date still needs a separate check.

Also look at the accounts listed on `owner`. If a new account appears, open it. Check when it was created.

## Updatable contract vs locked-looking permissions

Use this reading order:

1. If `owner` has keys or accounts that can meet the threshold, the contract is updatable by whoever controls those keys or accounts.
2. If `owner` is a multisig, list every member and the threshold. Example: `dapp.fusion` owner on 30 Dec 2026 needed weight 4 from `admin.wax` (weight 2), `guild.waxdao`, `oig`, `waxhiveguild`, and `waxswedenorg`.
3. If `active` contains `thisaccount@eosio.code`, that is normal for a contract. It does not freeze the code.
4. If `owner` has an empty key list and an empty account list, nobody can satisfy `owner` through the usual path. Treat that as unusual and re-check on a second explorer. Do not treat an empty-looking website as proof that code cannot change.
5. Custom permissions such as `deploy`, `config`, or `set` can also change settings or code, depending on the contract. Read those too.

A public key on `owner` tells you which key can sign. It does not tell you the person’s name. If no official source names the operator, write **unknown**.

## Read recent actions

A live contract still receives actions after a website dies.

On waxblock.io, open the contract account and read recent activity. Confirm the action names you expect, such as `claim`, `withdraw`, `redeem`, `unstake`, or `transfer`.

If the contract has had no user actions for a long time, withdrawals may still be possible, but the front end, API, or RAM payer may be gone. Test with a small amount only after you understand the action.

## What “dead front end, live contract” means

The website is a client. The contract account holds the rules and, for staking or wrapping products, often holds the assets until you withdraw.

If the site returns 403, fails TLS, or redirects somewhere unrelated:

- Your WAX tokens and NFTs that are still in **your** account stay there.
- Assets you already deposited sit in the contract until a valid withdraw, claim, unstake, or redeem action succeeds.
- Anyone who can update the contract can change those rules later.

That is why a 403 site plus a live `claim` action is not the same as “the project is gone, ignore the contract.”

## Interact through an explorer only when you understand the action

waxblock.io can submit contract actions if you connect a wallet. Use that only when:

- you know the contract account name
- you know the action name and every field
- you can explain what the action will move
- you have checked the same action in a past successful transaction on your account or a public example you trust

Read the wallet prompt: account, action name, and data. A login is not a transfer. A transfer of an NFT to a pack contract is not a claim until the claim action runs.

The older waxblock walkthrough is [Using contracts/actions directly from waxblock.io](../introduction/wax-ecosystem-guides/waxblock.io-explorer/using-contracts-actions-directly-from-waxblock.io.md). If a field is unclear, stop.

Do not paste a private key into an explorer, a “recovery” page, or a support chat.

## What you can revoke or limit on Antelope

Antelope does not use ERC-20 allowances. There is no infinite token approval sitting on `eosio.token` for you to “revoke” later. A token or NFT moves when a signed action authorizes that move.

What you can still review on **your** account:

- **Permissions and keys.** If you added a custom permission, or if `active` or `owner` lists a key or account you do not recognize, change it with `updateauth` from a permission that still controls the account. If `owner` itself was replaced, you may already have lost the account.
- **`linkauth` links.** A custom permission can be limited to one contract action. `unlinkauth` removes that link. Background: [Creating and linking custom permissions](https://docs.infrablockchain.net/infrablockchain-antelope/for-developers/developer-guides-infrablockchain-antelope-native/smart-contract-development/creating-and-linking-custom-permissions).
- **Contract accounts on your permissions.** If your `active` permission lists `somecontract@eosio.code`, that contract can send inline actions as you. Remove that entry if you no longer intend it. Many WAX contracts do **not** need this; they ask you to sign each action, or they use a deposit you already transferred.
- **AtomicAssets collection authorities.** Collection `authorized_accounts` and `notify_accounts` are collection settings, not wallet token allowances. See [AtomicAssets permissions and notify authority](../education/common-guides/atomic-assets-permissions-and-notify-authority.md).
- **Open balances and deposits.** Some markets keep a contract balance or a staked position. Withdraw that balance with the contract’s own withdraw or claim action. That is a contract balance, not an ERC-20 approval.

After a suspicious signature, check your account history immediately. If `updateauth` or `linkauth` ran and you did not intend it, treat the account as compromised and move remaining assets only if you still control `owner`.

## Red flags

- The site asks for a private key, seed phrase, or owner key.
- The domain is one character off from the official name, or an old domain now redirects to a survey, casino, or parked sale page.
- The wallet prompt includes `updateauth`, `linkauth`, or a transfer you did not start.
- The contract `owner` changed recently and no official source explains the change.
- A new “recovery”, “migration”, or “claim your stuck NFT” site appears after a front end dies.
- Support contacts you first in Discord, Telegram, or X and asks you to connect a wallet.
- The explorer action data does not match the docs or a previous successful transaction.
- The contract can be updated by a single unknown key, and you are about to deposit a large amount.

When the front end is already gone, follow [Abandoned dApps: what to do with your assets](abandoned-dapps.md).

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-account-permission-auditor](https://github.com/pixel-journey/wax-account-permission-auditor) — Learning demo. Flags risky permission trees, such as owner controlled by the same account's active. Scores are not chain enforcement.
- [wax-permission-visualizer-and-editor](https://github.com/pixel-journey/wax-permission-visualizer-and-editor) — Learning demo. Permission tree checks, including refusing linkauth of eosio::updateauth. Tests do not broadcast.
- [wax-multi-sig-proposal-builder-and-simulator](https://github.com/pixel-journey/wax-multi-sig-proposal-builder-and-simulator) — Learning demo. Separates a permission weight from an eosio.msig proposal. Requests are not broadcast.

More public labs are listed on [Open-source examples](../developers/open-source-examples.md).
