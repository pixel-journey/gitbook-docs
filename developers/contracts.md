# 📜 What Antelope and WAX contracts are

An Antelope contract is WebAssembly deployed to an account. Callers send actions. The contract can read and write its own tables, and it can send inline actions to other contracts in the same transaction.

WAX is an Antelope chain. Accounts are names, not Ethereum-style addresses. A transaction is authorized by a permission, usually `account@active`, not by an ERC-20 allowance. There is no infinite token approval to revoke later. CPU and NET are rented or staked. RAM is bought. See [WAX 101](../education/getting-set-up-on-wax/wax-101.md).

## What a small contract contains

This sketch is the shape of a CDT contract. It is a teaching outline, not a compiled or deployed contract from this docs repository.

```cpp
#include <eosio/eosio.hpp>

class [[eosio::contract("ping")]] ping : public eosio::contract {
public:
  using contract::contract;

  [[eosio::action]]
  void ping(eosio::name user) {
    eosio::require_auth(user);
  }
};
```

`require_auth(user)` means the action must be authorized by `user`. A missing authorization fails the transaction. Do not treat a memo, a front-end check, or a client-side session as authorization.

## What this page will not claim

- A transaction id is not proof that a later notify ran.
- Value-bearing randomness on WAX is `orng.wax`. That contract is not on every Antelope chain.
- Pixel Journey contract accounts use the `.pxj` suffix where the project names them. Do not invent an account name that you have not checked on an explorer.

Official docs: [WAX Blockchain Documentation](https://docs.wax.io/). Contract compiler: [AntelopeIO/cdt](https://github.com/AntelopeIO/cdt).

Next: [Toolchain](toolchain.md).
