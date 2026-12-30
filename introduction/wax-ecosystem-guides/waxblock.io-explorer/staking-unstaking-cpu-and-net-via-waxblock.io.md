# ⚡ Staking and unstaking CPU and NET on waxblock.io

Last reviewed: Dec 2026

CPU is processing time. NET is bandwidth. Staking WAX allocates both. PowerUp rents them. Neither buys RAM.

1. Open your account on [waxblock.io](https://waxblock.io).
2. Stake WAX to CPU and NET for yourself or another account.
3. Unstake when you want the WAX back. Unstaking has a delay.

If a transaction fails for lack of CPU or NET, stake more or use PowerUp. That failure is a resource limit, not an Ethereum-style gas fee.

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [px-cpu-eosio-powerup-sponsor-pool](https://github.com/pixel-journey/px-cpu-eosio-powerup-sponsor-pool) — Learning demo. Sponsor checks before a pool would pay powerup, plus how to read CPU, NET, and RAM from a get_account snapshot. Does not call PowerUp.
- [px-orng-auto-wax-stake-manager](https://github.com/pixel-journey/px-orng-auto-wax-stake-manager) — Learning demo. Plans an unsent WAX stake toward orng.wax for free RNG credits. Does not stake and does not broadcast.
- [wax-ram-cleanup-garbage-collection-assistant](https://github.com/pixel-journey/wax-ram-cleanup-garbage-collection-assistant) — Learning demo. Byte estimate and unsigned RAM buy or sell plan. No table is scanned.

More public labs are listed on [Open-source examples](../../../developers/open-source-examples.md).
