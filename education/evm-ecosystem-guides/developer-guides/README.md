# 💠 Developer guides for EVM chains

A large set of Pixel Journey labs is already public on [github.com/pixel-journey](https://github.com/pixel-journey). Most of them are Antelope labs. This page is the EVM map. It is not a second copy of those labs.

Checked against the npm registry on 2026-12-16. Run `npm view` again before you pin.

## What the registry said that day

| Package | Latest | How to treat it |
| --- | --- | --- |
| `viem` | 2.58.13 | The client library for new Pixel Journey EVM code. This is a v2 release. Do not write "use viem v3" until `npm view viem version` says 3. |
| `wagmi` | 3.7.12 | React hooks on top of viem. Hook names changed between major versions. Read the docs for the major you installed. Do not copy `useContractRead` or `useContractWrite` from older guides. |
| `@rainbow-me/rainbowkit` | 2.2.11 | One wallet picker. Confirm it supports the wagmi major you installed before you add it. |

```bash
npm view viem version
npm view wagmi version
```

## A public client, not a signer you invent

```ts
import { createPublicClient, http } from "viem";
import { mainnet } from "viem/chains";

const client = createPublicClient({
  chain: mainnet,
  transport: http(),
});

const block = await client.getBlockNumber();
```

That reads. It does not send. A write needs a wallet client the user approved. Never put a private key in the frontend, and never put one in a tutorial that people will paste.

## Rules that survive a library upgrade

- An unlimited ERC-20 `approve` lets the spender move the whole balance until you set it back. Prefer a permit or a capped approval when the protocol supports it.
- `tx.origin` is not "the user" once an account can delegate execution to another contract. Check the caller the protocol actually trusts.
- Name the `solc` version you installed. Do not call a version current because a blog did.
- A chain id, a contract address, and a decimal count come from that chain's docs or from a test you ran. They are not portable between mainnet, Base, and Polygon.

## What we are not claiming here

This page does not ship a Foundry invariant suite, an account-abstraction lab, or a bridge. Those are separate repositories if we add them. Until then, the primary sources are [viem.sh](https://viem.sh), [wagmi.sh](https://wagmi.sh), and the Foundry book at [book.getfoundry.sh](https://book.getfoundry.sh).

Antelope sessions are a different stack. Do not import WharfKit to talk to an EVM chain, and do not import viem to talk to WAX.
