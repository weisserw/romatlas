# Pass-003 redirect · terminal closeout

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Checkpoint](../../../maps/pass-003.json), current export and state share SHA-256 `9bb47e54c167e55df6f66a0fdb078c06bd400ef0fc2f40fa9a7faa74d9027a13`. Sorting all 1,049 regions by physical file offset gives contiguous coverage from 0 through 131087 including the header. Exact unknown complement `[]`. All 1,047 pass-002 regions match, covering 26,959 code and 104,127 non-code bytes. [Pass-003](../../pass3/handoff.md) added only `[[106249,1],[114712,1]]` as user-authorized Manual Data with confidence zero, no labels or views. Redirect proposed and accepted zero additional bytes.

The [current source](../../../commentary/source/game.asm) differs from the [round 2 copy](../../round-2/commentary/source/game.asm) only in comments at the two exceptions. The [prior rejection review](../r2-boundaries/handoff.md) still applies. Neither singleton $60 has a proven role or entry.

- P1-RTS.Fire, file $19F09, bank 12 at $9EF9 [12,13,14,15]. The [exit trials and bank windows](../r2-boundaries/review.txt#L9) support the neighboring return and exclude a direct JSR resume at this byte. They leave a separate RTS and a remnant constant possible.
- P1-RTS.Latch, file $1C018, fixed bank 14 at $C008 [null,null,14,15]. The eight identity values stop before it. The [checksum mismatch and scan bounds](../r2-boundaries/review.txt#L35) allow a disabled service but cannot distinguish a guard RTS from a stray constant before $C009.

[Lead history](../../leads.json) retains four verified findings and two blocked structural questions. No ready leads or changed evidence. [Scenarios](../../scenarios.json) already include the final boss, ending, credits and title return. No research resumed. [Commentary](../../../commentary/handoff.md) and [rebuild](../../../commentary/verification.json) complete. Proceed to final editorial audit. Free 21 GiB, scratch 6.4 MiB.
