# 🛠️ Developer guides for WAX and other Antelope chains

Last reviewed: Dec 2026

These pages are the map. The runnable labs live in the public [pixel-journey](https://github.com/pixel-journey) organization. A large set of those repositories is already public. Some labs, and the design system, are still private. If a public README still says "private preview", that line is stale.

Checked against the npm registry on 2026-12-16. Run `npm view` again before you pin a version.

## What to install

| Package | Registry latest that day | Role |
| --- | --- | --- |
| `@wharfkit/session` | 4.0.2 | Login and `transact` |
| `@wharfkit/antelope` | 4.0.2 | Names, assets, signatures, serialization |
| `@wharfkit/web-renderer` | 4.0.2 | The UI object `SessionKit` requires |
| `@wharfkit/wallet-plugin-anchor` | 4.0.2 | Anchor as one wallet plugin |

`@wharfkit/core` and `@wharfkit/react` are not on the npm registry. Do not import them.

Do not start a new app on `eosjs`, Anchor Link, or the Universal Authenticator Library.

## One login

`SessionKit` is the object you construct. `Session` is what `login` returns. The constructor requires `appName`, `chains`, `ui`, and `walletPlugins`. There is no `Session.restore()` in this version.

```ts
import { SessionKit } from "@wharfkit/session";
import { WebRenderer } from "@wharfkit/web-renderer";
import { WalletPluginAnchor } from "@wharfkit/wallet-plugin-anchor";

const kit = new SessionKit({
  appName: "Pixel Journey lab",
  chains: [
    {
      id: "1064487b3cd1a897ce03ae5b6a865651747e2e152090f99c1d19d44e01aea5a4",
      url: "https://wax.greymass.com",
    },
  ],
  ui: new WebRenderer(),
  walletPlugins: [new WalletPluginAnchor()],
});

const result = await kit.login();
const session = result.session;
if (!session) throw new Error("login did not return a session");
```

That chain id is WAX mainnet. On any other chain, read `chain_id` from that chain's `get_info` instead of copying this one. The same is true of the RPC URL. Greymass is one public endpoint, not the only one, and it can change.

## One action

```ts
const resultTx = await session.transact({
  action: {
    account: "eosio.token",
    name: "transfer",
    authorization: [session.permissionLevel],
    data: {
      from: String(session.actor),
      to: "receiver",
      quantity: "1.00000000 WAX",
      memo: "lab",
    },
  },
});
```

`transact` broadcasts unless you pass the option that says not to. A lab that claims it does not broadcast must not call this against mainnet. Build the action, or hand the signing request to a wallet, and stop.

## What this page will not pretend

- Client-side state is not custody. A balance you render is not a balance you control.
- Two contract calls are atomic only when they are actions in the same transaction and every authorization is present. Otherwise you need `eosio.msig` or a contract that sequences them.
- A transaction id plus a block header is a social seed. The sender can retry before inclusion. Value-bearing randomness on WAX is `orng.wax`. It is not on every Antelope chain.
- PowerUp (`eosio::powerup` on WAX) rents CPU and NET. It does not replace RAM, and it does not replace a permission.

## Where to go next

- Standards, including the three entropy levels: [pixel-journey-standards](https://github.com/pixel-journey/pixel-journey-standards)
- Import versions, rechecked: [late-2026-stacks.md](https://github.com/pixel-journey/pixel-journey-templates/blob/main/ai-prompts/knowledge-banks/late-2026-stacks.md)
- Permission labs: `wax-permission-visualizer-and-editor`, `wax-wharfkit-session-keys-and-linked-permissions`
- WharfKit's own repository: [wharfkit/wharfkit](https://github.com/wharfkit/wharfkit)

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [pixel-journey-standards](https://github.com/pixel-journey/pixel-journey-standards) — Standards codex: entropy levels, dependency denylist, and claim rules. A handbook, not a deployed service.
- [pixel-journey-templates](https://github.com/pixel-journey/pixel-journey-templates) — Build patterns, scaffolds, and AI collaboration templates. The README calls projects production-ready; treat that as a goal, not an audit.
- [px-antelope-contract-template](https://github.com/pixel-journey/px-antelope-contract-template) — Learning demo. Contract scaffold with TypeScript invariants. The README says nothing in the repo is deployed. The title mentions production mirrors; the C++ is not a deployed contract.
- [px-ci-cdt-deterministic-compiler](https://github.com/pixel-journey/px-ci-cdt-deterministic-compiler) — Learning demo, not the production compiler. The verification log records matching ping.wasm and ping.abi hashes from digest-pinned CDT compiles. It does not deploy.
- [px-invariant-kit](https://github.com/pixel-journey/px-invariant-kit) — Learning demo. Shared Antelope gates and composition flows. npm test. Not wasm. Auth checks are string equality, not a live permission.
- [wax-wharfkit-session-keys-and-linked-permissions](https://github.com/pixel-journey/wax-wharfkit-session-keys-and-linked-permissions) — Learning demo. Limited dApp session keys as a custom permission plus linkauth. WharfKit is used for install. Unsigned until a wallet confirms.

More public labs are listed on [Open-source examples](../../../../developers/open-source-examples.md).
