# 📚 Smart-contract examples

A structured learning path of **30 public WAX / Antelope C++17 smart-contract repositories** in the [pixel-journey](https://github.com/pixel-journey) organization. Every repository listed below compiles deterministically with `waxteam/cdt:v5.0.3wax02-v4.1.0` in GitHub Actions via `pixel-journey-standards` and pairs its contract with automated tests and worked documentation.

> **Educational status:** Every repository on this page is an educational example. None of these example contracts are deployed on WAX mainnet or audited for production custody. Always prefer existing battle-tested WAX primitives (`eosio.token`, `eosio.msig`, `atomicassets`, `orng.wax`, Alcor `swap.alcor`, TacoSwap `swap.taco`) before writing custom contracts.

## Depth tiers (0 to 3)

Depth tiers describe technical complexity only:

- **Tier 0 (Foundations):** Scaffolds, build pipelines, basic tables, and singletons.
- **Tier 1 (Core Primitives):** Tokens, `on_notify` handlers, RAM hygiene, soulbound ledgers, and read-only queries.
- **Tier 2 (Applied DeFi, NFTs & VRF):** Vesting, fee splitters, AtomicAssets blends, staking, `orng.wax` VRF, and `eosio.msig` governance.
- **Tier 3 (Advanced Invariants & Security):** Constant-product AMMs, Merkle-proof bitmaps, table migrations, and security anti-patterns.

---

## Tier 0: Foundations & deterministic builds

| Repository | Tier | What it teaches |
| --- | --- | --- |
| [px-antelope-contract-template](https://github.com/pixel-journey/px-antelope-contract-template) | 0 | Starter Antelope C++ contract scaffold with singleton pause, ping counter, and invariant tests. |
| [px-ci-cdt-deterministic-compiler](https://github.com/pixel-journey/px-ci-cdt-deterministic-compiler) | 0 | Reproducible CDT container pinning and two-pass deterministic WASM/ABI build checks in CI. |
| [wax-contract-testing-patterns](https://github.com/pixel-journey/wax-contract-testing-patterns) | 0 | Isolating pure C++17 math in shared headers for fast native tests alongside deterministic CDT builds. |

## Tier 1: Core tables, tokens, routing & read-only queries

| Repository | Tier | What it teaches |
| --- | --- | --- |
| [px-token-balance-ledger](https://github.com/pixel-journey/px-token-balance-ledger) | 1 | `eosio.token`-style `create`/`issue`/`retire`/`transfer`/`open`/`close` with supply conservation and RAM hygiene. |
| [px-game-virtual-balance-ledger](https://github.com/pixel-journey/px-game-virtual-balance-ledger) | 1 | Non-transferable soulbound game points ledger (not a token, no monetary value) with lifetime counters. |
| [px-memo-action-router](https://github.com/pixel-journey/px-memo-action-router) | 1 | Strict `get_first_receiver()` anti-spoofing, deterministic `action:payload` memo grammar, and `checksum256` anti-replay. |
| [wax-contract-readonly-and-return-values](https://github.com/pixel-journey/wax-contract-readonly-and-return-values) | 1 | `[[eosio::action, eosio::read_only]]` zero-signature RPC queries and structured `action_return_value` receipts. |
| [px-token-pausable-emergency-guard](https://github.com/pixel-journey/px-token-pausable-emergency-guard) | 1 | Singleton emergency pause with custom linked guardian permissions (`linkauth`) and `eosio.msig` recovery unpause. |
| [px-treasury-incoming-fee-splitter](https://github.com/pixel-journey/px-treasury-incoming-fee-splitter) | 1 | Exact-sum `10000 bps` incoming fee splitter using `__uint128_t` floor math with remainder-on-last-leg conservation. |

## Tier 2: Vesting, AtomicAssets, staking, VRF & governance

| Repository | Tier | What it teaches |
| --- | --- | --- |
| [px-treasury-linear-cliff-vesting](https://github.com/pixel-journey/px-treasury-linear-cliff-vesting) | 2 | Cliff-then-linear token vesting with `by_beneficiary` secondary index and permissionless `claim` (deferred-tx alternative). |
| [px-token-dex-differentiated-tax](https://github.com/pixel-journey/px-token-dex-differentiated-tax) | 2 | Differentiated transfer tax distinguishing whitelisted DEX pools from standard wallet transfers. |
| [px-cpu-eosio-powerup-sponsor-pool](https://github.com/pixel-journey/px-cpu-eosio-powerup-sponsor-pool) | 2 | CPU PowerUp sponsorship quotas and slippage guards for onboarding WAX users. |
| [px-blend-simple-nft-to-nft](https://github.com/pixel-journey/px-blend-simple-nft-to-nft) | 2 | Template-exact AtomicAssets NFT-to-NFT blend verifying live `atomicassets::assets` rows before burn/treasury + mint. |
| [px-blend-schema-wildcard-recipes](https://github.com/pixel-journey/px-blend-schema-wildcard-recipes) | 2 | Two-pass AtomicAssets recipe matcher binding exact `template_id` slots before `-1` schema-scoped wildcards. |
| [px-blend-hybrid-ft-plus-nft](https://github.com/pixel-journey/px-blend-hybrid-ft-plus-nft) | 2 | Hybrid fungible-token plus NFT AtomicAssets blend accounting and atomic disposition. |
| [px-aa-mutable-rpg-xp-and-leveling](https://github.com/pixel-journey/px-aa-mutable-rpg-xp-and-leveling) | 2 | AtomicAssets mutable attribute map updates enforcing XP-to-level consistency without wiping sibling fields. |
| [px-stake-nft-noncustodial-scanner](https://github.com/pixel-journey/px-stake-nft-noncustodial-scanner) | 2 | Non-custodial NFT staking that re-verifies live `atomicassets::assets` ownership at claim time and clears stale rows. |
| [px-stake-nft-custodial-masterchef](https://github.com/pixel-journey/px-stake-nft-custodial-masterchef) | 2 | Custodial NFT MasterChef staking with `__uint128_t` `acc_per_share`, anti-double-stake table, and harvest-before-weight-change. |
| [px-stake-ft-single-sided-vault](https://github.com/pixel-journey/px-stake-ft-single-sided-vault) | 2 | Single-sided FT staking vault with `__uint128_t` floor mint, floor/ceiling burn, and virtual-offset inflation protection. |
| [px-orng-v3-randnotify-starter](https://github.com/pixel-journey/px-orng-v3-randnotify-starter) | 2 | WAX `orng.wax` VRF job table with inline `requestrand` and idempotent `receiverand` / `randnotify` callback gates. |
| [px-orng-coinflip-escrow](https://github.com/pixel-journey/px-orng-coinflip-escrow) | 2 | Two-state wager escrow settled by `orng.wax` VRF with rejection sampling. |
| [px-orng-weighted-loot-table-cdf](https://github.com/pixel-journey/px-orng-weighted-loot-table-cdf) | 2 | Weighted loot table using CDF prefix sums, `std::upper_bound`, and unbiased `orng.wax` VRF rejection sampling. |
| [px-orng-byte-slicer-multi-roll](https://github.com/pixel-journey/px-orng-byte-slicer-multi-roll) | 2 | Slicing an `orng.wax` VRF root seed into multiple independent rejection-sampled die rolls without modulo bias. |
| [px-orng-fisher-yates-deck-shuffler](https://github.com/pixel-journey/px-orng-fisher-yates-deck-shuffler) | 2 | 52-card Fisher-Yates shuffle expanding an `orng.wax` VRF root seed with chained `eosio::sha256` and rejection sampling. |
| [px-rng-fallback-commit-reveal](https://github.com/pixel-journey/px-rng-fallback-commit-reveal) | 2 | Two-party P2P commit-reveal escrow using on-chain `eosio::sha256` and permissionless timeout slashing. |
| [wax-contract-eosio-msig-timelock](https://github.com/pixel-journey/wax-contract-eosio-msig-timelock) | 2 | Two-step timelocked governance paired with verified WAX mainnet `eosio.msig` actions (`propose`/`approve`/`exec`/`cancel`). |

## Tier 3: Advanced DeFi invariants, migrations & security

| Repository | Tier | What it teaches |
| --- | --- | --- |
| [wax-contract-amm-constant-product](https://github.com/pixel-journey/wax-contract-amm-constant-product) | 3 | Constant-product AMM (`x * y = k`) with `__uint128_t` fee-on-input math, `min_out` slippage guard, and `MINIMUM_LIQUIDITY` lock. |
| [wax-contract-merkle-airdrop](https://github.com/pixel-journey/wax-contract-merkle-airdrop) | 3 | RAM-efficient Merkle-proof airdrop with 40-byte domain-separated leaves, sorted-pair `eosio::sha256`, and 64-bit claim bitmaps. |
| [wax-contract-table-migrations-and-versioning](https://github.com/pixel-journey/wax-contract-table-migrations-and-versioning) | 3 | Versioned singletons and bounded-CPU paginated `v1 -> v2` multi-index table migrations without breaking live binary rows. |
| [wax-contract-security-antipatterns](https://github.com/pixel-journey/wax-contract-security-antipatterns) | 3 | Side-by-side fenced vulnerable (do not deploy) vs fixed C++ contracts covering 5 classic Antelope security anti-patterns. |

---

## Related developer guides

- [📜 What contracts are](contracts.md)
- [🧰 Toolchain and CDT](toolchain.md)
- [🧪 Local testing](local-testing.md)
- [🔐 Deploy and permissions](deploy-and-permissions.md)
- [📦 Open-source examples](open-source-examples.md)
