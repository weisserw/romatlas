# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1, pass-001

All four gaps are marked in [source](source/game.asm). Addresses below include the header. Keep these unknown while investigating the alternatives in the [ledger](../analysis/investigation.md).

* $1476F, CPU $875F under [10,11,14,15], follows a jump to ShiftSecondBossY. RaiseSecondBoss starts one byte later. Compare the mirrored motion blocks and the return at $87D2 before claiming an extra entry.
* $1C011–$1C018, CPU $C001–$C008 in fixed banks 14 and 15, follows the fetched PlayerTaskHook. Test the possible four-byte repetition starting with the known return, including whether a split pointer could index both copies. A path through the final $68 would need a caller that supplies an extra stack byte before ClearPlayerFields.
* $1C0EC, CPU $C0DC fixed, lies between the tail transfer to ResolveLanding and ProcessPlayerButtons. Check computed entry contracts and the calling convention of the player frame. The incidental word in pattern graphics supplies no such contract.
* $1C656, CPU $C646 fixed, follows the life-loss return and precedes SetPlayerTiles. Inspect any alternative entry into the two pose variants and their table. An isolated $60 is compatible with both a stub and a spacer.

The entry-minus-one tables for DispatchDrop and RunActorType use the coherent prefix from pass-001. Their wider guards do not establish further words. Natural production of all selectors, the identity of individual sound cues, precise cuts between some pattern and count/mask records, and the effects of some status bits remain uncertain. The listing uses mechanical names for them. Field aliases apply to the indicated routines, and shared scratch values can change use even within a task.
