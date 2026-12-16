# Round 4 — commentary handoff

Status: **done.** Commentary is complete for all currently classified source. The final editorial audit is
still reserved for acceptance.

Map: pass-004, 100.00% classified (131088 / 131088 bytes), 0 unknown. Commentary made no classification change.

## Baseline and carry-over
- The map changed since commentary-004 (pass-003 → pass-004). I copied the whole round-3 commentary tree to
  analysis/round-3/commentary/ and checked it with `diff -r` (identical).
- I prepared a fresh baseline from pass-004 with `commentary.py prepare` (1040 scaffold entries) and restored
  tools/, progress.md and uncertainties.md from the preserved copy.
- Names and notes carry over by bank:address and physical offset. The first regeneration differed from the
  round-3 source only in region headers/.org markers and the bank-5 $8869-$898B split. Only one region note
  could no longer be placed (R 84377, the old 3-byte window); I retired it. I checked the carried docs on the
  split routines (for example ScriptStepC/ScriptStepD at $8134-$815C): they still sit on the same
  instructions, and no carried note contradicts the new provenance.
- To regenerate: run `gen_b4.py`, `gen_states.py`, `gen_bganim.py`, `gen_ramptr.py` and `gen_sound.py`, then
  `annotate.py` and `gen_review.py` (all in commentary/tools/). Then run `commentary.py verify .` and
  `commentary.py read .`.

## Changes (notes 69-73)
- **L-028.**
  - ScoreDigitColumns is documented. Index 0-4 are player 1's score digits, 5-9 the gold/lives digits and
    10-14 player 2's score digits. I checked this against the +10 index path in UpdateScoreDisplay.
  - $8878-$887B and $8886-$8889 have region notes as unreferenced spot-format records: no known reader, not
    claimed unused.
  - The old "5E 23 FF FF" note is removed.
- **L-029.** The source header, 05_bankctx, PlayLevelMusic and LoadLevel now cite the natural R03A-S1 bank-6
  reads for $81E2/$81EA, $8798 and $BE93. Bank 6 for $977D/$980E is still an assumption.
- **L-031.** Each of the 71 artificial-only Observed pieces has the note "observed only in artificial
  R03A-S2/S3/S4; natural reachability not shown".
- **Actor-state operands.** 116 operands are now symbolic. This covers bank-4 Svc_SpawnActor pushes, the
  SpawnRandomEnemy_10_13 Y:X arguments, Svc_ResetActorState SrcPtr and the fixed-bank lift spawn.
  - 53 root states are labelled inside ActorStateGraph, each with a note giving its spawners, type and HP.
  - Most root states are named ActorState_xxxx by address. 8 have role names: LiftActorState,
    Lvl0GuardianState, Lvl0GuardianShotState, Lvl2FinalFoeA/BState, Lvl3BossState and
    Lvl6Left/RightPlatformState.
  - The Svc_SpawnActor doc had the push order wrong. It now says low byte first.
- **Background objects.** All 49 Svc_CreateBgObject calls now reference one of 25 bank-5 lists by label
  (BgAnim_xxxx). Each list's note gives its creators, slot and X/Y.
- **RAM block pointers.** 25 lo/hi pairs are now symbolic (Actors, a new DirkBlock constant, BgTileQueue/Data,
  ObjHitRecords, DaggerSlots, TileUploadBuf, SpritePieceList, ScriptPtrA).
- **Sound records.** 137 labels: Song0-8 channel sequences (Pulse1/Pulse2/Triangle/Noise), Pattern00-45,
  Instrument00-22 and Sfx00-32.
- **Local labels.** 179 mechanical names now have game or mechanics names. Examples:
  - NMI_BgUpdates_AttrPatch
  - StartAnimationStep_NextAttackStep
  - CollectItem_Type5Life
  - ThrowDagger_TrySlot2
  - UpdateDaggers_ApplyGravity
  - ThiefEvent_SpawnThief
  - Hit_Class30_StartTileAnim
  - LoadLevel_UseCheckpoint
- **Corrections.**
  - ThrowDagger: the slot limit was documented backwards. Weapon level 0 allows three daggers in flight,
    level 1 two, level 2 one.
  - Dagger sprite set: it is chosen by DaggerSlots+9 (weapon level), not +8.
  - UpdateDaggers: the doc is rewritten.
  - LevelDesc0: the descriptor format is now spelled out. Its lists are in the fixed bank
    ($FEC9-$FF61), not after the descriptors.

## Verification
- `commentary.py verify .`: ok, byte_identical=true. game.asm sha256 is
  9549b201163452f7514d1496c0f07d4909071775411bc1268ce2e25a63e1dd38.
- `commentary.py read .`: ok. reading-after.asm was refreshed (22457 lines).
- `python3 run.py checkpoint commentary-005`: ok, byte_identical=true. The outputs are maps/commentary-005.json
  and generated/commentary-005, with map sha256 365dc240..., identical to pass-004.
- input/game.nes is unchanged (sha256 636a3110...).
- review.json:
  - Scaffold entries: 1040 reviewed (Code 848, Data 192).
  - Units: 1147 reviewed.
  - editorial_audit: still pending.

## Scope and readability assessment
Covered: **yes.** All classified source is commented with consistent symbols, and the pass-004 changes are
applied.

Remaining editorial items for the final audit (none block the handoff):
1. 361 local labels keep systematic names.
   - About 160 are _If/_Join/_Alt/_Read/_Set/_Call. They are concentrated in bank-4 level handlers, the
     sound driver, the options and name-entry screens and TrackBButton, where the game meaning is unclear.
   - The rest are exact mechanics names (_HiByteDone, _Return, _WaitNmi, _Loop_N, _CompareDone).
2. These are still documented by range only:
   - successor states and animation lists inside ActorStateGraph;
   - ActorFrameRecords and SpritePieceGfx;
   - BgAnim lists reached only from level descriptors;
   - CHR block internals.
3. Two raw RAM operands remain, both commented.

## Questions for redirect
- **Bank 6 $825F-$840F (433 bytes, inside region 98802).** These bytes look like tile numbers, but no consumer
  was found.
  - I walked all seven level descriptors: they end at $825E, and their lists are in the fixed bank
    ($FEC9-$FF61) and at $84E4/$8514.
  - The map's L-030 evidence for region 98802 says the region holds "the lists they point to". That text is
    wrong and should be corrected.
  - Suggested checks: a bank-6 read watch over $825F-$840F in natural runs of every level, plus a pointer scan
    of banks 4-7 for words in that range.
- **Bank 5 $8878/$8886.** No reader is known. A read watch in level-0 and other-level runs could confirm or
  rule out an unused role.
- **Still open:** the StepList_8742 loader and natural entry for the unreferenced Static routines.

Toolkit: no toolkit issues found (analysis/toolkit-issues.md unchanged).
