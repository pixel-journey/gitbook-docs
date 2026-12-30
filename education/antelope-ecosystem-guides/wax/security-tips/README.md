{% hint style="info" %}
**Status (checked 30 Dec 2026):** Check a project on [Ecosystem status](../../../../ecosystem-status/ecosystem-status.md) and read [how to check who controls a contract](../../../../ecosystem-status/check-who-controls-a-contract.md).
{% endhint %}

# WAX security tips (moved)

**Last reviewed:** Dec 2026

The canonical page is [WAX security tips](../../../getting-set-up-on-wax/wax-security-tips.md).

WAX does not use EVM-style token approvals. Do not look for an ERC-20 revoke tool. Read each signed action, and review `linkauth`, `updateauth`, and AtomicAssets notify authority.

Collection owners: [AtomicAssets permissions and notify authority](../../../common-guides/atomic-assets-permissions-and-notify-authority.md).
