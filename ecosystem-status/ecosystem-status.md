# 📋 Ecosystem status

This page is a dated snapshot of WAX projects that these docs cover, or that readers commonly meet. It is not a ranking and not financial advice. Front ends, owners, and contracts can change after the check date.

**Last checked:** 30 December 2026, about 14:38–14:50 UTC.

Status words used here:

- **Active:** the official site loaded, and where a contract is named, recent on-chain actions were found.
- **Ownership changed:** a primary operator source, such as the project's own site or imprint, says control of the product or company changed.
- **Ownership change reported (unconfirmed):** only secondary reports describe a sale or handover, or those reports conflict.
- **Front end down:** the site that readers would open did not serve the product.
- **Contracts still active:** the website failed or changed, and the named contract still processed actions.
- **Unknown:** the check could not confirm the current operator or the live product.
- **Unverified:** a claim could not be confirmed in this check.

If a website is gone and a contract is still live, read [Abandoned dApps: what to do with your assets](abandoned-dapps.md) and [How to check who controls a contract](check-who-controls-a-contract.md) before you sign anything.

X/Twitter pages returned HTTP 403 in this check, so social posts are listed only when another page quoted them, and those quotes stay marked unverified unless a second source was loaded.

## Status table

| Project | Status | What changed | Last checked | Sources |
| --- | --- | --- | --- | --- |
| AtomicHub | Active. Ownership changed | FACINGS INC. operates the site. AtomicHub says FACINGS took ownership from Spielworks Markets in the September 2025 bankruptcy. `atomicmarket` code was updated 29 Dec 2026. | 30 Dec 2026 | [atomichub.io](https://atomichub.io), [imprint](https://atomichub.io/imprint), [2 Sep 2026 post](https://atomichub.io/blog/a-new-era-of-atomic-is-upon-us-introducing-atomicassets-v2-0-0), [waxblock atomicmarket](https://waxblock.io/account/atomicmarket) |
| Alcor | Active | [alcor.exchange](https://alcor.exchange) loaded. `swap.alcor` logged swaps on 30 Dec 2026. `alcordexmain` code was updated 29 Dec 2026. | 30 Dec 2026 | [alcor.exchange](https://alcor.exchange), [waxblock swap.alcor](https://waxblock.io/account/swap.alcor), [waxblock alcordexmain](https://waxblock.io/account/alcordexmain) |
| NeftyBlocks | Ownership change reported (unconfirmed). Front end down. Contracts still active | `neftyblocks.com` returned HTTP 103 and then timed out. `www.neftyblocks.com` returned HTTP 503. `neftyblocksp` processed a `claim` on 30 Dec 2026. `admins.nefty` ran `updateauth` on 9 Nov 2025 and added `sato.nefty`. Secondary reports conflict: Publish0x (25 Oct 2025) names Mokho Media; a Medium guide (23 Jun 2026) says the site was sold to Meta Arena Gaming. | 30 Dec 2026 | Site fetch of [neftyblocks.com](https://neftyblocks.com); [waxblock neftyblocksp](https://waxblock.io/account/neftyblocksp); [waxblock admins.nefty](https://waxblock.io/account/admins.nefty); [Publish0x, 25 Oct 2025](https://www.publish0x.com/zentrixxx/mokho-media-has-acquired-neftyblocks-xzrngmz); [Medium, 23 Jun 2026](https://underpunks.medium.com/how-to-manually-open-neftyblocks-packs-via-wax-blockchain-explorer-97a3c35e3cda) |
| WAX DAO | Front end down. Contracts still active. Ownership unknown | [waxdao.io](https://waxdao.io) returned HTTP 403 from nginx. `farms.waxdao` processed `claim` on 30 Dec 2026. Current operator of the website: unverified. | 30 Dec 2026 | [waxdao.io](https://waxdao.io); [waxblock farms.waxdao](https://waxblock.io/account/farms.waxdao) |
| WAX Fusion | Front end down. Contracts still active | [waxfusion.io](https://waxfusion.io) returned HTTP 403 from nginx. [docs.waxfusion.io](https://docs.waxfusion.io) loaded and says the protocol was developed by the team behind waxdao.io. `dapp.fusion` processed `instaredeem` on 30 Dec 2026. DefiLlama listed TVL of $7,682 on 30 Dec 2026. | 30 Dec 2026 | [waxfusion.io](https://waxfusion.io); [docs.waxfusion.io](https://docs.waxfusion.io); [waxblock dapp.fusion](https://waxblock.io/account/dapp.fusion); [DefiLlama](https://defillama.com/protocol/waxfusion) |
| Wombat wallet | Ownership change reported (unconfirmed). Front end down | `wombat.app` and `app.wombat.app` presented a self-signed TLS certificate. `www.wombat.app` redirected to `survey-twist.com`. Secondary reports conflict: Publish0x (14 Oct 2025) names Mokho Media; PlayToEarn (27 Nov 2025) says Meta Arena had started acquiring Wombat. Completion is unconfirmed. | 30 Dec 2026 | TLS/HTTP check of wombat.app hosts; [PlayToEarn, 27 Nov 2025](https://playtoearn.com/news/meta-arena-to-acquire-wombat-for-web3-gaming-expansion); [Publish0x, 14 Oct 2025](https://www.publish0x.com/zentrixxx/mokho-media-has-acquired-wombat-spielworks-and-playmind-xdqgyxr) |
| Wombat Dungeon Master | Front end down. Ownership change reported (unconfirmed) | `dungeon.wombat.app` redirected to `survey-twist.com`. Same unconfirmed ownership reports as Wombat. | 30 Dec 2026 | HTTP check of [dungeon.wombat.app](https://dungeon.wombat.app); PlayToEarn and Publish0x links above |
| My Cloud Wallet | Active | [www.mycloudwallet.com](https://www.mycloudwallet.com) loaded. Docs describe Google or Apple sign-in, email and password, a passkey, and a 12-word recovery phrase. | 30 Dec 2026 | [www.mycloudwallet.com](https://www.mycloudwallet.com); [create a wallet](https://docs.mycloudwallet.com/guides/create-a-wallet); [wallet security](https://docs.mycloudwallet.com/guides/wallet-security) |
| Anchor | Active | [greymass.com/anchor](https://greymass.com/anchor) redirected to [anchorwallet.io](https://anchorwallet.io). Greymass published Anchor 1.4.0 on 18 Sep 2026. | 30 Dec 2026 | [anchorwallet.io](https://anchorwallet.io); [Anchor 1.4.0 release](https://github.com/greymass/anchor/releases/tag/v1.4.0) |
| TacoSwap | Active on a new domain | `tacoswap.io` returned DNS NXDOMAIN. `tacoswap.com` is a parked Afternic/GoDaddy lander. [swap.tacocrypto.io](https://swap.tacocrypto.io) loaded as Taco Swap. `swap.taco` logged exchanges on 30 Dec 2026. Taco Studios docs list `swap.tacocrypto.io`. | 30 Dec 2026 | DNS check of tacoswap.io; [tacoswap.com](https://tacoswap.com); [swap.tacocrypto.io](https://swap.tacocrypto.io); [Taco Studios useful links](https://whitepaper.tacostudios.io/community/useful-links); [waxblock swap.taco](https://waxblock.io/account/swap.taco) |
| NFTHive | Active | [nfthive.io](https://nfthive.io) loaded and listed collections and drops. `nft.hive` processed `boost` on 30 Dec 2026. `nfthivedrops` had actions on 30 Dec 2026. | 30 Dec 2026 | [nfthive.io](https://nfthive.io); [waxblock nft.hive](https://waxblock.io/account/nft.hive); [waxblock nfthivedrops](https://waxblock.io/account/nfthivedrops) |
| PFPWizard | Front end down on the original domain | `pfpwizard.xyz` failed the TLS handshake. `pfpwizard.com` loaded a page titled PFP Studio, an AI profile-picture generator. Whether that site is the WAX PFPWizard product: unverified. | 30 Dec 2026 | TLS check of [pfpwizard.xyz](https://pfpwizard.xyz); [pfpwizard.com](https://pfpwizard.com) |
| Pepperstake | Original domain parked. Alternate site up. Contracts still active | `pepperstake.com` redirected to a HugeDomains sale page. [pepperstake.online](https://pepperstake.online) returned HTTP 200 with the title Pepper Stake. `pepperstake` processed `withdraw` on 28 Dec 2026. | 30 Dec 2026 | [pepperstake.com](https://pepperstake.com); [pepperstake.online](https://pepperstake.online); [waxblock pepperstake](https://waxblock.io/account/pepperstake) |
| R-WAX | `rwax.io` did not load. `r-wax.io` loaded. Contracts still active | `rwax.io` dropped the HTTPS connection and HTTP returned 403. [r-wax.io](https://r-wax.io) loaded as RWAX and links to NFTHive. `rwax` processed `redeem` on 26 Dec 2026. `rwax` owner and active keys match `nft.hive`. | 30 Dec 2026 | Connection check of [rwax.io](https://rwax.io); [r-wax.io](https://r-wax.io); [waxblock rwax](https://waxblock.io/account/rwax) |
| Uncut | Front end down | DNS for `uncut.network` returned SERVFAIL (lame delegation / name servers refused). | 30 Dec 2026 | DNS check of uncut.network via Cloudflare DNS and Google DNS |
| WAX On Edge | Front end down | HTTPS to `waxonedge.app` failed. HTTP to `www.waxonedge.app` returned an OVHcloud “Site en construction” page. | 30 Dec 2026 | Connection check of [waxonedge.app](https://waxonedge.app) and [www.waxonedge.app](http://www.waxonedge.app) |
| F12Key | Front end down | `f12key.com` has a DNSPod SOA record and no A or AAAA record. HTTPS and HTTP connections failed. | 30 Dec 2026 | DNS check of f12key.com; connection check of [f12key.com](https://f12key.com) |
| Wuffi | Domain repurposed | [wuffi.io](https://wuffi.io) redirected to [giphy.com/wuffi](https://giphy.com/wuffi). | 30 Dec 2026 | [wuffi.io](https://wuffi.io) |
| waxblock.io | Active | [waxblock.io](https://waxblock.io) loaded as the WAX explorer, head block 474,305,616 at check time. | 30 Dec 2026 | [waxblock.io](https://waxblock.io) |
| wax.bloks.io | Redirects away from WAX | [wax.bloks.io](https://wax.bloks.io) redirected to [explorer.xprnetwork.org](https://explorer.xprnetwork.org/). | 30 Dec 2026 | [wax.bloks.io](https://wax.bloks.io) |
| EOS Authority | Active | [wax.eosauthority.com](https://wax.eosauthority.com) returned HTTP 200. | 30 Dec 2026 | [wax.eosauthority.com](https://wax.eosauthority.com) |
| WaxItems | Active | [waxitems.com](https://waxitems.com) returned HTTP 200. | 30 Dec 2026 | [waxitems.com](https://waxitems.com) |
| A-DEX | Active | [a-dex.io](https://a-dex.io) returned HTTP 200. | 30 Dec 2026 | [a-dex.io](https://a-dex.io) |
| wax.fun | Active | [wax.fun](https://wax.fun) returned HTTP 200 with title WAX.FUN. | 30 Dec 2026 | [wax.fun](https://wax.fun) |

## Contract permissions checked on 30 Dec 2026

These rows come from `get_account` on public WAX endpoints (`wax.greymass.com`, `api.waxsweden.org`, `wax.eosusa.io`) and from Hyperion history on `wax.eosrio.io`. Who holds a private key behind a listed public key is **unverified**.

| Contract | Owner permission | Last code update | Recent action seen |
| --- | --- | --- | --- |
| `atomicmarket` | Threshold 2: `admin.wax@owner` and `pink.gg@owner`. `pink.gg` owner is `facings@owner`. Active includes `sudo.facings@active`. | 29 Dec 2026 | `announcesale` on 30 Dec 2026 |
| `atomicassets` | Threshold 4 of `admin.wax`, `alohaeosprod`, `eosiodetroit`, `facings`, `pinkmanager2`, `waxswedenorg` | 10 Sep 2026 | transfers and offers on 30 Dec 2026 |
| `alcordexmain` | One public key | 29 Dec 2026 | `sellreceipt` on 30 Dec 2026 |
| `swap.alcor` | One public key | 27 Dec 2026 | `logswap` on 30 Dec 2026 |
| `neftyblocksd` | `owners.nefty@owner` | 12 Sep 2024 | notified transfers on 30 Dec 2026 |
| `neftyblocksp` | `admins.nefty@owner` | 9 Apr 2024 | `claim` on 30 Dec 2026 |
| `blend.nefty` | `admins.nefty@owner` | 23 Sep 2024 | notified mints and transfers on 30 Dec 2026 |
| `admins.nefty` | Owner threshold 2 of `ac.nefty`, `ja.nefty`, `jp.nefty`. Active threshold 2 of `ja.nefty`, `jp.nefty`, `sato.nefty`. | no contract code | `updateauth` on 9 Nov 2025 |
| `sato.nefty` | One public key. Account created 9 Nov 2025. | no contract code | created 9 Nov 2025 |
| `farms.waxdao` | One public key | 6 Jul 2024 | `claim` on 30 Dec 2026 |
| `dapp.fusion` | Threshold 4: `admin.wax` weight 2, plus `guild.waxdao`, `oig`, `waxhiveguild`, `waxswedenorg` | 23 Feb 2025 | `instaredeem` on 30 Dec 2026 |
| `swap.taco` | One public key | 16 Sep 2025 | `exchangelog` on 30 Dec 2026 |
| `nft.hive` | One public key | 11 Mar 2025 | `boost` on 30 Dec 2026 |
| `nfthivedrops` | Same public key as `nft.hive` owner | 1 Sep 2025 | drop actions on 30 Dec 2026 |
| `pepperstake` | One public key | 27 Apr 2023 | `withdraw` on 28 Dec 2026 |
| `rwax` | Same public key as `nft.hive` owner | 12 Aug 2025 | `redeem` on 26 Dec 2026 |

`atomicmarket` active permission was updated on 18 Dec 2026. `atomicassets` owner permission was updated on 25 Mar 2026. `swap.alcor` `freeze` permission was updated on 17 Dec 2026.

## Notes by project

### AtomicHub

[atomichub.io](https://atomichub.io) and [wax.atomichub.io](https://wax.atomichub.io) loaded on 30 Dec 2026. The [imprint](https://atomichub.io/imprint), version 13 Oct 2026, says FACINGS INC. has operated AtomicHub since 4 March 2026. The [2 Sep 2026 AtomicHub post](https://atomichub.io/blog/a-new-era-of-atomic-is-upon-us-introducing-atomicassets-v2-0-0) says FACINGS INC. took ownership from Spielworks Markets because of bankruptcy in September 2025. An [XPR Network proposal](https://gov.xprnetwork.org/communities/6/proposals/69b31b942919e9213c6ca379) says FACINGS, a Detroit Ledger Technologies portfolio company, acquired AtomicHub in September 2025.

Berlin reporting on 4 Jul 2025 recorded provisional insolvency administration for Spielworks GmbH, case 3610 IN 4518/25 ([Verbraucherschutzforum](https://verbraucherschutzforum.berlin/2025-07-04/vorlaeufige-insolvenzverwaltung-fuer-die-spielworks-gmbh-angeordnet-378300/)).

### Alcor

[alcor.exchange](https://alcor.exchange) loaded and listed WAX markets. Chain history showed live `swap.alcor` and `alcordexmain` actions on 30 Dec 2026.

### NeftyBlocks

The public website did not serve a usable page in this check. Pack, drop, and blend contracts still ran. Secondary reports conflict: a [Publish0x post dated 25 Oct 2025](https://www.publish0x.com/zentrixxx/mokho-media-has-acquired-neftyblocks-xzrngmz) says Mokho Media acquired NeftyBlocks, and a [Medium guide dated 23 Jun 2026](https://underpunks.medium.com/how-to-manually-open-neftyblocks-packs-via-wax-blockchain-explorer-97a3c35e3cda) says the site was sold to Meta Arena Gaming. An official NeftyBlocks sale notice was not loaded, so the status stays **Ownership change reported (unconfirmed)**.

On chain, `sato.nefty` was created on 9 Nov 2025, and `admins.nefty` added `sato.nefty@active` the same day. Who controls `sato.nefty` today: unverified.

### WAX DAO and WAX Fusion

Both product sites returned HTTP 403 with an nginx forbidden page. Farm claims on `farms.waxdao` and instant redemptions on `dapp.fusion` still appeared on 30 Dec 2026. `dapp.fusion` owner is a weighted multisig that includes `guild.waxdao`. The current operator of waxdao.io: unknown.

WAX Fusion is a liquid-staking protocol. These docs did not previously cover it. DefiLlama showed TVL falling from a high of $524,053 on 5 Dec 2024 to $7,682 on 30 Dec 2026.

### Wombat wallet and Dungeon Master

Do not open old Wombat links expecting the wallet or the game. In this check, `www.wombat.app` and `dungeon.wombat.app` redirected to `survey-twist.com`, and the apex and app hosts failed certificate checks.

Secondary reports conflict: a [Publish0x post dated 14 Oct 2025](https://www.publish0x.com/zentrixxx/mokho-media-has-acquired-wombat-spielworks-and-playmind-xdqgyxr) says Mokho Media acquired Wombat, Spielworks, and Playmind, and [PlayToEarn on 27 Nov 2025](https://playtoearn.com/news/meta-arena-to-acquire-wombat-for-web3-gaming-expansion) says Meta Arena had started acquiring Wombat. Completion is unconfirmed, so the status stays **Ownership change reported (unconfirmed)**. X posts from `@adoptwombat` could not be loaded (HTTP 403).

WAX account keys created through Wombat remain on chain if you still control them. Export or recover those keys only through a wallet you already trust. Never type a key into a redirected Wombat page.

### My Cloud Wallet and Anchor

My Cloud Wallet is the current name on [www.mycloudwallet.com](https://www.mycloudwallet.com). The create-a-wallet guide lists Google or Apple, email and password, a passkey, and a 12-word recovery phrase. Older docs that call the wallet custodial, or that say social login was removed, need to be read against those current docs.

Anchor’s public site is [anchorwallet.io](https://anchorwallet.io). Desktop release 1.4.0 was published on 18 Sep 2026.

### TacoSwap

Use [https://swap.tacocrypto.io](https://swap.tacocrypto.io). `tacoswap.io` did not resolve. `tacoswap.com` is parked for sale.

### NFTHive

The site and the market and drop contracts were active on 30 Dec 2026. `rwax` uses the same owner and active public key as `nft.hive`.

### PFPWizard, Uncut, WAX On Edge, F12Key, Wuffi

These older tools did not present a working product site on 30 Dec 2026. `pfpwizard.com` is a different-looking AI avatar site; treat it as unrelated unless the original operator confirms otherwise.

### Explorers

Use [waxblock.io](https://waxblock.io) or [wax.eosauthority.com](https://wax.eosauthority.com) for WAX. `wax.bloks.io` now opens the XPR Network explorer.

## What this check could not verify

- Direct X posts from project accounts (x.com returned HTTP 403).
- The current legal owner of the WAX DAO website and brand.
- Whether Meta Arena completed the Wombat acquisition after the November 2025 announcement, and which secondary buyer report is current.
- An official NeftyBlocks page confirming either the October 2025 Mokho Media report or the June 2026 Meta Arena Gaming report.
- Who holds the private keys behind contract owner keys.
- Whether `pfpwizard.com` has any connection to the old WAX PFPWizard site.
- Bountyblok: [bountyblok.io](https://bountyblok.io) returned a Cloudflare challenge (HTTP 403) to this checker, so the live site was not confirmed here.

Re-check the site, the contract account, and recent actions before you use a project. Start with [How to check who controls a contract](check-who-controls-a-contract.md).
