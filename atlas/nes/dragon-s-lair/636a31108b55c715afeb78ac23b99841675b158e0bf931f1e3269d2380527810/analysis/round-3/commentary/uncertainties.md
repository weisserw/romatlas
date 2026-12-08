# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1
- Fixed-bank tables at $8798/$977D/$980E/$989F/$9997/$BE93/$BE9C/$BEC5/$81E2/
  $81EA are linked to bank 6 on the static assumption that the default bank 6
  is mapped (MapBank6 restores it after every temporary switch). Not proven by
  observed data reads.
- DirkControl/DirkHitFlagsB bit meanings beyond the joypad mapping (bits 0-5
  of DirkControl) are mechanical only; they feed the actor state transitions.
- WeaponLevel, SpecialCharges, LevelGoalFlag, the lift mechanism (F447/F487),
  the class-$28/$30 hit handlers and the level-0 "drawbridge" reading are
  tentative interpretations, marked as such in the source.
- Banks 0-2 contents: CHR descriptor evidence for banks 1-4 (VramBlockTable)
  and bank 2 column data; bank 0 as raw sprite tiles is unconfirmed.
- Unknown ranges with code-like decodes and consumer evidence: bank 3
  $8472-$8491, bank 4 $A577-$A59F, fixed $C156-$C15F and $D0DA-$D0F8, bank 5
  $8989-$8A68 (leads L-008..L-011). Commentary does not reclassify them.

## Round 2 (pass-002 map; 0 unknown bytes)
- Round-1 "unknown range" items are resolved by pass-002 classification; the
  bank-0 sprite-tile reading is now consumer-anchored (L-018), banks 1-4 CHR
  blocks follow the VramBlockTable stream walk (L-012).
- Reduced-confidence pattern/position-only data, marked as such in source
  region notes: bank 4 $83D7 and $8F87-$8F88; bank 5 $8989-$898B,
  $B669-$B688, $B6C9-$B6E8, $BFC9-$BFFF (stale copy); bank 6 $B7C2-$B7E1,
  $B962-$B981, $BFE2-$BFFF (stale copy); fixed $FFF8-$FFF9. The bank-3
  $848B-$8491 code fall-in (SndSetTimerAdvance) is position/decode only.
- Unreferenced Static routines (SndCmd64 use by songs unchecked,
  SndSetTimerAdvance, ScriptStepD, Lvl2Event_Unlisted86F8/870B, DisableNmi,
  DeactivateAllActors): mechanics documented; natural entry unknown.
- Structure extents in banks 0-6 (column lists/strips/attributes, CHR blocks,
  BG-object tables, sprite pieces, attribute tables, actor state graph) are
  static walker results (analysis/redirect/r01-a/*_walk.py), not observed reads;
  internal record boundaries inside BgAnimData, SpritePieceGfx and
  ActorStateGraph are not labelled.
- Game meaning still open: TileHitCounters ($0581-$05E4, count 5 per tile),
  $0547 (written $FF at level setup, no reader), Flag032A reader, ThrowCostAccum
  as an energy cost (mechanics exact, design intent inferred).

## Round 3 (pass-003 map; provenance-only changes)
- Bank-6 links: observed reads confirm bank 6 for $989F/$9997 (EnemyFramePtr)
  and $BE9C/$BEC5 (HitboxPtr). $8798, $BE93 and $81E2/$81EA were not read in
  the traced windows; $977D/$980E, the PpuRowData rows and the actor-state
  pointers used from the fixed bank remain the default-bank-6 assumption.
- SndCmd64_GotoPattern is the song loop (all channels of songs 1-7 end with
  it; natural fetch). SndSetTimerAdvance ($848B) still has no entry.
- TileHitCounters: per-tile counters of the class-$28 spots, seen counting
  down on the level-0 drawbridge planks; the zero-counter "blocked" branch
  ($C77C, Hit_Class28_TileExhausted) has not been fetched. Its game meaning
  (plank breaks/stops being walkable) is inferred.
- $0547: written $FF at level setup; no reader statically or in a natural
  level-0 trace.
- Regions upgraded by L-025 were executed only in artificial (RAM-patched)
  scenarios; their region notes say so. Natural reachability is unchanged.
- New record labels (round 3): Hit28SpotsLevel0/Other, LevelDesc0-7, hub
  layout rows, PpuRowData rows, dagger sprite pieces, step lists at
  $871E-$8747/$9332-$934E/$939F-$93AE, option tiles, GoldBigTile. The
  Hit28SpotsOther list (64 records) ends with $FFFF at bank 5 $898A, inside
  the reduced-confidence window $8989-$898B (question for redirect).
- $AAB5-$AAC2 (bank 4) is ASCII "directory not " (build leftover).
- Remaining unlabelled records: actor states inside ActorStateGraph
  (~150 state-pointer immediates stay numeric, each documented in prose),
  frame records in ActorFrameRecords, sprite pieces in SpritePieceGfx,
  music/sfx stream events, CHR block internals, level-descriptor sublists.
- Local branch labels are systematic (Routine_Suffix) for ~570 of 693;
  about 124 got hand-chosen names. Systematic names describe the mechanical
  condition/join, not game meaning.
