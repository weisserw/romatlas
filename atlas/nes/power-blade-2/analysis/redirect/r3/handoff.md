# Round 3 redirect closure

[Pass-003](../../../maps/pass-003.json) and [internal state](../../state.json) match SHA-256 9c379df2e0269afeaf19a5a4aa057a37a790b84ee224afc28f8b179b0ae2b4b2. Sorted physical regions cover [0,262160) consecutively, complement `[]`. All 2,230 [prior records](../../state-pass-002.json) match. Disassembly added only two user-authorized Manual Data bytes at confidence zero. Evidence supports 51,724 code and 210,434 non-code bytes. Redirect proposed and accepted zero additional bytes.

The [R2 review](../r2/handoff.md) and [recorded checks](../r2/check.txt) still apply. The exception changes bookkeeping alone.

* [92894, length 1](../../../commentary/source/game.asm#L22654), PRG 11 $AACE [10,11,14,15]. Both spawn paths tail-jump without requiring another return.
* [126959, length 1](../../../commentary/source/game.asm#L34524), PRG 15 $EFDF [*,*,14,15]. The player jump uses [8,9,14,15]. Dispatch targets the following $EFE0 independently.

Neither isolated $60 has a demonstrated role or reachability. RTS and non-code remain possible. [R1-pending](../../leads.json) remains structurally blocked pending independent entry, read or layout evidence at either site. Three leads remain verified, none ready. No new research or [scenario](../../scenarios.json) replay.

[Generated rebuild](../../pass-003-verification.json) and [commentary rebuild](../../../commentary/verification.json) passed byte-identically. Checked the latter digest against the [reviewed source](../../../commentary/progress.md). Coordinator editorial acceptance remains separate.
