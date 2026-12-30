# 🧰 AH Creator Tools

Last reviewed: Dec 2026

Find the AH Creator Page here:

{% embed url="https://atomichub.io/creator" %}
[https://atomichub.io/creator](https://atomichub.io/creator)
{% endembed %}

With the AH Creators tools you can:

* Create new collections on the Wax Blockchain
* Configure/edit collection details (such as name, description, royalty fees, logo/banners, and more)
* Create new schemas (categories) within your collections
* Create new templates (NFT series) within your schemas
* Mint new NFTs (either with a template), or as separate assets (without a template they all become 1/1s). The minted NFTs can be received by the owner or a chosen receiving wallet.
* Claim royalty fees
* Lock max supply of templates (if a higher maximum limit had been defined previously)
* Create AH Market Filters (to include the opportunity for filtering assets per select attributes)
* Create a Collectors Page (using the editor)
* Authorize additional Wax accounts to manage your collections (except claiming royalties, which can only be done by the collection owner)

{% hint style="info" %}
Note that on the https://atomichub.io page the Creator Navigation tap isn't there, whereas you can always find it directly in the navigation bar on https://wax.atomichub.io
{% endhint %}

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-atomic-collection-config-visualizer](https://github.com/pixel-journey/wax-atomic-collection-config-visualizer) — Learning demo. Collection fee, auth lists, and notify lists. Lists longer than 24 are refused. Actions are unsigned.
- [wax-atomic-template-and-schema-explorer](https://github.com/pixel-journey/wax-atomic-template-and-schema-explorer) — Learning demo. Schema, template, and mint rules, including locktemplate and deltemplate. Unsigned bodies.
- [wax-progressive-nft-metadata-hydration-grid](https://github.com/pixel-journey/wax-progressive-nft-metadata-hydration-grid) — Learning demo. Required metadata keys that are absent or blank. Whitespace counts as missing. Nothing is fetched.

More public labs are listed on [Open-source examples](../../../../developers/open-source-examples.md).
