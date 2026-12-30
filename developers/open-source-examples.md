# 📦 Open-source examples

Public repositories in the [pixel-journey](https://github.com/pixel-journey) organization.

On 30 December 2026 the GitHub API reported **137 public repositories** (`GET /orgs/pixel-journey`, `public_repos`). Private repositories are omitted here.

Most `wax-*` and `px-*` repositories are educational labs or demos. A description that says a lab does not broadcast, compile, or deploy means it is not a production tool. Read the repository README before you copy anything.

Pixel Journey products such as PxMarket, PxWallet, and PxSwap are in development. These repositories are examples, not those products.

## Docs, site, and org

- [.github](https://github.com/pixel-journey/.github) — Organization profile files
- [discussions](https://github.com/pixel-journey/discussions) — Pixel Journey Community Discussions Hub — Blueprint ideas, WAX dev Q&A, on-chain entropy, generative art, security patterns, Px ecosystem updates, and collaborative exploration.
- [gitbook-docs](https://github.com/pixel-journey/gitbook-docs) — GitHub Sync of the Pixel Journey Gitbook Docs
- [pixel-journey-marketing](https://github.com/pixel-journey/pixel-journey-marketing) — GitOps Content Engine + Internal Px Content Studio for the entire Pixel Journey ecosystem. Standards, reusable post libraries, LLM prompts, daily suggestion automation, and the beautiful retro internal Px Content Studio (demo/). Follows the same educational, zero-cost, hand-off-ready quality bar as all our PxJourney. Demo or learning example.
- [pixel-journey-marketing-clips](https://github.com/pixel-journey/pixel-journey-marketing-clips) — Pixel Journey Marketing Clips Repository — Structured concepts, AI prompts, moodboards, and multi-format generated promo/meme videos for Px ecosystem campaigns (PxWallet, Hot or Not, Pixals, community). Aligned with Px Standards for educational, high-quality, retro-pixel visual storytelling. Demo or learning example.
- [pixel-journey.github.io](https://github.com/pixel-journey/pixel-journey.github.io) — No GitHub description was set. Open the repository README before relying on it.

## Standards, templates, and CI

- [pixel-journey-standards](https://github.com/pixel-journey/pixel-journey-standards) — Central repository for engineering standards, templates, and best practices following Px design and eng-practices
- [pixel-journey-templates](https://github.com/pixel-journey/pixel-journey-templates) — Repository templates and standards for Pixel-Journey projects following Google engineering practices
- [px-ci-cdt-deterministic-compiler](https://github.com/pixel-journey/px-ci-cdt-deterministic-compiler) — Educational CDT workflow. Two image pins, zero recorded compiles. Not a verified wasm. Not the production compiler. Demo or learning example.
- [px-invariant-kit](https://github.com/pixel-journey/px-invariant-kit) — Public course of shared Antelope gates and three composition flows. String auth only. Not wasm. PXJ precision is 8.

## WharfKit, sessions, and wallets

- [px-antelope-mpc-threshold-vault](https://github.com/pixel-journey/px-antelope-mpc-threshold-vault) — Educational Antelope MPC course for agentic payments. WharfKit 4.0.2 recovers the vectors. Network map includes mainnets. No threshold signing. No broadcast. Unaudited. Demo or learning example.
- [wax-hardware-wallet-integration-patterns](https://github.com/pixel-journey/wax-hardware-wallet-integration-patterns) — Educational hardware readiness checklist. Seed-in-browser is high. Does not talk to a device. Never paste a seed. Demo or learning example.
- [wax-wharfkit-session-keys-and-linked-permissions](https://github.com/pixel-journey/wax-wharfkit-session-keys-and-linked-permissions) — Educational custom permission plus linkauth plans. Demo name pxfarm.game fits the 12-character rule. Unsigned until a wallet confirms. Demo or learning example.

## Contracts, CDT, staking, and treasury

- [px-antelope-contract-template](https://github.com/pixel-journey/px-antelope-contract-template) — Educational Antelope contract scaffold. npm test locks ping, notify, and pause. C++ is uncompiled. Not deployed. Demo or learning example.
- [px-cpu-eosio-powerup-sponsor-pool](https://github.com/pixel-journey/px-cpu-eosio-powerup-sponsor-pool) — Educational PowerUp sponsor quotas and slippage guard. Does not call PowerUp or broadcast. Demo or learning example.
- [px-memo-action-router](https://github.com/pixel-journey/px-memo-action-router) — Educational transfer-memo grammar for blend, stake, and claim. Tested parse/format. No wasm. Demo or learning example.
- [px-stake-ft-single-sided-vault](https://github.com/pixel-journey/px-stake-ft-single-sided-vault) — Educational single-sided vault: floor mint, ceiling burn. First-depositor donation is shown, not fully defended. No wasm. Demo or learning example.
- [px-treasury-incoming-fee-splitter](https://github.com/pixel-journey/px-treasury-incoming-fee-splitter) — Educational fee split that must sum to 10000 bps, remainder on the last leg. No token transfer. Not deployed. Demo or learning example.
- [px-treasury-linear-cliff-vesting](https://github.com/pixel-journey/px-treasury-linear-cliff-vesting) — Educational cliff-then-linear vesting. Claim is permissionless and still pays the beneficiary. No wasm. Not deployed. Demo or learning example.

## AtomicAssets and NFTs

- [px-aa-mutable-all-primitive-types](https://github.com/pixel-journey/px-aa-mutable-all-primitive-types) — Educational mutable primitive kinds. Kind mismatch is refused. Not a chain write. Demo or learning example.
- [px-aa-mutable-deserialize-core](https://github.com/pixel-journey/px-aa-mutable-deserialize-core) — Educational AtomicAssets ATTRIBUTE_MAP codec. Field ids, skips, and the empty-vector byte. Not a chain call. Demo or learning example.
- [px-aa-mutable-rpg-xp-and-leveling](https://github.com/pixel-journey/px-aa-mutable-rpg-xp-and-leveling) — Educational AtomicAssets RPG XP on a full mutable map. Level must agree with XP. No wasm. Not deployed. Demo or learning example.
- [px-aa-mutable-safe-partial-updater](https://github.com/pixel-journey/px-aa-mutable-safe-partial-updater) — Educational full-map mutable patch. Updating one key keeps every sibling. Not a chain write. Demo or learning example.
- [px-aa-mutable-vector-arrays-crud](https://github.com/pixel-journey/px-aa-mutable-vector-arrays-crud) — Educational vector mutable CRUD. Erase shifts later indexes. Full map kept. Not a chain write. Demo or learning example.
- [px-blend-hybrid-ft-plus-nft](https://github.com/pixel-journey/px-blend-hybrid-ft-plus-nft) — Educational hybrid craft: PXJ at precision 8, burns then sink then mint. Unsent actions. Not deployed. Demo or learning example.
- [px-blend-schema-wildcard-recipes](https://github.com/pixel-journey/px-blend-schema-wildcard-recipes) — Educational blend slots. template_id -1 is schema-scoped. Exact slots match before wildcards. Not deployed. Demo or learning example.
- [px-blend-simple-nft-to-nft](https://github.com/pixel-journey/px-blend-simple-nft-to-nft) — Educational template-exact NFT craft. Multiset match, burn or treasury, unsent actions. Not deployed. Demo or learning example.
- [px-stake-nft-custodial-masterchef](https://github.com/pixel-journey/px-stake-nft-custodial-masterchef) — Educational MasterChef acc-per-share accounting. Weight is not an NFT transfer. Not deployed. v2 holders primitive is not used. Demo or learning example.
- [px-stake-nft-noncustodial-scanner](https://github.com/pixel-journey/px-stake-nft-noncustodial-scanner) — Educational non-custodial stake scan: claim requires the chain owner; settle clears a stale row. No wasm. Demo or learning example.
- [wax-atomic-collection-config-visualizer](https://github.com/pixel-journey/wax-atomic-collection-config-visualizer) — Educational collection config sketch. No AtomicAssets contract is called. Demo or learning example.
- [wax-atomic-markets-and-trading-interface](https://github.com/pixel-journey/wax-atomic-markets-and-trading-interface) — Educational market listing and offer sketch. Numbers are arguments. No AtomicMarket contract is called. Demo or learning example.
- [wax-atomic-template-and-schema-explorer](https://github.com/pixel-journey/wax-atomic-template-and-schema-explorer) — Educational template and schema field sketch. No AtomicAssets contract is called. Demo or learning example.
- [wax-atomicassets-v2-action-previews](https://github.com/pixel-journey/wax-atomicassets-v2-action-previews) — Pure previews of AtomicAssets v2 author swap, RAM payer, and createoffer, contrasted with AtomicMarket createbuyo. Not compiled. Not broadcast.
- [wax-audio-nft-playlist-remixer](https://github.com/pixel-journey/wax-audio-nft-playlist-remixer) — Educational playlist sum. Equal to the cap is allowed. A repeated id is refused. Nothing is played. Demo or learning example.
- [wax-blend-economy-simulator](https://github.com/pixel-journey/wax-blend-economy-simulator) — Educational blend cost and probability sketch. Numbers are arguments. No blend contract is called. Demo or learning example.
- [wax-immersive-3d-nft-explorer](https://github.com/pixel-journey/wax-immersive-3d-nft-explorer) — Educational CSS ring. Four cards at 0, 90, 180, and 270 degrees, depth 260. No WebGL and no DOM. Demo or learning example.
- [wax-nft-backed-token-unlock-visualizer](https://github.com/pixel-journey/wax-nft-backed-token-unlock-visualizer) — Educational unlock schedule sketch. AtomicAssets v2 does not back assets with tokens. Nothing is unlocked on chain. Demo or learning example.
- [wax-nft-wash-trading-pattern-flag](https://github.com/pixel-journey/wax-nft-wash-trading-pattern-flag) — Educational wash-trading flags from holder and flip counts. No market is scanned. Demo or learning example.
- [wax-progressive-nft-metadata-hydration-grid](https://github.com/pixel-journey/wax-progressive-nft-metadata-hydration-grid) — Educational blank-field check. Whitespace is missing. Nothing is fetched. Demo or learning example.
- [wax-video-nft-streaming-buffer-optimizer](https://github.com/pixel-journey/wax-video-nft-streaming-buffer-optimizer) — Educational whole seconds of buffer. Equal to the floor is not stalled. Not a player. Demo or learning example.

## Tokens, DEX, Alcor, and LP

- [alcor-ui](https://github.com/pixel-journey/alcor-ui) — Alcor Exchange | First self-listing onchain DEX for eosio tokens;
- [px-alcor-bridge-memo-and-credit-rules](https://github.com/pixel-journey/px-alcor-bridge-memo-and-credit-rules) — Educational Alcor Bridge memo shapes, deposit-address credit rules, and wrap.alcor vs legacy USDT. Pure TypeScript. Not a live bridge client. Demo or learning example.
- [px-token-balance-ledger](https://github.com/pixel-journey/px-token-balance-ledger) — Educational eosio.token-style open/issue/transfer/retire/close ledger. Conservation tested. No wasm. Demo or learning example.
- [px-token-dex-differentiated-tax](https://github.com/pixel-journey/px-token-dex-differentiated-tax) — Educational DEX tax: listed pools receive the exact amount; wallet transfers shrink. No live DEX. No wasm. Demo or learning example.
- [px-token-dust-truncation-visualizer](https://github.com/pixel-journey/px-token-dust-truncation-visualizer) — Educational floor dust: a positive amount can still pay zero. Not a live tax claim. Demo or learning example.
- [px-token-ft-decimal-supply-simulator](https://github.com/pixel-journey/px-token-ft-decimal-supply-simulator) — Educational precision 0-18 issue and retire bounds against MAX_AMOUNT. Pure TypeScript. Demo or learning example.
- [px-token-pausable-emergency-guard](https://github.com/pixel-journey/px-token-pausable-emergency-guard) — Educational pausable token guard with an msig-friendly unpause. No single-key deadlock in the model. No wasm. Demo or learning example.
- [px-token-transfer-tax-burn-treasury](https://github.com/pixel-journey/px-token-transfer-tax-burn-treasury) — Educational transfer tax split between burn and treasury, with supply conservation. No wasm. Not deployed. Demo or learning example.
- [wax-alcor-orderbook-depth-radar](https://github.com/pixel-journey/wax-alcor-orderbook-depth-radar) — Educational size below a mid and size above it. Mid size is left out of the imbalance. Not an Alcor v2 or v3 depth snapshot. Demo or learning example.
- [wax-alcor-pool-migration-tracker](https://github.com/pixel-journey/wax-alcor-pool-migration-tracker) — Educational moved-share in basis points. Does not read an Alcor v2 or v3 pool or fee tier. Demo or learning example.
- [wax-alcor-v2-range-efficiency-backtester](https://github.com/pixel-journey/wax-alcor-v2-range-efficiency-backtester) — Educational truncating fee product. 10000 principal, 30 bps, 100 of 400 seconds is 7 tokens. Not an Alcor v2 or v3 HTTP backtest. Demo or learning example.
- [wax-alcor-v2-range-optimizer](https://github.com/pixel-journey/wax-alcor-v2-range-optimizer) — Educational price-band width as a reduced fraction. Not an Alcor tick, not a v3 pool, and not a forecast. Demo or learning example.
- [wax-alcor-v2-tick-cross-velocity](https://github.com/pixel-journey/wax-alcor-v2-tick-cross-velocity) — Educational whole steps of a price spacing. 100 to 140 at spacing 50 is 0 ticks and still up. Not an Alcor tick and not a v3 price stream. Demo or learning example.
- [wax-lp-behavioral-profiler](https://github.com/pixel-journey/wax-lp-behavioral-profiler) — Educational move count: empty, steady, or churn. Equal adds and removes are steady. Not an Alcor history parse. Demo or learning example.
- [wax-lp-fee-lifecycle-auditor](https://github.com/pixel-journey/wax-lp-fee-lifecycle-auditor) — Educational labels for the move after a collect. Arguments only. Not a pool auditor. Demo or learning example.
- [wax-lp-impermanent-loss-heat-map](https://github.com/pixel-journey/wax-lp-impermanent-loss-heat-map) — Educational full-range impermanent loss in integer bps. Not concentrated liquidity. No Alcor read. Demo or learning example.
- [wax-lp-predictive-rebalance-advisor](https://github.com/pixel-journey/wax-lp-predictive-rebalance-advisor) — Educational below, inside, or above. Both edges are inside. Not advice to move liquidity. Demo or learning example.
- [wax-market-cap-bubble](https://github.com/pixel-journey/wax-market-cap-bubble) — Educational supply times price over 10^decimals. Remainder is kept. Not a live market cap. Demo or learning example.
- [wax-rwa-fractional-floor-index](https://github.com/pixel-journey/wax-rwa-fractional-floor-index) — Educational floor of wholePrice * held / supply. Remainder is kept. Not an RWA index and not a market read. Demo or learning example.
- [wax-token-correlation-coefficient-chart](https://github.com/pixel-journey/wax-token-correlation-coefficient-chart) — Educational count of step directions. Not a correlation coefficient and not a price feed. Demo or learning example.

## RNG and oracles

- [px-orng-auto-wax-stake-manager](https://github.com/pixel-journey/px-orng-auto-wax-stake-manager) — Educational self-stake plan for free RNG credits. Does not stake WAX and does not call orng.wax. Demo or learning example.
- [px-orng-byte-slicer-multi-roll](https://github.com/pixel-journey/px-orng-byte-slicer-multi-roll) — Educational slice of one checksum256 into independent rolls, with rejection sampling. Entropy is an argument. Demo or learning example.
- [px-orng-coinflip-escrow](https://github.com/pixel-journey/px-orng-coinflip-escrow) — Educational coinflip escrow and rejection sampling. Entropy is an argument. No broadcast. Demo or learning example.
- [px-orng-credit-bucket-monitor](https://github.com/pixel-journey/px-orng-credit-bucket-monitor) — Educational read of an ORNG v3 credit bucket before a wager. No live oracle call. Demo or learning example.
- [px-orng-dice-multi-tier-payout](https://github.com/pixel-journey/px-orng-dice-multi-tier-payout) — Educational multi-tier dice payout book. Oracle auth is not checked here. No broadcast. Demo or learning example.
- [px-orng-dual-callback-idempotent](https://github.com/pixel-journey/px-orng-dual-callback-idempotent) — Educational dual ORNG callback paths that resolve a job once. String caller is not require_auth. No broadcast. Demo or learning example.
- [px-orng-fisher-yates-deck-shuffler](https://github.com/pixel-journey/px-orng-fisher-yates-deck-shuffler) — Educational Fisher-Yates from chained sha256 sub-seeds. Node sha256, not an Antelope intrinsic. No escrow. Demo or learning example.
- [px-orng-legacy-receiverand-adapter](https://github.com/pixel-journey/px-orng-legacy-receiverand-adapter) — Educational legacy receiverand gate: caller must be orng.wax. String compare only. No broadcast. Demo or learning example.
- [px-orng-pay-per-use-topup-vault](https://github.com/pixel-journey/px-orng-pay-per-use-topup-vault) — Educational pay-per-call top-up plan when free RNG credits are exhausted. No WAX transfer. Demo or learning example.
- [px-orng-roulette-wheel-escrow](https://github.com/pixel-journey/px-orng-roulette-wheel-escrow) — Educational roulette bank, escrow, and reserved books. Entropy is a hex argument. No orng.wax broadcast. Demo or learning example.
- [px-orng-v3-randnotify-starter](https://github.com/pixel-journey/px-orng-v3-randnotify-starter) — Educational ORNG job table. Unsigned requestrand shape. Does not call orng.wax. Official: worldwide-asset-exchange/wax-orng. Demo or learning example.
- [px-orng-weighted-loot-table-cdf](https://github.com/pixel-journey/px-orng-weighted-loot-table-cdf) — Educational weighted loot table walked like lower_bound. Entropy is a hex argument. No orng.wax broadcast. Demo or learning example.
- [px-rng-crosschain-evm-vrf-bridge](https://github.com/pixel-journey/px-rng-crosschain-evm-vrf-bridge) — Educational orng.wax versus Chainlink VRF request plan. Unsent bodies only. Not a bridge. Demo or learning example.
- [px-rng-crosschain-solana-pyth](https://github.com/pixel-journey/px-rng-crosschain-solana-pyth) — Educational unsent Pyth Entropy and Switchboard bodies, plus a post-bet time gate. Not a live Solana client. Demo or learning example.
- [px-rng-fallback-commit-reveal](https://github.com/pixel-journey/px-rng-fallback-commit-reveal) — Educational two-party commit-reveal. Teaching sha256. No chain broadcast. Demo or learning example.
- [px-rng-fallback-drand-bls-verifier](https://github.com/pixel-journey/px-rng-fallback-drand-bls-verifier) — Educational post-bet drand time gate. Digest check is a stand-in, not live BLS. Demo or learning example.
- [px-rng-fallback-future-block-tapos](https://github.com/pixel-journey/px-rng-fallback-future-block-tapos) — Educational delayed TAPOS plus memo seed. Not a synchronous RNG. No broadcast. Demo or learning example.
- [px-rng-fallback-multi-oracle-quorum](https://github.com/pixel-journey/px-rng-fallback-multi-oracle-quorum) — Educational M-of-N oracle quorum with strike accounting. Not a live oracle network. Demo or learning example.
- [px-rng-no-loss-prize-pool](https://github.com/pixel-journey/px-rng-no-loss-prize-pool) — Educational no-loss pool: principal stays escrowed, only the yield pot is awarded. No token broadcast. Demo or learning example.
- [px-rng-russian-roulette-elimination](https://github.com/pixel-journey/px-rng-russian-roulette-elimination) — Educational elimination lobby with a grace window, then forfeit. No broadcast. Demo or learning example.

## Analytics and on-chain behaviour

- [wax-behavioral-anomaly-detector](https://github.com/pixel-journey/wax-behavioral-anomaly-detector) — Educational timing score. The scripted demo is 98, the formula cap. The organic demo is 56. A sample of 3 is 25. Demo or learning example.
- [wax-collection-holder-overlap-cluster](https://github.com/pixel-journey/wax-collection-holder-overlap-cluster) — Educational Jaccard on two name lists. alice+bob against bob+carol is 1/3. Nothing is fetched. The Analyze button is Math.random, not this function. Demo or learning example.
- [wax-collection-velocity-scatter-plot](https://github.com/pixel-journey/wax-collection-velocity-scatter-plot) — Educational quadrant. Hold 90 and velocity 3 is diamond_hands. The ten-point demo flags only wash-share. No market is scanned. Demo or learning example.
- [wax-organic-activity-fingerprinter](https://github.com/pixel-journey/wax-organic-activity-fingerprinter) — Educational timing index. The jittered demo is 53 (mixed). Fixed 60s gaps are 5. A sample of 3 is 45. Not identity. Demo or learning example.
- [wax-player-churn-predictor](https://github.com/pixel-journey/wax-player-churn-predictor) — Educational retention-risk score from activity features. Fixed weights only. Not a trained model, and not Hyperion. Demo or learning example.
- [wax-temporal-behavior-heatmap](https://github.com/pixel-journey/wax-temporal-behavior-heatmap) — Educational 7x24 grid. 90 bot actions occupy 67 of 168 cells and raise only a neutral flag. Not a ban. Demo or learning example.
- [wax-wash-trading-deduplicator](https://github.com/pixel-journey/wax-wash-trading-deduplicator) — Educational wash flags on sales you pass. The demo is raw 135.1 and clean 50. It does not scan AtomicMarket. Demo or learning example.
- [wax-wash-trading-volume-deduplicator](https://github.com/pixel-journey/wax-wash-trading-volume-deduplicator) — Educational wash volume without a clock. 100 forward and 40 back is wash 80 and organic 60. No market is scanned. Demo or learning example.

## Accessibility and interface

- [wax-haptic-feedback-simulator](https://github.com/pixel-journey/wax-haptic-feedback-simulator) — Educational pulse timings. Confirm is 40 ms. Fail is three pulses totaling 60 ms. Does not call vibrate. Demo or learning example.
- [wax-localized-language-metadata-dictionary](https://github.com/pixel-journey/wax-localized-language-metadata-dictionary) — Educational locale fallback. A blank French string returns Oak in en. No dictionary is fetched. Demo or learning example.
- [wax-reduced-motion-dashboard](https://github.com/pixel-journey/wax-reduced-motion-dashboard) — Educational motion flag. 12 frames become 1 and 400 ms becomes 0 when reduced is true. The browser is not asked. Demo or learning example.
- [wax-seizure-safe-animations](https://github.com/pixel-journey/wax-seizure-safe-animations) — Educational flash count. Four per second is refused and clamped to 3. Not the pack lab, which collapses excess to 1. Nothing is animated. Demo or learning example.
- [wax-seizure-safe-pack-opening-canvas](https://github.com/pixel-journey/wax-seizure-safe-pack-opening-canvas) — Educational reveal rate. Three per second stays. Four per second becomes one. Not a WCAG audit and nothing is animated. Demo or learning example.

## Other educational WAX and Pixel Journey labs

- [px-game-virtual-balance-ledger](https://github.com/pixel-journey/px-game-virtual-balance-ledger) — Educational points ledger. Earn and spend only. Peer transfer is refused. No wasm. Demo or learning example.
- [wax-account-permission-auditor](https://github.com/pixel-journey/wax-account-permission-auditor) — Educational Antelope permission-structure score and audit. Detects self-active-on-owner and related risks. No updateauth broadcast. Demo or learning example.
- [wax-advanced-drop-mechanics-toolkit](https://github.com/pixel-journey/wax-advanced-drop-mechanics-toolkit) — Educational pity bonus and allowance. Chances can sum past 1. Not atomicdropsx. React simulators are not executed. Demo or learning example.
- [wax-advanced-rwa-provenance-and-authenticity](https://github.com/pixel-journey/wax-advanced-rwa-provenance-and-authenticity) — Educational last-owner check. A list ending in bob matches bob and not alice. History is not walked. Nothing is issued. Demo or learning example.
- [wax-asset-crafting-cost-visualizer](https://github.com/pixel-journey/wax-asset-crafting-cost-visualizer) — Educational equal cost shares. Three parts are 3333 bps and sum to 9999. No craft is sent. Demo or learning example.
- [wax-automated-slippage-tolerance-optimizer](https://github.com/pixel-journey/wax-automated-slippage-tolerance-optimizer) — Educational slippage walk of a fixture book. Ceil, not floor. Not an Alcor quote and not a swap. Demo or learning example.
- [wax-carbon-credit-and-sustainability-oracle](https://github.com/pixel-journey/wax-carbon-credit-and-sustainability-oracle) — Educational kilograms until the next whole unit. 2500 of 1000 needs 500. Not a registry and not an oracle. Demo or learning example.
- [wax-client-side-zk-attestation-interface](https://github.com/pixel-journey/wax-client-side-zk-attestation-interface) — Educational refusal. proof is false. A matching hash is not zero knowledge. Nothing is attested. Demo or learning example.
- [wax-concentrated-liquidity-roi-matrix](https://github.com/pixel-journey/wax-concentrated-liquidity-roi-matrix) — Educational typed fee minus full-range IL. Same integer formula as the IL lab. Not concentrated liquidity. Demo or learning example.
- [wax-cross-pool-arbitrage-fatigue-meter](https://github.com/pixel-journey/wax-cross-pool-arbitrage-fatigue-meter) — Educational 20-second gap. Exact boundary is ready. Not an arbitrage decision. Demo or learning example.
- [wax-defi-protocol-health-dashboard](https://github.com/pixel-journey/wax-defi-protocol-health-dashboard) — Educational labels from TVL, volume, and LP count. Two LPs is few-lps. Zero TVL with volume is volume-without-tvl. No pool is read. Demo or learning example.
- [wax-defi-retention-metric-suite](https://github.com/pixel-journey/wax-defi-retention-metric-suite) — Educational return count. 7 of 10 is 7000 bps. One of three is 3333. No pool is read. Demo or learning example.
- [wax-drops-and-pack-opening-experience](https://github.com/pixel-journey/wax-drops-and-pack-opening-experience) — Educational pack-open probability and reveal sketch. No drop contract is called. Demo or learning example.
- [wax-escrowed-merch-custody-timeline](https://github.com/pixel-journey/wax-escrowed-merch-custody-timeline) — Educational merch steps. Cancel only from paid. A transfer does not prove any step. Demo or learning example.
- [wax-fifo-cost-basis-calculator](https://github.com/pixel-journey/wax-fifo-cost-basis-calculator) — Educational FIFO lot matching. Not tax advice. Hyperion is not parsed. Sells do not match backward. Demo or learning example.
- [wax-generative-art-seed-canvas](https://github.com/pixel-journey/wax-generative-art-seed-canvas) — Educational art from a transaction id. The locked seed has hue 128, 8 rings, 13 spokes. No Math.random and no chain read. Demo or learning example.
- [wax-geolocated-drop-claim-map](https://github.com/pixel-journey/wax-geolocated-drop-claim-map) — Educational box in microdegrees. Edges are inside. Does not wrap past 180 and does not read GPS. Demo or learning example.
- [wax-high-frequency-position-monitor](https://github.com/pixel-journey/wax-high-frequency-position-monitor) — Educational quote age. Fresh includes the exact boundary. Nothing is polled. Demo or learning example.
- [wax-impermanent-loss-insurance-pool-tracker](https://github.com/pixel-journey/wax-impermanent-loss-insurance-pool-tracker) — Educational float full-range IL plus a paper policy. Agrees with the integer lab at 1x and 4x only. Not financial advice. Demo or learning example.
- [wax-multi-sig-proposal-builder-and-simulator](https://github.com/pixel-journey/wax-multi-sig-proposal-builder-and-simulator) — Educational eosio.msig shapes. Threshold 10 with one weight of 1 scores 60 (high, not critical). Requests are not broadcast. Demo or learning example.
- [wax-neftyblocks-RAM-sweeper](https://github.com/pixel-journey/wax-neftyblocks-RAM-sweeper) — Pixel Journey NeftyBlocks RAM Sweeper - Simple, educational tool to withdraw RAM balances from NeftyBlocks contracts on WAX blockchain. Demo or learning example.
- [wax-null-action-chat](https://github.com/pixel-journey/wax-null-action-chat) — Educational one-line note for eosio.null::nonce. Does not invent ABI fields and does not broadcast. Demo or learning example.
- [wax-offline-transaction-queue](https://github.com/pixel-journey/wax-offline-transaction-queue) — Educational offline FIFO of action drafts. Five names fill the queue. The sixth is refused. The pure queue never broadcasts. Demo or learning example.
- [wax-on-chain-education-credential-issuer](https://github.com/pixel-journey/wax-on-chain-education-credential-issuer) — Educational course row. alice with intro done may be recorded for wax-101. bob may not. Nothing is minted. Demo or learning example.
- [wax-on-chain-learning-path-visualizer](https://github.com/pixel-journey/wax-on-chain-learning-path-visualizer) — Educational lesson status. intro done makes schema ready and blend locked. Nothing is stored. Demo or learning example.
- [wax-on-chain-narrative-timeline](https://github.com/pixel-journey/wax-on-chain-narrative-timeline) — Educational event gap. 100 then 130 passes a gap of 30. 129 does not. Nothing is stored. Demo or learning example.
- [wax-on-chain-quest-log](https://github.com/pixel-journey/wax-on-chain-quest-log) — Educational quest id list. quest-2 is appended once. A log of 20 cannot accept one more. No quest contract is called. Demo or learning example.
- [wax-on-chain-reputation-attestation-exporter](https://github.com/pixel-journey/wax-on-chain-reputation-attestation-exporter) — Educational typed score. 0 and 100 are kept. 101 is refused. The claim is not signed. Demo or learning example.
- [wax-permission-visualizer-and-editor](https://github.com/pixel-journey/wax-permission-visualizer-and-editor) — Educational permission tree and threshold checks. Tests do not broadcast. Official: docs.wax.io permissions. Demo or learning example.
- [wax-phygital-redemption-milestone-stepper](https://github.com/pixel-journey/wax-phygital-redemption-milestone-stepper) — Educational fixture of six titles. fromChain is false. Not a shipment and not mutable data. Demo or learning example.
- [wax-phygital-wear-and-tear-ledger](https://github.com/pixel-journey/wax-phygital-wear-and-tear-ledger) — Educational durability counter. Clamps at 0 and at max. No oracle and no NFT read. Demo or learning example.
- [wax-pity-system-and-guaranteed-rewards](https://github.com/pixel-journey/wax-pity-system-and-guaranteed-rewards) — Educational pity arithmetic: base rate, soft step, cap, hard force. Pure TypeScript. Not a pack open and not AtomicPacks. Demo or learning example.
- [wax-privacy-preserving-attestation-sharer](https://github.com/pixel-journey/wax-privacy-preserving-attestation-sharer) — Educational field omission. Dropping secret leaves email readable. Not encryption and not a zero-knowledge proof. Demo or learning example.
- [wax-public-endpoint-failover](https://github.com/pixel-journey/wax-public-endpoint-failover) — Educational https failover. Stops at the first origin marked up. Chain id must be WAX mainnet. Requests are not sent. Demo or learning example.
- [wax-ram-cleanup-garbage-collection-assistant](https://github.com/pixel-journey/wax-ram-cleanup-garbage-collection-assistant) — Educational byte estimate. A name costs 8 plus the value you pass. Not a table scan and not a RAM buy. Demo or learning example.
- [wax-real-time-royalty-accrual-pie](https://github.com/pixel-journey/wax-real-time-royalty-accrual-pie) — Educational royalty floor. One basis point of 100 pays the seller everything. Not a live payout. Demo or learning example.
- [wax-rwa-certificate-authenticity-verifier](https://github.com/pixel-journey/wax-rwa-certificate-authenticity-verifier) — Educational certificate field check. No signature is verified and nothing is issued. Demo or learning example.
- [wax-rwa-provenance-genealogy-tree](https://github.com/pixel-journey/wax-rwa-provenance-genealogy-tree) — Educational provenance chain sketch. No certificate is issued and nothing is stored on chain. Demo or learning example.
- [wax-safe-key-rotation-assistant](https://github.com/pixel-journey/wax-safe-key-rotation-assistant) — Educational key-rotation planner. Empty owner keys are danger. Does not broadcast updateauth. Never paste a private key. Demo or learning example.
- [wax-social-recovery-and-key-backup-tools](https://github.com/pixel-journey/wax-social-recovery-and-key-backup-tools) — Educational social recovery: weighted helpers, not shared seeds. Threshold 1 is high risk. No updateauth broadcast. Demo or learning example.
- [wax-v2-concentrated-range-efficiency-plot](https://github.com/pixel-journey/wax-v2-concentrated-range-efficiency-plot) — Educational floor of seconds inside a window. 1 of 3 seconds is 3333 bps. Not range efficiency. Demo or learning example.
- [wax-verifiable-credential-patterns](https://github.com/pixel-journey/wax-verifiable-credential-patterns) — Educational salted-hash disclosure. SHA-256 of the empty string is the standard vector. signature is always not-checked. Not a W3C credential. Demo or learning example.
- [wax-yield-farming-opportunity-aggregator](https://github.com/pixel-journey/wax-yield-farming-opportunity-aggregator) — Educational compare of two typed rates. Not a farm, not an APR, and not a forecast. Demo or learning example.

## Other public repositories

- [Article-Drafts](https://github.com/pixel-journey/Article-Drafts) — Repository for drafting, planning, and preparing articles, social media content, and promotional materials for the Pixel Journey project. Each folder represents an article with multi-format assets including full drafts, social posts, fun facts, recurring content ideas, and more.
