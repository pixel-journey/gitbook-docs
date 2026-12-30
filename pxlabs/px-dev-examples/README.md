# 🧪 PxDev Examples Vault

The index of Pixel Journey's educational repositories.

On 30 December 2026 the GitHub API reported **137 public repositories** in the pixel-journey organization (`GET /orgs/pixel-journey`, `public_repos`). More remain private, including the design system. If a paragraph below still tells you to request access before you can read standards or templates, that paragraph is stale. Those two repositories are public.

**https://github.com/pixel-journey**

A repository name in a list is not a promise that the repo exists. Search the org. If the name is missing, do not create a second repo for a topic that already has a lab. Extend the one that is there.

## What is public right now

| Repository | Status | What it actually is |
| --- | --- | --- |
| [gitbook-docs](https://github.com/pixel-journey/gitbook-docs) | Public | These pages |
| [pixel-journey-standards](https://github.com/pixel-journey/pixel-journey-standards) | Public | The codex: tiers, scorecard, entropy levels, what not to claim |
| [pixel-journey-templates](https://github.com/pixel-journey/pixel-journey-templates) | Public | Personas, scaffolds, and [late-2026-stacks.md](https://github.com/pixel-journey/pixel-journey-templates/blob/main/ai-prompts/knowledge-banks/late-2026-stacks.md) |
| [pixel-journey-design-system](https://github.com/pixel-journey/pixel-journey-design-system) | Private | Style guide and token rules. There is no `@px/design-tokens` package |
| [wax-ecosystem-blueprint-catalog](https://github.com/pixel-journey/wax-ecosystem-blueprint-catalog) | Private | The brainstorm index. Many of the individual `wax-*` labs it points at are already public |

## Rules the old version of this page got wrong

1. **Public primitives first, not "zero contracts."** Use AtomicAssets, `eosio.token`, `eosio.msig`, and the other accounts in [PUBLIC-PRIMITIVES.md](https://github.com/pixel-journey/wax-ecosystem-blueprint-catalog/blob/main/PUBLIC-PRIMITIVES.md) when they already do the job. Write a contract when one transaction must hold value for people who are not all online to sign.
2. **Client-side state is not custody.** A cached balance is a reminder. The chain is the record.
3. **Three entropy levels, not one "fair" seed.** A transaction id plus a finalized block header is a social seed. The sender can retry before inclusion. Two players who can both walk away need commit-reveal. A paid drop on WAX needs `orng.wax`. That contract is not on every Antelope chain. A transaction id is not an MPC nonce.
4. **WharfKit for Antelope sessions.** `@wharfkit/session` 4.0.2, with `SessionKit`, `@wharfkit/web-renderer`, and a wallet plugin. `@wharfkit/react` and `@wharfkit/core` are not on npm. Do not start a new app on `eosjs`.
5. **Recheck versions.** The stack bank records what the registry said. It is not a pin you copy a year later.

## Labs that already demonstrate those rules

These are public. Read the README's non-claim before you treat the code as a chain write.

**Permissions.** [wax-permission-visualizer-and-editor](https://github.com/pixel-journey/wax-permission-visualizer-and-editor), [wax-account-permission-auditor](https://github.com/pixel-journey/wax-account-permission-auditor), [wax-wharfkit-session-keys-and-linked-permissions](https://github.com/pixel-journey/wax-wharfkit-session-keys-and-linked-permissions). They build or score a permission tree. They do not broadcast `updateauth`.

**NFTs.** [wax-atomicassets-v2-action-previews](https://github.com/pixel-journey/wax-atomicassets-v2-action-previews) previews author-swap, RAM payer, and `createoffer`, and contrasts that with an AtomicMarket buy offer. [px-aa-mutable-vector-arrays-crud](https://github.com/pixel-journey/px-aa-mutable-vector-arrays-crud) shows that erasing a vector shifts later indexes. Neither one writes to a chain.

**Randomness.** [wax-generative-art-seed-canvas](https://github.com/pixel-journey/wax-generative-art-seed-canvas) draws from a transaction id. That is art, not a prize. [px-orng-legacy-receiverand-adapter](https://github.com/pixel-journey/px-orng-legacy-receiverand-adapter) checks that a legacy callback claims to come from `orng.wax`. [wax-advanced-drop-mechanics-toolkit](https://github.com/pixel-journey/wax-advanced-drop-mechanics-toolkit) is a pity-and-allowance simulator. It is not `atomicdropsx`, and its chances are allowed to sum past 1 so you can see the bug.

**Alcor.** [wax-alcor-v2-range-optimizer](https://github.com/pixel-journey/wax-alcor-v2-range-optimizer), [wax-alcor-orderbook-depth-radar](https://github.com/pixel-journey/wax-alcor-orderbook-depth-radar), and [wax-alcor-pool-migration-tracker](https://github.com/pixel-journey/wax-alcor-pool-migration-tracker) are educational arithmetic. Their own descriptions say they do not read a live v2 or v3 pool. Do not cite them as a quote.

## The map, and which names are not repos yet

The categories below are the subjects the vault is for. A backtick name is a **catalog label** from an older plan. Use it only if `github.com/pixel-journey/<name>` exists. Several of the labels from the 2026 plan (`px-verifiable-tx-memo-seeds`, `px-nextjs-15-wharfkit-pixel-shell`, `px-hot-or-not-voting-arena-full`) were never the repository name. The real labs use the `wax-*` and `px-*` names linked above.

### WAX and Antelope fundamentals

Resources, actions, tables, permissions. Start with [WAX 101](https://docs.pixeljourney.xyz/education/getting-set-up-on-wax/wax-101) and the [developer guide](https://docs.pixeljourney.xyz/education/antelope-ecosystem-guides/wax/developer-guides/). PowerUp rents CPU and NET. It does not buy RAM and it does not change who may sign.

### Frontends

Next.js, session login, and a state cache. Do not write "Next.js 15" as the current line without checking the stack bank. A leaderboard that updates on a timer is not proof the chain moved.

### AtomicAssets and Pixals

Galleries, tiers, mint, burn, and mutable data. Mutable vector indexes shift on erase. A tier named Holder or Whale is a product rule. It is not an AtomicAssets feature unless a contract stores it.

### Alcor and other markets

Quotes, routing, and depth. Alcor's HTTP API has a v2 surface that is still hosted and a v3 surface that new code should prefer. Confirm the path against Alcor's current docs before you pin a URL. The public `wax-alcor-*` labs do not perform that read.

### Wallets and keys

Session login is not key export. A lab that derives an EVM or Solana key must say where the seed lives and must not print it. Chrome extension samples stay on Manifest V3. No remote code.

### Games and votes

A social pairing may use a transaction id. A pool that pays may not. PxHot's product page says the same thing. Do not describe a memo seed as trustless prize randomness.

### Offline, languages, and motion

Cache the shell. Queue an intent. On reconnect, rebuild the action. `prefers-reduced-motion` turns scanlines off. Pixel art scales by whole numbers.

### Indexers, automation, agents

Hyperion is a history read. It is not the account. An agent may prepare an action. It does not get to broadcast a mainnet transfer because a queue woke up.

## How to start

1. Open [github.com/pixel-journey](https://github.com/pixel-journey) and read a public README.
2. Run the test that README names. If the README says the code does not broadcast, do not add a broadcast to "finish" the lab.
3. For a private repository, ask. Do not assume the whole org is private.
4. Teachers and researchers: [who these repos are for](https://github.com/pixel-journey/pixel-journey-standards/blob/main/standards/educational-blueprints/WHO-THESE-REPOS-ARE-FOR.md). Pixel Journey is not a school and is not affiliated with one.

*Educational labs. A README that says "not a chain write" means it.*

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [pixel-journey-standards](https://github.com/pixel-journey/pixel-journey-standards) — Standards codex: entropy levels, dependency denylist, and claim rules. A handbook, not a deployed service.
- [pixel-journey-templates](https://github.com/pixel-journey/pixel-journey-templates) — Build patterns, scaffolds, and AI collaboration templates. The README calls projects production-ready; treat that as a goal, not an audit.
- [px-invariant-kit](https://github.com/pixel-journey/px-invariant-kit) — Learning demo. Shared Antelope gates and composition flows. npm test. Not wasm. Auth checks are string equality, not a live permission.
- [discussions](https://github.com/pixel-journey/discussions) — Written map of Pixel Journey lab discussion topics. The README says it is not a milestone tracker.

More public labs are listed on [Open-source examples](../../developers/open-source-examples.md).
