# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 001 reviewed mechanics

- Reset uses Y before assigning it while clearing RAM. The listing preserves this detail; do not substitute a textbook clear loop or assume all page-zero bytes are cleared.
- Actor storage is 64 arrays of eight slots. MoveActorByVelocity clears indexed movement markers but stores nonzero movement at unindexed $0460/$0468. This is the exact operand behavior, not an inferred toolkit error.
- Scene transitions require graphics timing and dependent state. TryPlayerVerticalSceneExit at CPU $B948 and its positive-ID path $B986 suppress rendering, wait a frame, hide sprites, invoke the alternate scene initializer, rebuild HUD, wait around mask restoration, then reinitialize actors. Compare this contract with the failed arbitrary-timing area shortcuts in disassembly-001. No new gameplay or structural claim is made here.
- Sound cue numbers have functional wrapper names. Individual music/effect names remain unresolved; IDs below six are also kept in current/previous cue storage.
- Scene descriptors are five-byte RAM records uploaded through the PPU. Their runtime addresses are not physical PRG identities. Location names, full safe transition prerequisites, protected-group display meanings and many actor flag purposes remain unresolved.
- All 74 structural Unknown ranges retain raw inclusion plus local boundary notes. Some sit at known consumer tables, but commentary does not promote them or manufacture code entries. CHR data mixes graphics and uploaded initialization records; exact subdivisions remain unresolved.

## Final focused review

The third actor inline pointer is $CBDE, verified from physical bytes $004B8D-$004B93 (`83 cb c9 cb de cb`). Earlier disassembly prose/internal evidence says $CBFE; that is a historical transcription defect. Current source and commentary use the corrected pointer while retaining the frozen structural/evidence records. See the appended C001-INLINE correction in analysis/investigation.md.

At CPU $F871-$F879 the sound rest path returns through BPL only for a nonnegative baseline control value. A negative value would fall through into the accepted command-pointer data. The source calls out this unsupported fallthrough explicitly. A bounded redirect check can identify which legitimate streams/rest states establish the control sign; no speculative reclassification was made.

Many scene/room/reward/animation IDs, protected-group display-counter names and audio cue/track names remain mechanical identifiers. Shared scratch and motion-script fields change roles by caller. Comments state exact transfers, masks, loop formats and caller preconditions without claiming the original authors' intent or natural reachability. These unresolved meanings are explained source limitations, not unreviewed source gaps.
