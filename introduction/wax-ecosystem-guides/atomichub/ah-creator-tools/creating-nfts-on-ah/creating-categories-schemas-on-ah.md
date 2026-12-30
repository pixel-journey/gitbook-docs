---
description: >-
  Categories (sometimes known as Schemas) can be useful for categorizing your
  projects assets
---

# 📐 Creating Categories(Schemas) on AH

Last reviewed: Dec 2026

Navigate to your collections creator page, and find the "Categories" Tab in the Creator Tools.

From there click the first icon from the left "Create Category ( + )"

<figure><img src="../../../../../.gitbook/assets/image (30).png"  alt="Illustration from the Pixel Journey docs"><figcaption><p>Category/schema creation</p></figcaption></figure>

Here the first thing you need is to name your category. Choosing an easily classifiable Category Name can be a good idea, pick something descriptive of the NFTs/templates of NFTs you're intending to create within the Category.



Categories come with 3 default Attributes:

* name
* img
* video

and from there you have the option to add in any custom Attributes you'd like to add in.

Beware that these are **immutable** attributes, and cannot be edited/changed in Names or Types after the Category has been created.

These attributes will then be default/optional for each of the NFTs created within it, and can be a useful way to allow users to Filter for the desired assets on secondary markets, or to add in special attribute related functionality within their collection.



Attributes of NFTs are **only** defined in their Categories, and will be present on all templates/NFTs created within it.

A category is required for creating a NFT  Template, which we look into on the next page here.

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-atomic-template-and-schema-explorer](https://github.com/pixel-journey/wax-atomic-template-and-schema-explorer) — Learning demo. Schema, template, and mint rules, including locktemplate and deltemplate. Unsigned bodies.
- [px-aa-mutable-deserialize-core](https://github.com/pixel-journey/px-aa-mutable-deserialize-core) — Learning demo. AtomicAssets mutable byte layout: field ids, skipped keys, and the empty-vector byte. Not a chain call.
- [px-aa-mutable-all-primitive-types](https://github.com/pixel-journey/px-aa-mutable-all-primitive-types) — Learning demo. Mutable scalar kinds; a kind mismatch is refused. Not a chain write.

More public labs are listed on [Open-source examples](../../../../../developers/open-source-examples.md).
