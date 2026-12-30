# 📦 Open-source examples

Public repositories in the [pixel-journey](https://github.com/pixel-journey) organization.

On 30 December 2026 the GitHub API reported **137 public repositories** (`GET /orgs/pixel-journey`, `public_repos`). Private repositories are omitted here.

Each line below was written from that repository's README. Most `wax-*` and `px-*` repositories are learning demos. A learning demo is not a production tool, and it is not audited unless the line says otherwise.

Pixel Journey is a community project. PxMarket, PxWallet, and PxSwap are in development. These repositories are examples, not those products.

## Docs, site, and org

- [.github](https://github.com/pixel-journey/.github) — Organization profile, issue templates, security policy, and shared workflows. Not a contract.
- [Article-Drafts](https://github.com/pixel-journey/Article-Drafts) — Working drafts for Pixel Journey articles and social posts. Not a deployed app.
- [discussions](https://github.com/pixel-journey/discussions) — Written map of Pixel Journey lab discussion topics. The README says it is not a milestone tracker.
- [gitbook-docs](https://github.com/pixel-journey/gitbook-docs) — Source for these documentation pages. Published from main.
- [pixel-journey-marketing](https://github.com/pixel-journey/pixel-journey-marketing) — Content-engine workflows and post-suggestion automation. The README describes an internal studio, not a public product.
- [pixel-journey-marketing-clips](https://github.com/pixel-journey/pixel-journey-marketing-clips) — Promo-video concepts and prompts. The README says it is bootstrapped and ready for concept population, not a finished campaign library.
- [pixel-journey.github.io](https://github.com/pixel-journey/pixel-journey.github.io) — Source for the public gateway at pixeljourney.xyz. A website repository, not a smart contract.

## WAX resources

- [px-cpu-eosio-powerup-sponsor-pool](https://github.com/pixel-journey/px-cpu-eosio-powerup-sponsor-pool) — Learning demo. Sponsor checks before a pool would pay powerup, plus how to read CPU, NET, and RAM from a get_account snapshot. Does not call PowerUp.
- [wax-public-endpoint-failover](https://github.com/pixel-journey/wax-public-endpoint-failover) — Learning demo. Walk at most five https origins and stop at the first marked up. Requests are not sent.
- [wax-ram-cleanup-garbage-collection-assistant](https://github.com/pixel-journey/wax-ram-cleanup-garbage-collection-assistant) — Learning demo. Byte estimate and unsigned RAM buy or sell plan. No table is scanned.

## Wallets, sessions, and permissions

- [px-antelope-mpc-threshold-vault](https://github.com/pixel-journey/px-antelope-mpc-threshold-vault) — Unaudited learning demo. Agent permissions, caps, and a simulate step. No threshold signing and no broadcast. Mainnet push stays off in the README.
- [wax-account-permission-auditor](https://github.com/pixel-journey/wax-account-permission-auditor) — Learning demo. Flags risky permission trees, such as owner controlled by the same account's active. Scores are not chain enforcement.
- [wax-hardware-wallet-integration-patterns](https://github.com/pixel-journey/wax-hardware-wallet-integration-patterns) — Learning demo. Five readiness checks, including keeping the seed off the page. Not a Ledger driver.
- [wax-offline-transaction-queue](https://github.com/pixel-journey/wax-offline-transaction-queue) — Learning demo. Client-side FIFO of action drafts. Plan offline, confirm later. The queue does not broadcast.
- [wax-permission-visualizer-and-editor](https://github.com/pixel-journey/wax-permission-visualizer-and-editor) — Learning demo. Permission tree checks, including refusing linkauth of eosio::updateauth. Tests do not broadcast.
- [wax-safe-key-rotation-assistant](https://github.com/pixel-journey/wax-safe-key-rotation-assistant) — Learning demo. Add the new key, verify, then drop the old key. Does not broadcast updateauth.
- [wax-social-recovery-and-key-backup-tools](https://github.com/pixel-journey/wax-social-recovery-and-key-backup-tools) — Learning demo. Social recovery is a threshold, not a shared seed. Threshold 1 is not recovery.
- [wax-wharfkit-session-keys-and-linked-permissions](https://github.com/pixel-journey/wax-wharfkit-session-keys-and-linked-permissions) — Learning demo. Limited dApp session keys as a custom permission plus linkauth. WharfKit is used for install. Unsigned until a wallet confirms.

## AtomicAssets

- [px-aa-mutable-all-primitive-types](https://github.com/pixel-journey/px-aa-mutable-all-primitive-types) — Learning demo. Mutable scalar kinds; a kind mismatch is refused. Not a chain write.
- [px-aa-mutable-deserialize-core](https://github.com/pixel-journey/px-aa-mutable-deserialize-core) — Learning demo. AtomicAssets mutable byte layout: field ids, skipped keys, and the empty-vector byte. Not a chain call.
- [px-aa-mutable-rpg-xp-and-leveling](https://github.com/pixel-journey/px-aa-mutable-rpg-xp-and-leveling) — Learning demo. XP, level, and durability update together and keep sibling keys. No wasm. Not deployed.
- [px-aa-mutable-safe-partial-updater](https://github.com/pixel-journey/px-aa-mutable-safe-partial-updater) — Learning demo. setassetdata replaces the whole mutable map, so a one-key update must copy the previous map. Not a chain write.
- [px-aa-mutable-vector-arrays-crud](https://github.com/pixel-journey/px-aa-mutable-vector-arrays-crud) — Learning demo. Push, erase, and clear on vector attributes without wiping siblings. Not a chain write.
- [px-stake-nft-custodial-masterchef](https://github.com/pixel-journey/px-stake-nft-custodial-masterchef) — Learning demo. MasterChef acc-per-share accounting for custodial NFT stake. No wasm. Not deployed.
- [px-stake-nft-noncustodial-scanner](https://github.com/pixel-journey/px-stake-nft-noncustodial-scanner) — Learning demo. Stake pointer without moving the NFT. Claim only if the chain owner still matches. No AtomicAssets RPC.
- [wax-advanced-drop-mechanics-toolkit](https://github.com/pixel-journey/wax-advanced-drop-mechanics-toolkit) — Learning demo. Soft pity, hard pity, and an allowance floor. Not a drop contract. React simulators are not executed.
- [wax-atomic-collection-config-visualizer](https://github.com/pixel-journey/wax-atomic-collection-config-visualizer) — Learning demo. Collection fee, auth lists, and notify lists. Lists longer than 24 are refused. Actions are unsigned.
- [wax-atomic-markets-and-trading-interface](https://github.com/pixel-journey/wax-atomic-markets-and-trading-interface) — Learning demo. Filters fixture sale rows and writes unsigned list, buy, and cancel actions. Nothing is sent.
- [wax-atomic-template-and-schema-explorer](https://github.com/pixel-journey/wax-atomic-template-and-schema-explorer) — Learning demo. Schema, template, and mint rules, including locktemplate and deltemplate. Unsigned bodies.
- [wax-atomicassets-v2-action-previews](https://github.com/pixel-journey/wax-atomicassets-v2-action-previews) — Learning demo. Shape and permission rules for AtomicAssets v2 actions. Not compiled and not broadcast.
- [wax-drops-and-pack-opening-experience](https://github.com/pixel-journey/wax-drops-and-pack-opening-experience) — Learning demo. Drop and pack-open notes, including that a transfer is not a reveal. Not a live drop site.
- [wax-pity-system-and-guaranteed-rewards](https://github.com/pixel-journey/wax-pity-system-and-guaranteed-rewards) — Learning demo. Base rate, soft pity, cap, and hard guarantee. Does not open an Atomic pack.
- [wax-progressive-nft-metadata-hydration-grid](https://github.com/pixel-journey/wax-progressive-nft-metadata-hydration-grid) — Learning demo. Required metadata keys that are absent or blank. Whitespace counts as missing. Nothing is fetched.
- [wax-real-time-royalty-accrual-pie](https://github.com/pixel-journey/wax-real-time-royalty-accrual-pie) — Learning demo. Royalty basis points truncated toward zero. Not a live payout.

## Tokens and treasury

- [px-stake-ft-single-sided-vault](https://github.com/pixel-journey/px-stake-ft-single-sided-vault) — Learning demo. Single-sided vault share math. First-depositor donation is shown and not fully defended. No wasm.
- [px-token-balance-ledger](https://github.com/pixel-journey/px-token-balance-ledger) — Learning demo. eosio.token-style open, issue, transfer, retire, and close. PXJ is taught at precision 8. No wasm.
- [px-token-dex-differentiated-tax](https://github.com/pixel-journey/px-token-dex-differentiated-tax) — Learning demo. Listed DEX accounts receive the exact amount; wallet transfers shrink. No live DEX.
- [px-token-dust-truncation-visualizer](https://github.com/pixel-journey/px-token-dust-truncation-visualizer) — Learning demo. A positive amount can still floor to zero. Not a live tax claim.
- [px-token-ft-decimal-supply-simulator](https://github.com/pixel-journey/px-token-ft-decimal-supply-simulator) — Learning demo. Precision 0 to 18 issue and retire bounds against MAX_AMOUNT. Pure TypeScript.
- [px-token-pausable-emergency-guard](https://github.com/pixel-journey/px-token-pausable-emergency-guard) — Learning demo. Pause transfers; admin or a stored recovery name can unpause. The recovery name is not a live multisig.
- [px-token-transfer-tax-burn-treasury](https://github.com/pixel-journey/px-token-transfer-tax-burn-treasury) — Learning demo. Transfer tax split into burn and treasury so the legs still equal the gross amount. No wasm.
- [px-treasury-incoming-fee-splitter](https://github.com/pixel-journey/px-treasury-incoming-fee-splitter) — Learning demo. Fee legs must sum to 10000 bps. Remainder stays on the last leg. Not deployed.
- [px-treasury-linear-cliff-vesting](https://github.com/pixel-journey/px-treasury-linear-cliff-vesting) — Learning demo. Cliff, then linear unlock. A helper claim still pays the beneficiary. Not deployed.
- [wax-nft-backed-token-unlock-visualizer](https://github.com/pixel-journey/wax-nft-backed-token-unlock-visualizer) — Learning demo. Holder split and cliff schedule. The README says AtomicAssets v2 no longer locks tokens inside an NFT.
- [wax-rwa-fractional-floor-index](https://github.com/pixel-journey/wax-rwa-fractional-floor-index) — Learning demo. floor(wholePrice * held / supply) and the remainder. Not a market read.

## DEX, Alcor, and liquidity

- [alcor-ui](https://github.com/pixel-journey/alcor-ui) — Public fork of alcorexchange/alcor-ui. The README is Alcor's own exchange README and still lists EOS, WAX, Telos, and Proton. Last push on this fork was 2 Apr 2025. Not a Pixel Journey product.
- [wax-alcor-orderbook-depth-radar](https://github.com/pixel-journey/wax-alcor-orderbook-depth-radar) — Learning demo. Splits a fixture book around a mid. Not an Alcor depth snapshot. A mid is not a fill.
- [wax-alcor-pool-migration-tracker](https://github.com/pixel-journey/wax-alcor-pool-migration-tracker) — Learning demo. Moved-share math in basis points. Does not read an Alcor pool.
- [wax-alcor-v2-range-efficiency-backtester](https://github.com/pixel-journey/wax-alcor-v2-range-efficiency-backtester) — Learning demo. Truncating product of principal, fee rate, and time in range. Not a live Alcor backtest.
- [wax-alcor-v2-range-optimizer](https://github.com/pixel-journey/wax-alcor-v2-range-optimizer) — Learning demo. Width that covers a low and a high around an entry. Not an Alcor range. The README says an earlier README described a live feed.
- [wax-alcor-v2-tick-cross-velocity](https://github.com/pixel-journey/wax-alcor-v2-tick-cross-velocity) — Learning demo. Whole price steps at a spacing. Not an Alcor tick and not a velocity.
- [wax-automated-slippage-tolerance-optimizer](https://github.com/pixel-journey/wax-automated-slippage-tolerance-optimizer) — Learning demo. Walks asks you already have. Not an Alcor quote and not a swap.
- [wax-concentrated-liquidity-roi-matrix](https://github.com/pixel-journey/wax-concentrated-liquidity-roi-matrix) — Learning demo. Caller-supplied fees minus full-range impermanent loss. Not concentrated liquidity and not a forecast.
- [wax-cross-pool-arbitrage-fatigue-meter](https://github.com/pixel-journey/wax-cross-pool-arbitrage-fatigue-meter) — Learning demo. A 20-second gap between attempts. Ready does not mean a swap is sent.
- [wax-defi-protocol-health-dashboard](https://github.com/pixel-journey/wax-defi-protocol-health-dashboard) — Learning demo. Labels from TVL, volume, and LP count you pass. No pool is read.
- [wax-high-frequency-position-monitor](https://github.com/pixel-journey/wax-high-frequency-position-monitor) — Learning demo. A quote is fresh at 30 seconds and stale at 31. Nothing is polled.
- [wax-impermanent-loss-insurance-pool-tracker](https://github.com/pixel-journey/wax-impermanent-loss-insurance-pool-tracker) — Learning demo. Full-range hold-versus-pool sketch plus a paper policy. Not Alcor and not financial advice.
- [wax-lp-fee-lifecycle-auditor](https://github.com/pixel-journey/wax-lp-fee-lifecycle-auditor) — Learning demo. Labels the move after a collect as compound, extract, or idle. Does not read a pool.
- [wax-lp-impermanent-loss-heat-map](https://github.com/pixel-journey/wax-lp-impermanent-loss-heat-map) — Learning demo. Full-range impermanent loss in basis points. Not a live heat map.
- [wax-lp-predictive-rebalance-advisor](https://github.com/pixel-journey/wax-lp-predictive-rebalance-advisor) — Learning demo. Below, inside, or above a band. Not advice to move liquidity.
- [wax-market-cap-bubble](https://github.com/pixel-journey/wax-market-cap-bubble) — Learning demo. Supply times price, divided by 10^decimals, with the remainder kept. Not a live market cap.
- [wax-v2-concentrated-range-efficiency-plot](https://github.com/pixel-journey/wax-v2-concentrated-range-efficiency-plot) — Learning demo. Seconds inside a window, as basis points. No pool is read.
- [wax-yield-farming-opportunity-aggregator](https://github.com/pixel-journey/wax-yield-farming-opportunity-aggregator) — Learning demo. Compares two typed rates. The README says the numbers are not yields.

## RNG and oracles

- [px-orng-auto-wax-stake-manager](https://github.com/pixel-journey/px-orng-auto-wax-stake-manager) — Learning demo. Plans an unsent WAX stake toward orng.wax for free RNG credits. Does not stake and does not broadcast.
- [px-orng-byte-slicer-multi-roll](https://github.com/pixel-journey/px-orng-byte-slicer-multi-roll) — Learning demo. Up to 8 uint32 rolls from one checksum, with rejection sampling. Entropy is an argument.
- [px-orng-coinflip-escrow](https://github.com/pixel-journey/px-orng-coinflip-escrow) — Learning demo. Coinflip escrow with a 200 bps edge and once-only settle. No live orng.wax call.
- [px-orng-credit-bucket-monitor](https://github.com/pixel-journey/px-orng-credit-bucket-monitor) — Learning demo. Prefer free ORNG credits, then paid. No live oracle read.
- [px-orng-dice-multi-tier-payout](https://github.com/pixel-journey/px-orng-dice-multi-tier-payout) — Learning demo. Under/over dice with a bank reserve before the bet is accepted. No broadcast.
- [px-orng-dual-callback-idempotent](https://github.com/pixel-journey/px-orng-dual-callback-idempotent) — Learning demo. One resolver for randnotify and receiverand so a second callback does not change the payout.
- [px-orng-fisher-yates-deck-shuffler](https://github.com/pixel-journey/px-orng-fisher-yates-deck-shuffler) — Learning demo. 52-card shuffle from chained sha256 sub-seeds. Not an Antelope intrinsic.
- [px-orng-legacy-receiverand-adapter](https://github.com/pixel-journey/px-orng-legacy-receiverand-adapter) — Learning demo. Legacy receiverand gate: caller must be orng.wax, and a job resolves once. Pure TypeScript.
- [px-orng-pay-per-use-topup-vault](https://github.com/pixel-journey/px-orng-pay-per-use-topup-vault) — Learning demo. Plans unsent 0.01 WAX deposits for paid RNG credits. No WAX transfer.
- [px-orng-roulette-wheel-escrow](https://github.com/pixel-journey/px-orng-roulette-wheel-escrow) — Learning demo. Straight-up roulette books with a 200 bps edge and a bank reserve. No orng.wax broadcast.
- [px-orng-v3-randnotify-starter](https://github.com/pixel-journey/px-orng-v3-randnotify-starter) — Learning demo. Pending ORNG job that resolves once. Does not call orng.wax. Official oracle repo is worldwide-asset-exchange/wax-orng.
- [px-orng-weighted-loot-table-cdf](https://github.com/pixel-journey/px-orng-weighted-loot-table-cdf) — Learning demo. Weighted loot pick with rejection sampling. Entropy is an argument. No broadcast.
- [px-rng-fallback-commit-reveal](https://github.com/pixel-journey/px-rng-fallback-commit-reveal) — Learning demo. Commit-reveal fallback. The README says to prefer orng.wax when it is available. No broadcast.
- [px-rng-fallback-drand-bls-verifier](https://github.com/pixel-journey/px-rng-fallback-drand-bls-verifier) — Learning demo. A beacon is usable only if published after the bet. The digest check is a stand-in, not live BLS.
- [px-rng-fallback-future-block-tapos](https://github.com/pixel-journey/px-rng-fallback-future-block-tapos) — Learning demo. Delayed resolve from a future block id and a memo seed. Not a synchronous RNG.
- [px-rng-fallback-multi-oracle-quorum](https://github.com/pixel-journey/px-rng-fallback-multi-oracle-quorum) — Learning demo. M-of-N oracle reports and strikes. Not a live oracle network and not BLS.
- [px-rng-no-loss-prize-pool](https://github.com/pixel-journey/px-rng-no-loss-prize-pool) — Learning demo. Principal stays withdrawable; only the yield pot is awarded. No token broadcast.
- [px-rng-russian-roulette-elimination](https://github.com/pixel-journey/px-rng-russian-roulette-elimination) — Learning demo. Elimination lobby with a grace window, then forfeit. No broadcast.

## On-chain analytics

- [wax-behavioral-anomaly-detector](https://github.com/pixel-journey/wax-behavioral-anomaly-detector) — Learning demo. Anomaly score rises when action intervals are highly regular. Not a bot verdict and not a ban.
- [wax-collection-holder-overlap-cluster](https://github.com/pixel-journey/wax-collection-holder-overlap-cluster) — Learning demo. Jaccard overlap on account lists you supply. A sample page is not the holder set.
- [wax-collection-velocity-scatter-plot](https://github.com/pixel-journey/wax-collection-velocity-scatter-plot) — Learning demo. Hold days and velocity become a quadrant label. No market is scanned. wash_suspect is not a finding.
- [wax-defi-retention-metric-suite](https://github.com/pixel-journey/wax-defi-retention-metric-suite) — Learning demo. Counts how many accounts came back. Not a health grade. No pool is read.
- [wax-fifo-cost-basis-calculator](https://github.com/pixel-journey/wax-fifo-cost-basis-calculator) — Learning demo. FIFO lot matching on a ledger you supply. Not tax advice. Hyperion parsing is not verified.
- [wax-lp-behavioral-profiler](https://github.com/pixel-journey/wax-lp-behavioral-profiler) — Learning demo. Counts add, remove, and hold moves into empty, steady, or churn. Not an Alcor history parse.
- [wax-nft-wash-trading-pattern-flag](https://github.com/pixel-journey/wax-nft-wash-trading-pattern-flag) — Learning demo. Flags a reversed pair inside a time window. Not a market scan.
- [wax-organic-activity-fingerprinter](https://github.com/pixel-journey/wax-organic-activity-fingerprinter) — Learning demo. Interval variance becomes a 0 to 100 index. Not identity verification.
- [wax-player-churn-predictor](https://github.com/pixel-journey/wax-player-churn-predictor) — Learning demo. Retention-risk score from fixed teaching weights. Not a trained model and not Hyperion.
- [wax-temporal-behavior-heatmap](https://github.com/pixel-journey/wax-temporal-behavior-heatmap) — Learning demo. 7 by 24 activity grid from timestamps. A flag is not a ban.
- [wax-token-correlation-coefficient-chart](https://github.com/pixel-journey/wax-token-correlation-coefficient-chart) — Learning demo. Counts steps that move the same way. The README says this is not a correlation coefficient.
- [wax-wash-trading-deduplicator](https://github.com/pixel-journey/wax-wash-trading-deduplicator) — Learning demo. Soft wash flags on sales you already have. Does not scan AtomicMarket.
- [wax-wash-trading-volume-deduplicator](https://github.com/pixel-journey/wax-wash-trading-volume-deduplicator) — Learning demo. Round-trip volume is separated from organic volume. No market is scanned.

## Accessibility and interface

- [wax-audio-nft-playlist-remixer](https://github.com/pixel-journey/wax-audio-nft-playlist-remixer) — Learning demo. Playlist sum under a cap. A repeated id is refused. Nothing is played.
- [wax-haptic-feedback-simulator](https://github.com/pixel-journey/wax-haptic-feedback-simulator) — Learning demo. Pulse timings for confirm, warn, and fail. Does not call vibrate.
- [wax-immersive-3d-nft-explorer](https://github.com/pixel-journey/wax-immersive-3d-nft-explorer) — Learning demo. CSS 3D NFT layout, with a flat list when reduced motion is preferred.
- [wax-localized-language-metadata-dictionary](https://github.com/pixel-journey/wax-localized-language-metadata-dictionary) — Learning demo. Locale fallback to English when a string is blank. Nothing is fetched.
- [wax-reduced-motion-dashboard](https://github.com/pixel-journey/wax-reduced-motion-dashboard) — Learning demo. A reduced-motion flag collapses frames and turns autoplay off. The browser is not asked.
- [wax-seizure-safe-animations](https://github.com/pixel-journey/wax-seizure-safe-animations) — Learning demo. Flash-rate count inspired by WCAG 2.3.1. Nothing flashes, and it is not a medical safety claim.
- [wax-seizure-safe-pack-opening-canvas](https://github.com/pixel-journey/wax-seizure-safe-pack-opening-canvas) — Learning demo. More than three reveals per second collapses to one pose. Nothing is animated.
- [wax-video-nft-streaming-buffer-optimizer](https://github.com/pixel-journey/wax-video-nft-streaming-buffer-optimizer) — Learning demo. Whole seconds of buffer. Not a media player.

## Contracts, CDT, and CI

- [pixel-journey-standards](https://github.com/pixel-journey/pixel-journey-standards) — Standards codex: entropy levels, dependency denylist, and claim rules. A handbook, not a deployed service.
- [pixel-journey-templates](https://github.com/pixel-journey/pixel-journey-templates) — Build patterns, scaffolds, and AI collaboration templates. The README calls projects production-ready; treat that as a goal, not an audit.
- [px-antelope-contract-template](https://github.com/pixel-journey/px-antelope-contract-template) — Learning demo. Contract scaffold with TypeScript invariants. The README says nothing in the repo is deployed. The title mentions production mirrors; the C++ is not a deployed contract.
- [px-ci-cdt-deterministic-compiler](https://github.com/pixel-journey/px-ci-cdt-deterministic-compiler) — Learning demo, not the production compiler. The verification log records matching ping.wasm and ping.abi hashes from digest-pinned CDT compiles. It does not deploy.
- [px-invariant-kit](https://github.com/pixel-journey/px-invariant-kit) — Learning demo. Shared Antelope gates and composition flows. npm test. Not wasm. Auth checks are string equality, not a live permission.
- [px-memo-action-router](https://github.com/pixel-journey/px-memo-action-router) — Learning demo. Transfer-memo grammar for blend, stake, and claim. A memo is never authorization. Does not broadcast.

## Pixals, crafting, and PXJ

- [px-blend-hybrid-ft-plus-nft](https://github.com/pixel-journey/px-blend-hybrid-ft-plus-nft) — Learning demo. Hybrid craft using PXJ at precision 8 plus NFT ingredients from chain rows. Unsent actions. Not deployed.
- [px-blend-schema-wildcard-recipes](https://github.com/pixel-journey/px-blend-schema-wildcard-recipes) — Learning demo. Exact blend slots match before schema wildcards (template_id -1). No mint or burn.
- [px-blend-simple-nft-to-nft](https://github.com/pixel-journey/px-blend-simple-nft-to-nft) — Learning demo. Template-exact NFT craft. Ownership comes from chain rows. Unsent actions. Not deployed.
- [wax-asset-crafting-cost-visualizer](https://github.com/pixel-journey/wax-asset-crafting-cost-visualizer) — Learning demo. Three equal costs are 3333 bps each and sum to 9999. No craft is sent.
- [wax-blend-economy-simulator](https://github.com/pixel-journey/wax-blend-economy-simulator) — Learning demo. Net-margin sketch from numbers you pass. Does not call a blend contract or price an NFT.

## Governance

- [wax-multi-sig-proposal-builder-and-simulator](https://github.com/pixel-journey/wax-multi-sig-proposal-builder-and-simulator) — Learning demo. Separates a permission weight from an eosio.msig proposal. Requests are not broadcast.

## Bridges and other chains

- [px-alcor-bridge-memo-and-credit-rules](https://github.com/pixel-journey/px-alcor-bridge-memo-and-credit-rules) — Learning demo. Alcor Bridge memo shape and credit rules. Pure TypeScript. Not a live bridge client.
- [px-rng-crosschain-evm-vrf-bridge](https://github.com/pixel-journey/px-rng-crosschain-evm-vrf-bridge) — Learning demo. Unsent orng.wax versus Chainlink VRF request plan. Not a bridge.
- [px-rng-crosschain-solana-pyth](https://github.com/pixel-journey/px-rng-crosschain-solana-pyth) — Learning demo. Unsent Pyth Entropy and Switchboard request bodies. Not a live Solana client.

## Abandoned contracts

- [wax-neftyblocks-RAM-sweeper](https://github.com/pixel-journey/wax-neftyblocks-RAM-sweeper) — Recovery documentation, not a new product. Offline page for attempting withdrawals from legacy NeftyBlocks-class contracts. Live table reads and withdraws are marked untested.

## Other learning labs

- [px-game-virtual-balance-ledger](https://github.com/pixel-journey/px-game-virtual-balance-ledger) — Learning demo. Earn and spend points only. Peer transfer is refused. No wasm.
- [wax-advanced-rwa-provenance-and-authenticity](https://github.com/pixel-journey/wax-advanced-rwa-provenance-and-authenticity) — Learning demo. Last-name equality on a list you pass. History is not walked. The README says an earlier README described a live product.
- [wax-carbon-credit-and-sustainability-oracle](https://github.com/pixel-journey/wax-carbon-credit-and-sustainability-oracle) — Learning demo. Kilograms remaining until the next whole credit. The repository name is historical; the code is not an oracle.
- [wax-client-side-zk-attestation-interface](https://github.com/pixel-journey/wax-client-side-zk-attestation-interface) — Learning demo. A matching hash is not zero-knowledge. The repo does not create or verify a proof.
- [wax-escrowed-merch-custody-timeline](https://github.com/pixel-journey/wax-escrowed-merch-custody-timeline) — Learning demo. Paid, shipped, delivered, released. A transfer does not prove any step.
- [wax-generative-art-seed-canvas](https://github.com/pixel-journey/wax-generative-art-seed-canvas) — Learning demo. The same transaction-id seed paints the same scene. No chain read and no mint.
- [wax-geolocated-drop-claim-map](https://github.com/pixel-journey/wax-geolocated-drop-claim-map) — Learning demo. Inside or outside a coordinate box. Does not read GPS or send a claim.
- [wax-null-action-chat](https://github.com/pixel-journey/wax-null-action-chat) — Learning demo. One-line note validator named eosio.null::nonce. Does not invent ABI fields or broadcast.
- [wax-on-chain-education-credential-issuer](https://github.com/pixel-journey/wax-on-chain-education-credential-issuer) — Learning demo. Credit a course only after the required lesson is in the completed list. Nothing is minted.
- [wax-on-chain-learning-path-visualizer](https://github.com/pixel-journey/wax-on-chain-learning-path-visualizer) — Learning demo. Lessons are done, ready, or locked from lists you pass. Nothing is stored.
- [wax-on-chain-narrative-timeline](https://github.com/pixel-journey/wax-on-chain-narrative-timeline) — Learning demo. Minimum gap between events. Nothing is stored on chain.
- [wax-on-chain-quest-log](https://github.com/pixel-journey/wax-on-chain-quest-log) — Learning demo. A quest id is appended once. No quest contract is called.
- [wax-on-chain-reputation-attestation-exporter](https://github.com/pixel-journey/wax-on-chain-reputation-attestation-exporter) — Learning demo. Score from 0 to 100. The object is not signed.
- [wax-phygital-redemption-milestone-stepper](https://github.com/pixel-journey/wax-phygital-redemption-milestone-stepper) — Learning demo. Six fixture milestone titles. fromChain is false. Not a shipment.
- [wax-phygital-wear-and-tear-ledger](https://github.com/pixel-journey/wax-phygital-wear-and-tear-ledger) — Learning demo. Durability counter clamped to a max. Not an oracle and not mutable NFT data.
- [wax-privacy-preserving-attestation-sharer](https://github.com/pixel-journey/wax-privacy-preserving-attestation-sharer) — Learning demo. Omit fields before sharing. Not encryption and not zero-knowledge.
- [wax-rwa-certificate-authenticity-verifier](https://github.com/pixel-journey/wax-rwa-certificate-authenticity-verifier) — Learning demo. The sample scan returns verified false. No camera and no signature check.
- [wax-rwa-provenance-genealogy-tree](https://github.com/pixel-journey/wax-rwa-provenance-genealogy-tree) — Learning demo. Owner list you typed. Not a Hyperion walk.
- [wax-verifiable-credential-patterns](https://github.com/pixel-journey/wax-verifiable-credential-patterns) — Learning demo. Salted-hash disclosure. verify does not check a signature. Not a W3C credential.
