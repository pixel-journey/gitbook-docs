# 🧪 Local testing

Test the rule before you deploy. A passing front end is not a passing contract.

## What to test

- Authorization: an action without the required permission fails.
- Table keys: a second insert with the same key fails, and an erase removes only that row.
- Asset strings: precision and symbol must match. `1.00000000 WAX` is not `1.0000 WAX`.
- Notify handlers: a transfer notify should ignore transfers that are not meant for this contract.
- Non-claims: if the lab says it does not broadcast, the test must not send a mainnet transaction.

The public [px-invariant-kit](https://github.com/pixel-journey/px-invariant-kit) is a learning demo of shared gates. Its README says auth checks in that kit are string equality, not a live permission. Do not treat that as `require_auth`.

## Where to run

Use a local node or a public testnet account. Jungle is the usual Antelope test network named by WharfKit's own site for a free test account. Confirm the current testnet endpoint before you send anything. This page does not invent a chain id.

Mainnet is not a test environment. A lab that claims it does not broadcast must not call `session.transact` against mainnet.

Official docs: [WAX Blockchain Documentation](https://docs.wax.io/). WharfKit test-wallet note: [wharfkit.com](https://wharfkit.com/).

Next: [Deploy and permissions safety](deploy-and-permissions.md).
