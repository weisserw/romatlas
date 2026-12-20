# Pass-003 editorial acceptance

The [inventory](review.json) retains the 603 classified regions and six unresolved spans. All 976 unit records retain review credit. I checked source-relative citations against physical region markers and gap boundaries, checked unit definitions and verified that internal unit references lead to their labels. The [audit](audit.json) found no address-like definitions. The frozen comparison and classification were unchanged.

## Targeted revisions

In [game.asm](source/game.asm), TickKind48 selects a direction with the low two bits of its rotated angle. Its eight-byte stride and ApplyPairOffset's independent sign extensions establish four signed X,Y byte pairs per direction at PartOffsets (line 10960). PartFrames supplies CHR choices. TickKind50 instead uses little-endian word pairs for its shot origin at DirectionSteps (11145).

ActorCurve (7366) and RiseCurve (12126) supply elevation samples. The former ends in $FF and advances the state. The latter ends in $80 and triggers aimed fire. TickKind72 adds PhaseAngleSteps (11770) to the angle and advances the phase on carry. TickKind73 uses ChildMotionScales (11866) for movement. These two names replace SpawnWeights and SpawnDistances in the source, aliases and review.

The [redirect review](../analysis/redirect/r3a/report.md) supports retaining the [six gaps](uncertainties.md). Nine bytes remain unknown. The reviewed source is ready for reading. Whole-ROM classification remains incomplete.

The final audit rebuilt all 262,160 bytes identically and refreshed [reading-after.asm](reading-after.asm). The [verification](verification.json) records the ROM and source hashes.
