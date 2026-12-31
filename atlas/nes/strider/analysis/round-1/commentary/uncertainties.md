# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

Round 1 redirect questions follow [the gap list](../analysis/p1/notes.md).
Check whether the fixed helper between the sprite cursor reset and the PRG
selector (file $3c849) has the same independent return contract as the
stub immediately preceding the title reset routine. Compare address tables
and direct callers. Keep single-byte $60 gaps distinct from confirmed stubs.

### Pass-001 notes for redirect

[Auxiliary frame selection](source/game.asm#L7627), physical $6131 through $6166, logical player page F9, slots [2,3,30,31]. The mode source at $0536 has direct stores at $A7EF, $A7F7, $A852, $A87E and $B010. The first four select 0, 1, 2 or 3, or the high bit. The last writes zero after shifting $80. At $A121 the auxiliary selector can suppress the mode. Otherwise two shifts discard bit seven and leave a four-entry group offset. Clock and velocity add low bits. This explains sixteen bytes but gives no positive support for a fifth group at $A157. Check indirect writes and entry contracts separately from possible standalone returns. A120 remains at the trigger-list boundary. Check the list end from the two pointer sets documented at [MatchTrigger](source/game.asm#L7420). The full residual inventory remains [pass-001](../analysis/p1/notes.md).

[Charge](source/game.asm#L18295) and [shot](source/game.asm#L18639) use masked selectors with permitted maxima reaching the first one or two bytes of neighboring handlers. Retain those instruction boundaries. [Downward shot delay](source/game.asm#L21533) masks a random sample but executes TYA before indexing by Y. Four visible words do not prove that Y must be in this range. Research actual Y at the call boundary if the behavior becomes material. These are interpretation limits, not requests to reclassify the handlers.

Object roles are described by movement and service contracts. Multiple scripts reuse the same record bytes. The coordinate, sound and frame selectors do not identify every depicted character or all natural spawn conditions. Graphics-dominant regions, script tails, individual pattern and sound extents and uniform trailer bytes remain partly generic. Fixed code uses page-specific callees only under the caller's mapping contract. ResetWindow refers to the common CPU address of the repeated low-window stub. Pass-001 observed page zero at reset. No additional execution coverage is claimed.
