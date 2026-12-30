# 🧰 Toolchain and the pinned CDT image

Compile Antelope contracts with CDT. The Pixel Journey standards repo pins one image by digest, so two builds of the same source can be compared.

The pin documented in [pixel-journey-standards ADOPTING-CI.md](https://github.com/pixel-journey/pixel-journey-standards/blob/main/ADOPTING-CI.md) on 30 Dec 2026 was:

```text
waxteam/cdt:v5.0.3wax02-v4.1.0@sha256:2408eacffecc3774a2157da22b9a0388d6b86e6d70d3e212c0aa78a86877346a
```

Confirm the digest again before you pin it. A tag can move. The digest is the pin.

The image is published as [waxteam/cdt on Docker Hub](https://hub.docker.com/r/waxteam/cdt). The compiler source is [AntelopeIO/cdt](https://github.com/AntelopeIO/cdt).

## What the reusable compile job does

From ADOPTING-CI.md:

- Checks out the caller
- Uses the digest-pinned `waxteam/cdt` image
- Installs `libz3-4` and `libxml2` in the container
- Compiles the configured sources
- Prints SHA-256 of the wasm and abi
- Uploads those artifacts
- Fails if the repo calls the workflow and no sources compile

The public learning repo [px-ci-cdt-deterministic-compiler](https://github.com/pixel-journey/px-ci-cdt-deterministic-compiler) records matching `ping.wasm` and `ping.abi` hashes from that style of digest-pinned compile. That repo says it is not the production compiler, and it does not deploy.

## Front-end packages

On 30 Dec 2026, `npm view @wharfkit/session version` returned `4.0.2`. Run `npm view` again before you pin. Do not start a new app on `eosjs`, Anchor Link, or the Universal Authenticator Library. See the [WharfKit step](../education/antelope-ecosystem-guides/wax/developer-guides/README.md).

Uncertain: a local `cdt-cpp` install can differ from the pinned image. Prefer the image when you need a hash you can compare.

Next: [Local testing](local-testing.md).
