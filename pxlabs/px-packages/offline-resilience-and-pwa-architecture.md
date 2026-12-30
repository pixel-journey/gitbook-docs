# 📴 Offline resilience

A Pixel Journey app should still open when the RPC is down. It should not pretend the chain moved.

## What you may cache

- The app shell: HTML, CSS, the font, the pixel images.
- The last account page the user already loaded, labeled with the block time you fetched it.
- A glossary or a lesson the user already opened.

A service worker can do that. It cannot cache a balance and call the cache the truth.

## What you may queue

An intent: "when we are back, ask the user to sign this transfer again."

Store the action data and the block number you built it against. On reconnect, read the account again. If the balance, the NFT owner, or the permission changed, throw the queued action away and show the difference. Do not broadcast it.

Background Sync can wake the page. It is not permission to sign. A queued vote, swap, or claim does not "resolve automatically."

## What you must not queue

- A signed transaction. It expires, and a stored signature is a stored secret.
- A private key, a session key, or a seed.
- A transfer whose recipient or amount the user has not seen since the chain moved.

## Conflict, in one rule

Chain state wins. The local queue is a reminder. If the reminder and the chain disagree, show both and let the user build a new transaction.

## What is not published

There is no shared Workbox config and no IndexedDB schema published as `@pxjourney/offline`. Portals may cache their own shells. Do not import a package name this organization has not published.

## Examples in our GitHub

Public repositories only. These are learning demos unless the line says otherwise. They are not Pixel Journey products. PxMarket, PxWallet, and PxSwap are in development.

- [wax-offline-transaction-queue](https://github.com/pixel-journey/wax-offline-transaction-queue) — Learning demo. Client-side FIFO of action drafts. Plan offline, confirm later. The queue does not broadcast.
- [wax-public-endpoint-failover](https://github.com/pixel-journey/wax-public-endpoint-failover) — Learning demo. Walk at most five https origins and stop at the first marked up. Requests are not sent.

More public labs are listed on [Open-source examples](../../developers/open-source-examples.md).
