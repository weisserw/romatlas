# Commentary uncertainties · pass 001

All offsets include the header. A CPU name in the lower window applies only with the named 16 KiB PRG pair selected. The review records identify its effective 8 KiB banks and the fixed pair. Fixed code has no single persistent lower mapping across all callers.

## Questions for redirect

- Pair 0, file $012D2..$012D3, CPU $92C2. WalkChargingPatrol ends its delay calculation in a return. D0 00 has the same successor as straight-line execution into StopForFall. The live branch to that state skips these bytes. Test computed phase offsets and any saved continuation words against the preceding two bytes, not just the destination.
- Pair 2, file $08483..$08485, CPU $8473. Immediately after FadeChannel, the bytes would jump to ReadAudioToken. TickChannel already uses the same target. Compare the incoming Y cursor, AudioSource pair and stacked return contracts from channel starts, phrase returns and repeat exits. A match to the destination alone cannot prove an entry before DecodeMusicNote.
- Pair 0, file $02083 and $025F5, CPU $A073 and $A5E5. FallToRecovery and BeginBrakingPatrol end in jumps to common substate and state increments. Pair 1, file $05D50, CPU $9D40, sits after the jump suppressing an already collected item. Fixed file $1E3EF, CPU $E3DF, follows the tail call sending the pause cue. Compare the layout of other tail-call paths in the same routines with the four isolated 60 bytes. Look for an alternate branch, a stacked continuation or a separately supported repeated convention. The resemblance to an unused return is insufficient alone.
- Fixed file $1D580, CPU $D570, follows the return from SplitDecimal. Test callers returning through the decimal helper and the following menu entry separately from the jump-adjacent cases.

## Semantic limits

Actor names describe motion, slot ownership and observed effects. Most types have no independent character identification. Supply numbering is by counter order. Several overlapping zero-page and object fields carry different roles in room, player, audio and menu code. Mode-specific aliases preserve those identities where the role is clear. The names do not establish that every statically supported dispatch choice occurs in natural play.

Pattern lists specify source pair, transfer order and decoded length. Shared streams take their names from the first referring list. Exact pictorial content, map and audio subdivisions, all theme names, and the purpose of the three bytes between room exit paths remain open. Generic data notes use the reference and boundary checks in analysis/pass1/annotate.py and gapcheck.py. No new structural role was assigned by commentary.
