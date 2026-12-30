{% hint style="info" %}
**Status (checked 30 Dec 2026):** waxblock.io is active; wax.bloks.io redirects to the XPR explorer. See [Ecosystem status](../../../../ecosystem-status/ecosystem-status.md).
{% endhint %}

# 🔍 Explorers and Analytics on WAX

Last reviewed: Dec 2026

> **⚠️ Important Safety Note**  
> Always use trusted, well-known explorers. Be cautious of fake explorer sites or phishing attempts. Verify important data across multiple sources when making decisions. DYOR thoroughly.

Good explorers and analytics tools are essential for safely navigating the WAX ecosystem, managing your Pixel Journey activities, and verifying on-chain actions.

## Key Explorers and Analytics Tools on WAX

### waxblock.io
The primary block explorer for WAX. Essential for verifying transactions, checking account activity, resource usage (CPU/NET/RAM), contract interactions, and name bidding.

**Best For**
- Transaction verification and history
- Account and permission monitoring
- Resource staking and usage tracking
- Smart contract inspection

### EOSAuthority
A long-standing and trusted explorer with strong features for account inspection, resource tracking, and on-chain data. Many community members use it alongside or instead of waxblock.io.

[Read the full EOSAuthority guide →](eosauthority.md)

**Best For**
- Detailed account and permission analysis
- Historical data and contract inspection
- Alternative trusted explorer

### WaxItems.com
A useful community explorer focused on inventory and item management for AtomicAssets and collections.

[Read the full WaxItems.com guide →](waxitems.md)

**Best For**
- Viewing and managing NFT inventories
- Quick collection and asset lookups
- Complementing the main block explorer

### Other Useful Tools
Various community dashboards and analytics tools exist for DeFi positions, farming rewards, and ecosystem metrics. Always verify current reputation and accuracy before relying on them for important decisions.

## Step-by-Step: Using Explorers Safely and Effectively

1. Bookmark official or well-known explorer URLs (waxblock.io, EOSAuthority, etc.).
2. Cross-reference important data (transactions, balances, permissions) across multiple tools when possible.
3. Use explorers to verify contract addresses and transaction details before interacting with any dApp.
4. Regularly monitor your own account activity, resource usage, and permissions.
5. Use analytics features to track staking positions, farming rewards, or marketplace activity related to Pixel Journey assets.
6. Read every signed action. Explorers do not need your keys unless you are signing.

## Pixel Journey Relevance
Explorers and analytics tools are critical for managing Pixals, tracking staking positions (e.g., WAXDAO farms, ingredient staking), verifying marketplace activity on AtomicHub or PxMarket, and understanding resource usage. Strong familiarity with these tools helps you participate more safely and effectively in the Pixel Journey economy.

As PxPortals and PxPackages expand, having robust explorer skills on WAX will transfer well to other chains and future cross-chain experiences.

## Security Tips

- Never enter sensitive information (seed phrases, private keys) on any explorer site.
- Be extremely cautious of any site mimicking official explorers or promising rewards.
- Use analytics to detect unusual activity on your accounts early.
- Always double-check URLs and contract addresses.
- Combine explorer data with your own records for important decisions.

## Pro Tips

- Use multiple explorers together for more reliable verification.
- Set up regular account monitoring habits (e.g., weekly review of permissions and activity).
- Use explorer features to track Pixel Journey-related activity (staking rewards, airdrops, marketplace transactions).
- Stay updated via trusted Pixel Journey channels for any new recommended tools or changes in explorer reliability.

*Educational content only. Always DYOR. Not financial advice.*

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-temporal-behavior-heatmap](https://github.com/pixel-journey/wax-temporal-behavior-heatmap) — Learning demo. 7 by 24 activity grid from timestamps. A flag is not a ban.
- [wax-organic-activity-fingerprinter](https://github.com/pixel-journey/wax-organic-activity-fingerprinter) — Learning demo. Interval variance becomes a 0 to 100 index. Not identity verification.
- [wax-behavioral-anomaly-detector](https://github.com/pixel-journey/wax-behavioral-anomaly-detector) — Learning demo. Anomaly score rises when action intervals are highly regular. Not a bot verdict and not a ban.
- [wax-player-churn-predictor](https://github.com/pixel-journey/wax-player-churn-predictor) — Learning demo. Retention-risk score from fixed teaching weights. Not a trained model and not Hyperion.
- [wax-wash-trading-deduplicator](https://github.com/pixel-journey/wax-wash-trading-deduplicator) — Learning demo. Soft wash flags on sales you already have. Does not scan AtomicMarket.
- [wax-public-endpoint-failover](https://github.com/pixel-journey/wax-public-endpoint-failover) — Learning demo. Walk at most five https origins and stop at the first marked up. Requests are not sent.

More public labs are listed on [Open-source examples](../../../../developers/open-source-examples.md).
