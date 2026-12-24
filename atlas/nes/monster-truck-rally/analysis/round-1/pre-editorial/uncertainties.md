# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1
- R1-RTS for redirect. Physical $7848 and $7F74 (fixed PRG CPU $F838 and $FF64) each hold $60. See [ramp](source/game.asm#L10559) and [border](source/game.asm#L10860). The first follows a tail jump into the range check. The second follows the return from clearing sprite bytes. Check whether any indirect selector or offset into a shared epilogue can distinguish either from a spare byte. Neither has established fallthrough. No role inferred here.
- Mechanical names reflect the driver update and consumers. The exact event terminology of the solo load, strain, bonus units, steering corrections and special-course sectors remains uncertain. Menu and audio callback mechanics describe supported entry behavior without asserting natural use of all states.
- Large course lookup spans include terrain translation and palette lookups. Their complete internal subdivision, individual sprite and CHR artwork identities and exact track and audio stream sharing remain uncertain. Named table starts describe accesses. Binary slice boundaries inside a region need not represent its original component lengths.
