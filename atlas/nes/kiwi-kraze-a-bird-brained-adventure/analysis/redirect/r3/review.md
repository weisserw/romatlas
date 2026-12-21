# Pass-003 redirect closeout

Resumed from the [commentary handoff](../../../commentary/progress.md). [Pass-003](../../../maps/pass-003.json) matches current byte for byte and its regions match [state](../../state.json). The image digest and length match the input. Sorted by physical start, all 981 positive-length regions abut from offset 0 through 262160 exclusive. The unknown complement is empty, with no overlaps.

Of 262,160 bytes, 262,155 retain structural support. The other five match the [authorized Manual Data exceptions](../../manual-fallback.md) exactly. Their meaning and code versus data status remain unresolved. The [prior review](../r2/review.md) still applies.

- R1-NOISE covers 0x14A82 and 0x14C18 in PRG 10. Overlapping BIT and load starts remain unrepresentable and the skip leaves an operand behind.
- R1-RET covers 0x18F4C in PRG 12 and 0x1DE81 and 0x1DEFA in PRG 14. No independent entry or matching exit establishes a return at these boundaries.

[Lead history](../../leads.json) retains six verified outcomes and two blocked hypotheses. Zero ready leads or new proposals. Closeout only, with no new experiments or reachability claims.
