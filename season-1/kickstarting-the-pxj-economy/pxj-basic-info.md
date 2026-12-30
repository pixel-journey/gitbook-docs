{% hint style="info" %}
**Status (checked 30 Dec 2026):** waxonedge.app did not serve the product. See [Ecosystem status](../../ecosystem-status/ecosystem-status.md).
{% endhint %}

# 📘 PXJ Basic Info

Token ticker: $PXJ

* Max supply: 10 billion (10,000,000,000 PXJ)
* Issued supply on 30 Dec 2026: 2.71 billion (2,710,000,000 PXJ)
* Remaining unissued supply: 7.29 billion
* The 6 Jan 2026 issue of 810,000,000 PXJ went equally to `defi.pxj`, `collect.pxj`, `dev.pxj`, `team.pxj`, and `dao.pxj`
* `craft.pxj` is not an annual vault. PxCraft is in development and that account was not on chain on 30 Dec 2026
* Planned 1 Jan 2027 issue: 10% of the remaining 7.29 billion, or 729 million PXJ. This is planned, not issued

By following this model each Season along the way will slowly have a lower allocation of PXJ tokens to be released into the circulation, leading to around a 6.9 Season/year token distribution halving mechanic.

### PXJ Analytic pages:

* Find PXJ on chain:
  * [https://waxblock.io](https://waxblock.io) (search the `pixeljourney` contract and PXJ token)
  * [wax.eosauthority.com](https://wax.eosauthority.com)
  * [Alcor PXJ analytics](https://alcor.exchange/v/wax/analytics/tokens/pxj-pixeljourney)
  * `wax.bloks.io` redirected away from WAX on 30 December 2026.
* PXJ/WAX Alcor Pools stats and analytics:&#x20;

{% embed url="https://alcor.exchange/v/wax/analytics/tokens/pxj-pixeljourney" %}
[https://alcor.exchange/v/wax/analytics/tokens/pxj-pixeljourney](https://alcor.exchange/v/wax/analytics/tokens/pxj-pixeljourney)
{% endembed %}

* WAX On Edge analytics are omitted. `waxonedge.app` did not serve the product on 30 Dec 2026. See [Ecosystem status](../../ecosystem-status/ecosystem-status.md).



### PXJ Swap and LP options:

* Alcor Swap Pool Link:&#x20;

{% embed url="https://alcor.exchange/swap?input=WAX-eosio.token&output=PXJ-pixeljourney" %}
[https://alcor.exchange/swap?input=WAX-eosio.token\&output=PXJ-pixeljourney](https://alcor.exchange/swap?input=WAX-eosio.token\&output=PXJ-pixeljourney)
{% endembed %}

* TacoSwap Swap Pool Link:

{% embed url="https://swap.tacocrypto.io/swap?output=PXJ-pixeljourney&input=WAX-eosio.token" %}
[https://swap.tacocrypto.io/swap?output=PXJ-pixeljourney\&input=WAX-eosio.token](https://swap.tacocrypto.io/swap?output=PXJ-pixeljourney\&input=WAX-eosio.token)
{% endembed %}

* TacoSwap MEALS Pool Link:

{% embed url="https://swap.tacocrypto.io/meal?search=pxj" %}
[https://swap.tacocrypto.io/meal?search=pxj](https://swap.tacocrypto.io/meal?search=pxj)
{% endembed %}

* TacoSwap SALSA Staking Link:

{% embed url="https://swap.tacocrypto.io/salsa?search=pxj" %}
[https://swap.tacocrypto.io/salsa?search=pxj](https://swap.tacocrypto.io/salsa?search=pxj)
{% endembed %}

* Alcor Farm Link:

<figure><img src="../../.gitbook/assets/image (165).png"  alt="Illustration from the Pixel Journey docs"><figcaption></figcaption></figure>

{% embed url="https://alcor.exchange/v/wax/swap/farms" %}
[https://alcor.exchange/v/wax/swap/farms](https://alcor.exchange/v/wax/swap/farms)
{% endembed %}

{% hint style="info" %}
* Manage Alcor LP position from [https://alcor.exchange/v/wax/swap/positions](https://alcor.exchange/v/wax/swap/positions)
* **When opening a PXJ/WAX position make sure to pick Fee type: 1% (the other pools are not yet setup)**
* Stake the LP position on [https://alcor.exchange/v/wax/swap/farms](https://alcor.exchange/v/wax/swap/farms) if the farm requires it. Confirm the live farm before you add liquidity.
{% endhint %}





### Pixel Journey NB Drops page:

* NeftyBlocks Drops (historical links; the NeftyBlocks website did not serve a usable page on 30 December 2026):&#x20;

{% embed url="https://neftyblocks.com/collection/pixeljourney/drops" %}
[https://neftyblocks.com/collection/pixeljourney/drops](https://neftyblocks.com/collection/pixeljourney/drops/204580)
{% endembed %}



### PXJ-Token Blends/Redemption pages:

* Neftyblocks - Blend redemption page with a 2000 - 100000 PXJ blend outcome chance:

{% embed url="https://neftyblocks.com/collection/pixeljourney/blends/blend.nefty/33064" %}
[https://neftyblocks.com/collection/pixeljourney/blends/blend.nefty/33064](https://neftyblocks.com/collection/pixeljourney/blends/blend.nefty/33064)
{% endembed %}

* WaxDAO redemption page (historical; waxdao.io returned HTTP 403 on 30 December 2026) — with a flat 8000 PXJ claim, not further expanded on once mints run out:

{% embed url="https://waxdao.io/blends/1714" %}
[https://waxdao.io/blends/1714](https://waxdao.io/blends/1714)
{% endembed %}

* WaxDAO 5x token multi blend page - select 5 at once, get 5x8k = 40k PXJ as a fixed reward outcome, not further expanded on once mints run out:

{% embed url="https://waxdao.io/blends/1710" %}
[ https://waxdao.io/blends/1710](https://waxdao.io/blends/1710)
{% endembed %}

{% hint style="warning" %}
When using these WaxDAO Blends then **make sure** to only select either 1x PXJ Token Coin to blend when using the single token blend option, or 5 tokens if using the 5x token blend.&#x20;

If you select more or less NFTs than the blend expects/matches, then it will give you an error.
{% endhint %}

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [px-token-balance-ledger](https://github.com/pixel-journey/px-token-balance-ledger) — Learning demo. eosio.token-style open, issue, transfer, retire, and close. PXJ is taught at precision 8. No wasm.
- [px-token-ft-decimal-supply-simulator](https://github.com/pixel-journey/px-token-ft-decimal-supply-simulator) — Learning demo. Precision 0 to 18 issue and retire bounds against MAX_AMOUNT. Pure TypeScript.
- [px-token-dust-truncation-visualizer](https://github.com/pixel-journey/px-token-dust-truncation-visualizer) — Learning demo. A positive amount can still floor to zero. Not a live tax claim.
- [wax-market-cap-bubble](https://github.com/pixel-journey/wax-market-cap-bubble) — Learning demo. Supply times price, divided by 10^decimals, with the remainder kept. Not a live market cap.

More public labs are listed on [Open-source examples](../../developers/open-source-examples.md).
