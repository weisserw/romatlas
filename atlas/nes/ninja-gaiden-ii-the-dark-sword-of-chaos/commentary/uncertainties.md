# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 2

The former bank-four calls now have bodies. RequestObjectSlot scans slots 23 through 11 and callers use N for exhaustion. ReverseHorizontal negates a speed, SetHitbox takes packed indices, WipeNametable queues strips, and RemoveActor can release a spawn history bit. All 196 actor words, motion and IRQ words and the sound command table now point to named code. The read at TickPairPause uses a JSR opcode as state $20 on failed allocation. This says nothing about author intent. Scene bank nibbles address separate caption and command streams. The controller at SelectStageNumber has no known caller, and scripted coverage does not imply normal progression through every scene.

The one outstanding structural question is the byte at physical $1DDB2 in bank 14, CPU $DDA2. See [DrawSoundActors](source/game.asm#L12578) through [DigitTiles](source/game.asm#L12599) and [the pass-002b exception](../analysis/r2notes.md). The tail call already returns to both callers. The following table accounts for both nibbles. Look for an independent entry or a matching longer epilogue with a proven return before assigning a structural role. A forced fetch alone cannot establish its role.

The earlier bounded checks on repeated rows, paired pointers and bank consumers still apply. Stage, scene, animation and audio names describe established accesses. Exact stream limits, mixed-bank subgroups, unreferenced packet-like material after reset, DMC endpoints, tile identities and story roles of individual actors remain uncertain. Read the [prior record](../analysis/round-1/commentary/uncertainties.md) as history.

## Final review

The [menu comparison](../analysis/redirect/r2a/review.md) explains the indexed read of $DDA2 by choice $4B. [BuildSoundPanel](source/game.asm#L12476) discards that value. This leaves the byte unresolved. Separately, [the shared actor return](source/game.asm#L16410) at $FB61 is named by two state words. Natural use of either selector is unconfirmed.

## Round 3

[Region 790](source/game.asm#L12592) now records generic Data by user exception at file $1DDB2, PRG 14 CPU $DDA2. The classification changed by convention. The evidence and possible interpretations above still apply. Confidence is zero. Neither execution nor a meaningful data use has been established.
