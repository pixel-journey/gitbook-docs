# 📦 Managing wallet resources on My Cloud Wallet

Last reviewed: Dec 2026

WAX uses CPU, NET, and RAM. That is a resource model, not gas. CPU is execution time. NET is bandwidth. RAM is storage you buy and can sell. PowerUp rents CPU and NET. It does not buy RAM.

Source: [PowerUp and Resources](https://docs.wax.io/learn/getting-started/powerup-and-resources).

In My Cloud Wallet, open the resources or staking tools and check the account before you send an NFT or sign a busy dApp. Exact button labels can change; if a control is missing, use [waxblock.io](https://waxblock.io) for the same account.

Do not treat old “100–300 WAX of CPU” figures as a live quote. RAM price moves. Read the account.

More detail: [WAX 101](../../../education/getting-set-up-on-wax/wax-101.md).

<figure><img src="../../../.gitbook/assets/image (22).png" alt="Cloud Wallet resources icon and balances"><figcaption><p>Older Cloud Wallet resources view.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (23).png" alt="Cloud Wallet resource management modal"><figcaption><p>Network resources management modal.</p></figcaption></figure>

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [px-cpu-eosio-powerup-sponsor-pool](https://github.com/pixel-journey/px-cpu-eosio-powerup-sponsor-pool) — Learning demo. Sponsor checks before a pool would pay powerup, plus how to read CPU, NET, and RAM from a get_account snapshot. Does not call PowerUp.
- [wax-ram-cleanup-garbage-collection-assistant](https://github.com/pixel-journey/wax-ram-cleanup-garbage-collection-assistant) — Learning demo. Byte estimate and unsigned RAM buy or sell plan. No table is scanned.
- [wax-public-endpoint-failover](https://github.com/pixel-journey/wax-public-endpoint-failover) — Learning demo. Walk at most five https origins and stop at the first marked up. Requests are not sent.

More public labs are listed on [Open-source examples](../../../developers/open-source-examples.md).
