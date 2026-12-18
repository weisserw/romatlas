# Commentary uncertainties · pass-004

The [Manual fallback](../analysis/fallback.md) covers four bytes. The map records generic Data solely by user authorization. Neither a data format nor execution is established. Physical offsets include the header. Bank lists give effective 8 KiB slots, with the lower pair unspecified for shared fixed code.

* [File $012D2–3](source/game.asm#L1870), CPU $92C2–3 [0,1,14,15]. The patrol test already branches to StopForFall. The matching timer ends at RTS. No flag path reaches the possible redundant BNE, and no motion field is known here.
* [File $05D50](source/game.asm#L9115), CPU $9D40 [2,3,14,15]. Returning the mask would reverse the pickup test and bypass the RoomProgress update on ownership. A retained RTS or unrelated datum could fit.
* [File $1D580](source/game.asm#L17110), CPU $D570 [?, ?,14,15]. Both decimal digits are stored. The equipment phases start at one and select later handlers. An unrelated RTS and a scalar are both possible.

The [independent comparison](../analysis/redirect/r3-boundaries/review.md) excluded inferred returns. Its one-byte controls favor terminators by construction. Reopen for a matching functional layout, supported entry or consumer. No new test identified. RecoveryPhaseReturn, PatrolSetupReturn, PauseSetupReturn and JumpToAudioToken retain their static interpretations without a known entry.

## Semantic limits

Actor names describe motion, slot ownership and observed effects. Most types have no independent character identification. Supply numbering is by counter order. Several overlapping zero-page and object fields carry different roles in room, player, audio and menu code. Mode-specific aliases preserve those identities where the role is clear. The names do not establish that every statically supported dispatch choice occurs in natural play.

Pattern lists specify source pair, transfer order and decoded length. Shared streams take their names from the first referring list. Exact pictorial content, map and audio subdivisions, all theme names, and the purpose of the three bytes between room exit paths remain open. Generic data notes use the reference and boundary checks in analysis/pass1/annotate.py and gapcheck.py. No new structural role was assigned by commentary.
