# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 001 reviewed mechanics

- Reset uses Y before assigning it while clearing RAM. The listing preserves this detail; do not substitute a textbook clear loop or assume all page-zero bytes are cleared.
- Actor storage is 64 arrays of eight slots. MoveActorByVelocity clears indexed movement markers but stores nonzero movement at unindexed $0460/$0468. This is the exact operand behavior, not an inferred toolkit error.
- Scene transitions require graphics timing and dependent state. TryPlayerVerticalSceneExit at CPU $B948 and its positive-ID path $B986 suppress rendering, wait a frame, hide sprites, invoke the alternate scene initializer, rebuild HUD, wait around mask restoration, then reinitialize actors. Compare this contract with the failed arbitrary-timing area shortcuts in disassembly-001. No new gameplay or structural claim is made here.
- Sound cue numbers have functional wrapper names. Individual music/effect names remain unresolved; IDs below six are also kept in current/previous cue storage.
- Scene descriptors are five-byte RAM records uploaded through the PPU. Their runtime addresses are not physical PRG identities. Location names, full safe transition prerequisites, protected-group display meanings and many actor flag purposes remain unresolved.
- Round 002 classified the former gaps using independent code/data contracts. Physical $0431:$0432 / CPU $8421, byte $60, is now Manual generic Data solely under the explicit user fallback; return stub versus literal remains unresolved and non-code is not independently proven. CHR data mixes graphics and uploaded initialization records; exact subdivisions remain unresolved.

## Final focused review

The third actor inline pointer is $CBDE, verified from physical bytes $004B8D-$004B93 (`83 cb c9 cb de cb`). Earlier disassembly prose/internal evidence says $CBFE; that is a historical transcription defect. Current source and commentary use the corrected pointer while retaining the frozen structural/evidence records. See the appended C001-INLINE correction in analysis/investigation.md.

At CPU $F871-$F879, LDX AudioRegisterOffset replaces N/Z before the BPL; STA preserves those flags. The channel scan computes offsets 0,4,8,12, so the branch returns to note commit under the established scan contract regardless of the control byte sign. The prior baseline-control warning was incorrect; its history is preserved under analysis/round-002/commentary-001. F87B command pointers remain Data. See analysis/redirect/round001/rest-sign-review.md.

Many scene/room/reward/animation IDs, protected-group display-counter names and audio cue/track names remain mechanical identifiers. Shared scratch and motion-script fields change roles by caller. Comments state exact transfers, masks, loop formats and caller preconditions without claiming the original authors' intent or natural reachability. These unresolved meanings are explained source limitations, not unreviewed source gaps.

## Round 002 localized limitations

CF03 is an eight-byte lookup. CEDE:CEEE clamps the loaded counter to 0..7, stores and increments the memory counter, then TAY transfers unchanged A. Thus the table index is 0..7; the historical data-inspection.md claim of an index-eight alias into CF0B is incorrect. No classification change follows.

The standalone decimal adder, auxiliary queue wrapper, Select toggle, selector-zero motion wrapper, slot-two state clear and Y-distance helper have established static contracts, with natural callers unresolved. The ending/restart and later-area timing contracts were demonstrated in saved artificial scenarios; this does not establish natural victory. Mixed world/animation/room data have explained consumers and bounds, while precise internal ownership, unused IDs and original layout remain unresolved.
