# ☀️ Developer guides for Solana

Pixel Journey's public labs are mostly Antelope. This page says how to start a Solana client without copying the legacy library those labs do not use.

Checked against the npm registry on 2026-12-30.

| Package | Latest that day | Use |
| --- | --- | --- |
| `@solana/kit` | 8.7.0 | New TypeScript. Pipe helpers, transaction messages, signers that are not the old `Keypair` class. |
| `@solana/web3.js` | still published | Legacy `Connection`, `Transaction`, and `PublicKey` classes. Do not start a new lab on them. |

```bash
npm view @solana/kit version
```

## What changed in the recommendation

Older copies of this page said to start with `@solana/web3.js` plus a global Anchor CLI install. That is the previous generation. Kit is the library we want in new code. Anchor's install path has moved more than once, so follow Anchor's own docs for the version you pin rather than a one-line `npm install -g` from this page.

Wallet buttons (Phantom, Solflare, and others) are a separate choice from the client library. Pick a maintained adapter and read its peer-dependency range. Do not assume it matches Kit until you have installed both and the types compile.

## A boundary, not a transfer sample

This guide will not include a mainnet `SystemProgram.transfer`. A pasted transfer is how tutorials leak into real losses. Build the message, show the accounts it will lock, and let the user sign in a wallet. If you need a test, use devnet and a key that holds nothing you care about.

## Rules that are easy to get wrong

- Every account a program will read or write has to be in the instruction. Solana does not look them up for you.
- A program-derived address is determined by the program id and the seeds. Changing a seed is a different account, not a migration.
- Token-2022 extensions can freeze, transfer-fee, or withhold a balance. Read the mint before you treat it as a normal SPL token.
- An RPC URL in a tutorial is an example. Prefer the cluster your wallet is actually on.

## Where to read further

- Kit: the `@solana/kit` readme on npm and the Solana developer docs
- Pixel Journey stack bank, with the same version check: [late-2026-stacks.md](https://github.com/pixel-journey/pixel-journey-templates/blob/main/ai-prompts/knowledge-banks/late-2026-stacks.md)
- Antelope sessions stay on WharfKit. Do not mix the two clients in one function.

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [px-rng-crosschain-solana-pyth](https://github.com/pixel-journey/px-rng-crosschain-solana-pyth) — Learning demo. Unsent Pyth Entropy and Switchboard request bodies. Not a live Solana client.
- [pixel-journey-standards](https://github.com/pixel-journey/pixel-journey-standards) — Standards codex: entropy levels, dependency denylist, and claim rules. A handbook, not a deployed service.
- [pixel-journey-templates](https://github.com/pixel-journey/pixel-journey-templates) — Build patterns, scaffolds, and AI collaboration templates. The README calls projects production-ready; treat that as a goal, not an audit.

More public labs are listed on [Open-source examples](../../../developers/open-source-examples.md).
