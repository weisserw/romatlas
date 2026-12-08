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
  internal record boundaries inside SpritePieceGfx, the BgAnimData frame
  records/tile bytes and the CHR streams are not labelled (round 6 added
  labels for all walked actor states, animation lists, frame records and
  descriptor-placed BgAnim lists).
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

## Round 4 (pass-004 map; L-028 bank-5 split, L-029/L-030 evidence, L-031 provenance)
- Bank-6 links: a natural title-to-level-0 run (R03A-S1) read $81E2/$81EA,
  $8798 and $BE93 in bank 6, so the round-3 "not read" note no longer
  applies. $977D/$980E, the PpuRowData rows and the fixed-bank actor-state
  pointers remain the default-bank-6 assumption.
- Bank 5 $8878-$887B and $8886-$8889: spot-format records with no known
  reader; whether they are unused is not established.
- Bank 6 $825F-$840F (433 bytes): tile-number-like data with no consumer
  found. Earlier notes (and the map's L-030 evidence text for region
  98802) describe it as the level descriptors' lists, but walking all seven
  descriptors shows their lists are in the fixed bank ($FEC9-$FF61) and
  at $84E4/$8514. Question for redirect.
- The 71 L-031 regions were executed only in artificial scenarios
  (R03A-S2/S3/S4); their region notes say so.
- Actor states are labelled where a spawn operand names them (53 roots:
  ActorState_xxxx by address, 8 role names from documented spawners);
  successor states, animation lists, frame records and sprite pieces stay
  documented by range. Background-object animation lists created by bank-4
  events are labelled BgAnim_xxxx (25); lists reached only from level
  descriptors are not.
- Corrections: ThrowDagger's slot limit was described backwards (weapon
  level 0 allows three daggers, level 2 one); the dagger sprite set is
  chosen by DaggerSlots+9 (weapon level), not +8; Svc_SpawnActor's push
  order is low byte first.
- Local labels: 361 keep systematic mechanical names (about 160 of them
  _If/_Join/_Alt/_Read/_Set/_Call; the rest _HiByteDone, _Return, _WaitNmi,
  _Loop_N, _CompareDone, _AddSignedOffset, which describe exact mechanics).

## Round 5 (pass-005 map; L-032 bank-6 split, L-033 Hit28 realignment, L-034)
- Supersedes the round-4 entries for bank 5 $8878/$8886 and bank 6
  $825F-$840F. Hit28Spots entries are [VRAM, X limit] starting at the
  labels ($887A, $8888); only the 2-byte words $8878-$8879 and $8886-$8887
  have no known reader. $825F-$840F holds the per-level item reveal/collect
  quad tables (consumer DrawItemTiles via CollectItem/RevealItem) and the
  level-1 strip rows (Level1ColumnUpdate/2, bank 6 seen only in an
  artificial level-1 warp). Unreferenced quad slots and the gaps $82AF-$82B4,
  $82C5-$82CA, $82FD-$8304, $8391-$8398, $83FD-$8403 and bank 4 $92E0-$92E1
  have no known reader; they are not claimed unused.
- The level-5 map hit record list ($A0EE) has no zero type byte before the
  level-6 list ($A245 holds $FF $FF). Round 6 (L-035, from redirect r05-a):
  FindHitRecord does reach it once CameraX is past 624 and tests it as a
  type-$FF record with X = $81FF, which can never match; reads were seen
  only in an artificial boss-room run (rw_l5boss.json). It acts as an end
  marker; natural reads are not recorded.
- Game meaning of the level-1 strips (a 2-tile column growing to 7 rows
  and shrinking, alternating two tile sets) is not established.
- Local labels: 177 more systematic names replaced (sound driver, options,
  name entry, high score, level-0 event, column streamer, TrackBButton,
  etc.). About 210 mechanical names remain, all exact mechanics
  (_HiByteDone, _Return, _WaitNmi, _CompareDone, _AddSignedOffset, single
  _Loop per routine) with no open _If/_Join/_Alt/_Read placeholders.

## Round 6 (pass-006)

- Two-player alternation was visited naturally (R05A-S2). The swap-back
  tail of DirkDeathRestart ($D642-$D649) and the options music-on path
  ($DC98-$DCA4) stay Static: no natural run executed them.
- HubExitLo/Hi entries 4-7 point at code ($F5B3); the stored HubExitIndex
  values (0-3, 5) suggest they are never used, but this is not proven.
- LiftStepsLvl2's first pair overlaps LiftSounds entries 3-4 and is skipped
  because StartLiftMechanism sets LiftState = $FF.
- Local labels: 13 more renamed (the _AddSignedOffset labels, which are the
  non-negative side, are now _AddPositiveX/Y/...; HighScoreScreen_NormalColor
  was the highlight branch and is now _HighlightRow). About 200 remaining
  _HiByteDone/_Return/_WaitNmi/_CompareDone/_Loop names are kept as
  documented exact-mechanics conventions (see the file header).
- LoadLevel's checkpoint records are 9 bytes (the old "8-byte" wording was
  wrong; the code steps by 1 + 8).

## Round 7 / final acceptance (pass-007; L-037 annotation-only)

- Supersedes the round-2 "reduced-confidence" entries for bank 6
  $B7C2-$B7E1 and $B962-$B981. $B962-$B981 lies in ActorAnim_B95E/B971,
  used by level-2 enemy states spawned through SpawnRandomEnemy_10_13 (map
  confidence 0.9). $B7C2-$B7E1 lies in ActorAnim_B781 ($B781-$B7F3), the
  list of the state records ActorState_B07B/B081 inside the ActorState_B075
  block. No reference to $B07B/$B081 was found, so their natural use is
  unknown (map confidence 0.8).
- Further unrooted states: the chain ActorState_B35D -> B36B -> B379 has no
  spawner or pointer reference (only state successor fields and coincidental
  words in generic data). AnimTail_B625 (step + $FF) has no reference. All
  of these stay generic data; no classification depends on their use.
