# 🔐 Deploy and permissions safety

Deploying a contract replaces the code on that account. Anyone who can use the account's active or owner permission can change what the contract does. Check that before users deposit anything.

Read [How to check who controls a contract](../ecosystem-status/check-who-controls-a-contract.md) and [WAX security tips](../education/getting-set-up-on-wax/wax-security-tips.md).

## Permissions

- `owner` should not be the daily key.
- `active` signs ordinary actions.
- A custom permission plus `linkauth` can limit a dApp session to named actions. The learning demo is [wax-wharfkit-session-keys-and-linked-permissions](https://github.com/pixel-journey/wax-wharfkit-session-keys-and-linked-permissions). It stays unsigned until a wallet confirms.
- Do not `linkauth` `eosio::updateauth` to a hot key. That lets the linked key change permissions.
- `eosio.msig` is a proposal with its own approvals. It is not the same thing as an account permission threshold. See the learning demo [wax-multi-sig-proposal-builder-and-simulator](https://github.com/pixel-journey/wax-multi-sig-proposal-builder-and-simulator).

## Deploy checklist

1. Compile with the pinned CDT image and keep the wasm hash.
2. Read the account permissions on an explorer such as [waxblock.io](https://waxblock.io).
3. Deploy only from a permission you intend to keep.
4. After deploy, read the code hash again.
5. Do not put a private key in a repository, a memo, or a browser page.

Uncertain: this docs repo does not publish a production deploy script. Follow the contract's own README and the chain's current deploy action, `eosio::setcode` and `eosio::setabi`, rather than a copied command from an old guide.

Next: [AtomicAssets integration](atomicassets.md).
