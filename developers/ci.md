# 👷 CI with the reusable workflows

Pixel Journey CI lives in the public [pixel-journey-standards](https://github.com/pixel-journey/pixel-journey-standards) repository. Copy a small caller workflow. The real checks run from that standards repo and fail closed.

Read [ADOPTING-CI.md](https://github.com/pixel-journey/pixel-journey-standards/blob/main/ADOPTING-CI.md) before you copy anything. The notes below follow that file as read on 30 Dec 2026.

## Node

Copy `templates/ci-caller-node.yml` to `.github/workflows/ci.yml`. The documented caller is:

```yaml
jobs:
  node:
    uses: pixel-journey/pixel-journey-standards/.github/workflows/reusable-node-ci.yml@main
    with:
      node-version: "22"
      working-directory: "."
```

The job runs `npm ci`, then typecheck, lint, test, and build when those scripts exist. `package.json` and `package-lock.json` must both be committed. There is no `npm install` fallback.

A Node repo with no `test` script fails unless the caller sets `allow-missing-tests: true` and writes `missing-tests-reason`.

## Contracts

```yaml
jobs:
  compile:
    uses: pixel-journey/pixel-journey-standards/.github/workflows/reusable-antelope-contract-compile.yml@main
    with:
      working-directory: "."
      source-glob: contracts/src/*.cpp
      determinism-check: true
```

That job uses the digest-pinned `waxteam/cdt` image described on the [toolchain page](toolchain.md).

## Pinning

ADOPTING-CI.md says that until a `v1` tag exists, `@main` is the documented line, and a full commit SHA is the most stable pin. Check whether `v1` exists before you copy `@main` into a long-lived repo.

The standards README says reusable CI does not use `|| true` or `continue-on-error` to hide a failed check.

Next: [Open-source examples](open-source-examples.md).
