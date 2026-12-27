# Rad Racer • pass 003 final handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The [current map](../maps/current.json) covers 10,018 code bytes and 121,070 other bytes. Structural evidence supports 131,086 bytes. The remaining two are generic Data of unknown meaning under the user's explicit batch exception to structural proof. [Pass 002](terminal.md) left exactly [[115280,1],[115466,1]] uncovered. The [annotation pass](pass3/handoff.md) used map.annotate with Manual provenance and confidence zero for those two physical bytes alone. All 455 previous regions are unchanged.

* RET1a, file $1C250, CPU $C240 in bank 14. The pointer paths return together before this byte and the RAM call enters PrepareRaster just after it.
* RET1b, file $1C30A, CPU $C2FA in bank 14. Pan and fractional hold paths already have exits. The bend call enters ExpandRoadBend just after this byte.

Each $60 could be a spare RTS or spacing. The [rejection review](redirect/r2-pairs/handoff.md) found distinct conditions on comparable exits and no decisive alignment evidence here. [Redirect closure](redirect/r3-closure/handoff.md) found no new lead. No new execution or reachability claim follows. Sampled ROM instruction coverage remains 5,943 bytes. See [scenarios](scenarios.json) and [lead history](leads.json). The uploaded raster code retains separate ROM storage and RAM execution descriptions.

## Acceptance

[Pass 003](../maps/pass-003.json), saved state, current export and frozen commentary inputs share SHA-256 e10760fe5a048f692ad248da3bc0344634dcf8fcd0405273d05cd7f49150ea77. Store and portable map validation passed. Both [checkpoint verification](pass-003-verification.json) and [commented source verification](../commentary/verification.json) matched the original 131,088 bytes, SHA-256 2a871d3205d176c810d57f8b3eab65842f53f73c296c57d010fd591a3a25ab58.

The [strict editorial audit](../commentary/audit.json) passed across 457 regions and 548 unit records. See [editorial findings](../commentary/editorial-audit.md), [remaining uncertainties](../commentary/uncertainties.md) and [reading copy](../commentary/reading-after.asm). Prior phase handoffs describe status at their own checkpoints. This closes round 3 under the exception. No archive, cleanup or publication performed.
