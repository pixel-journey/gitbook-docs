---
description: WAX uses CPU, NET, and RAM. It does not use an Ethereum-style gas fee.
---

# ⛽ WAX blockchain resources

Last reviewed: Dec 2026

WAX uses a resource model rather than a gas model. Source: [PowerUp and Resources](https://docs.wax.io/learn/getting-started/powerup-and-resources).

- **CPU** covers processing time for transactions and contract actions.
- **NET** covers bandwidth for transaction data.
- **RAM** is storage for account data and contract state. You buy it. It does not refill.

PowerUp rents CPU and NET. Staking WAX also allocates CPU and NET. Neither one buys RAM.

A transaction can still fail if the account cannot cover the resources it uses.

Canonical explanation: [WAX 101](../../../education/getting-set-up-on-wax/wax-101.md).

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [px-cpu-eosio-powerup-sponsor-pool](https://github.com/pixel-journey/px-cpu-eosio-powerup-sponsor-pool) — Learning demo. Sponsor checks before a pool would pay powerup, plus how to read CPU, NET, and RAM from a get_account snapshot. Does not call PowerUp.
- [wax-ram-cleanup-garbage-collection-assistant](https://github.com/pixel-journey/wax-ram-cleanup-garbage-collection-assistant) — Learning demo. Byte estimate and unsigned RAM buy or sell plan. No table is scanned.
- [wax-public-endpoint-failover](https://github.com/pixel-journey/wax-public-endpoint-failover) — Learning demo. Walk at most five https origins and stop at the first marked up. Requests are not sent.

More public labs are listed on [Open-source examples](../../../developers/open-source-examples.md).
