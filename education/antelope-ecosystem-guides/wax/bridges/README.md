# 🌉 Bridges on WAX

Last reviewed: Dec 2026

> **⚠️ Important Safety Note**  
> Bridges carry significant risks (smart contract exploits, bridge-specific hacks, liquidity issues, etc.). Always use official or well-audited bridges, start with tiny test transfers, and never bridge more than you can afford to lose. DYOR thoroughly before any bridge transaction. Be especially cautious with new or high-value projects.

The WAX NFT and token bridge documented here is [bridge.mycloudwallet.com](https://bridge.mycloudwallet.com/). On 30 Dec 2026 the site title was "The WAX NFT & Token Bridge" and the homepage returned HTTP 200. The destination list is rendered by the live app. Confirm the chains on that page before you bridge. An older docs list is not the current source of truth.

See the illustrated guide: [Cloud Wallet Bridge](../../../../introduction/wax-ecosystem-guides/cloud-wallet-bridge/README.md).

## Key Bridges from WAX

Use the live bridge UI for the destination list. Do not assume a chain is supported because an older Pixel Journey page named it.

**Best Practices**
- Only use official or community-verified bridges (double-check URLs and contracts).
- Always start with very small test transfers to familiarize yourself with the process, fees, and timing.
- Monitor transactions on explorers for both the source (WAX) and destination chains.
- Be aware of bridge-specific risks, any known issues, and current liquidity.
- Use hardware wallets for larger transfers when possible.
- Plan for potential delays during high network activity.

## Step-by-Step: Safe Bridging Workflow

1. Research the specific bridge and destination chain thoroughly.
2. Verify the official bridge URL and contract addresses from trusted sources.
3. Connect your wallet (preferably Anchor with hardware integration for larger amounts).
4. Start with a tiny test transfer (e.g., a small amount of a low-value token).
5. Confirm the transaction and monitor progress on both explorers.
6. Once the test succeeds, proceed with larger amounts if needed.
7. Read every signed action. Destination-chain EVM fees are separate from WAX CPU, NET, and RAM.

## Pixel Journey Relevance

Bridges are a key part of the long-term vision for PxPortals and cross-chain experiences. Mastering bridging on WAX first allows you to safely explore other chains while keeping your primary focus and capital on WAX collections, Pixals, and the PXJ economy. Skills, security habits, and workflows gained here transfer directly to future multi-chain activities and PxPackages expansion.

As PxPortals matures, native or optimized bridging experiences may become available directly within our tools, making cross-chain movement even safer and more seamless.

## Security Tips for Bridging

- Double-check all bridge URLs and contract addresses every single time.
- Read every transaction detail carefully before confirming (especially recipient addresses and amounts).
- Read every signed action. WAX and other Antelope chains do not use ERC-20 token approvals, so there is no allowance to revoke later.
- Be extremely cautious during periods of high network activity or any reported bridge issues.
- Never bridge assets you cannot afford to lose if something goes wrong.
- Keep records of all bridge transactions for your own tracking.

## Pro Tips

- Bridge during lower network congestion periods when possible for better fees and speed.
- Use the same wallet address format expectations on both chains.
- Test the return bridge (destination back to WAX) with small amounts before committing larger positions.
- Stay updated via trusted Pixel Journey channels and official bridge announcements.

*Educational content only. Bridging involves real risks. Always DYOR thoroughly and start extremely small. Not financial advice.*

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [px-alcor-bridge-memo-and-credit-rules](https://github.com/pixel-journey/px-alcor-bridge-memo-and-credit-rules) — Learning demo. Alcor Bridge memo shape and credit rules. Pure TypeScript. Not a live bridge client.

More public labs are listed on [Open-source examples](../../../../developers/open-source-examples.md).
