# Round 6 redirect closure

The [pass-006 handoff](../../d6/handoff.md) and [completed commentary](../../../commentary/progress.md) close this round under the user's five-byte exception. Redirect left pass-006 unchanged and proposed and accepted zero additional bytes. All 18 [leads](../../leads.json) remain verified. No new experiments, research, or gameplay claims.

The map covers 786,448 bytes with zero gaps or overlaps. Evidence supports 120,771 code bytes and 665,672 data bytes. Disassembly added five one-byte Manual Data regions (6224–6228, confidence zero, no labels or execution views), bringing mapped data to 665,677 bytes.

The [round 5 review](../r5/handoff.md#rejection-review) still applies. At header-inclusive hex offsets 48B9C and 5E119 the script exits require no suffix. At 782AE and 782BD the paired transfer wrappers establish boundaries but leave the suffix role open. At 78DF7 the overlapping script interpretation fails to establish a coherent path and a callback remains possible. Each $60 could be a native return or a detached byte. Both the structural role and meaning remain unresolved.

[Checkpoint verification](../../pass-006-verification.json), [commentary verification](../../../commentary/verification.json) and [strict audit](../../../commentary/audit.json) report byte-identical rebuilds. The audit passed with no deferred commentary ranges. These checks establish fidelity without resolving the five ambiguities or demonstrating full gameplay coverage.

- Pass-006 map SHA256 `65e681b009c4fd63b84165b6b8f81bf427950a605b727dc55c4ca6db109a6ff5`
- ROM SHA256 `b0d74f4270ad5855f10224c460956f6dfe41d6673a38262ad0d37aa9ce103dd5`
