# 🪙 Minting NFTs via AH

Last reviewed: Dec 2026

After the first steps of:

* Creating the collection
* Creating a category/schema
* Creating a NFT-Template

You're now ready to Create your NFTs :scientist:



From the your Creator Collection Page, enter the "Create NFT" category and click on "Create New NFT ( + )".

From here you need to select your desired Category and Template (or choose to create a new template for the asset/series of assets). Once the template is selected, you can choose who should be the Asset Recipient (a Wax wallet), and how many copies should be minted to that wallet from 1-50.

As all the Attribute Details will automatically be filled out/equal between all your Templates, then there's no more needed, and by clicking "Create" the asset is ready to be minted.

<figure><img src="../../../../../.gitbook/assets/image (32).png"  alt="Illustration from the Pixel Journey docs"><figcaption></figcaption></figure>

The assets will appear nearly instantly in your wallet after creation, but it can take up to a few minutes for the mint numbers to appear on them.





{% hint style="info" %}
Each NFT costs/takes up 151 bytes of RAM to create. Depending on how many NFTs are minted/many batches of up to 50 NFTs are minted, a few hundred CPU can also be required, make sure to stack up on both for making sure to have enough to mint.\


Once a NFT is burned, the RAM cost of creation is released back to the minter of the NFT (not to the user who burns it!)
{% endhint %}

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-atomic-template-and-schema-explorer](https://github.com/pixel-journey/wax-atomic-template-and-schema-explorer) — Learning demo. Schema, template, and mint rules, including locktemplate and deltemplate. Unsigned bodies.
- [px-aa-mutable-safe-partial-updater](https://github.com/pixel-journey/px-aa-mutable-safe-partial-updater) — Learning demo. setassetdata replaces the whole mutable map, so a one-key update must copy the previous map. Not a chain write.
- [wax-progressive-nft-metadata-hydration-grid](https://github.com/pixel-journey/wax-progressive-nft-metadata-hydration-grid) — Learning demo. Required metadata keys that are absent or blank. Whitespace counts as missing. Nothing is fetched.

More public labs are listed on [Open-source examples](../../../../../developers/open-source-examples.md).
