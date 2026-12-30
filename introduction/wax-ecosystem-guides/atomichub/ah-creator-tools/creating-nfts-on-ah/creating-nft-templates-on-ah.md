# 🧩 Creating NFT-Templates on AH

Last reviewed: Dec 2026

Once you have a Category created for your collection, you can enter the Create Templates interface, and create a Template within the select Category/Schema:

<figure><img src="../../../../../.gitbook/assets/image (31).png"  alt="Illustration from the Pixel Journey docs"><figcaption></figcaption></figure>

When selecting a Max supply in the template, then that maximum becomes impossible to increase further in the future. However, a Max Supply can be **Locked** at any point before its reached as well, at which point it'll be fixed to the number of mints at the time of locking.

When creating the Category we created the Attributes for the NFTs within it, in this step we need to fill out the values of each attribute.

It is possible to skip including attributes from the chosen Category to a specific template within it, or it is possible to return to the previous step and add in more attributes to the Category before the template is created.



{% hint style="warning" %}
Values defined for each Attribute of the template are immutable after signing the creation, so make sure not create templates with typos.&#x20;
{% endhint %}



After selecting the appropriate name, image, the max supply and filling out other template specific attributes, the template is created with a TX. And it's now ready to get minted.

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-atomic-template-and-schema-explorer](https://github.com/pixel-journey/wax-atomic-template-and-schema-explorer) — Learning demo. Schema, template, and mint rules, including locktemplate and deltemplate. Unsigned bodies.
- [px-blend-schema-wildcard-recipes](https://github.com/pixel-journey/px-blend-schema-wildcard-recipes) — Learning demo. Exact blend slots match before schema wildcards (template_id -1). No mint or burn.
- [wax-progressive-nft-metadata-hydration-grid](https://github.com/pixel-journey/wax-progressive-nft-metadata-hydration-grid) — Learning demo. Required metadata keys that are absent or blank. Whitespace counts as missing. Nothing is fetched.

More public labs are listed on [Open-source examples](../../../../../developers/open-source-examples.md).
