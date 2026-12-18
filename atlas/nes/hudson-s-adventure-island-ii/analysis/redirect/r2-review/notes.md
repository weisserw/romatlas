# Redirect r2-review

Input: generated/pass-002 (100% classified) and commentary/source (sha256 c1d52f55...). Nothing in the map, state, commentary, ROM or toolkit was changed.
Reviewer: a separate redirect worker, not the author of the commentary.

## Questions and methods

| Question | Method | Stop condition |
|---|---|---|
| Is the commentary right where only its author has reviewed it? | Seeded samples, measured claims | Samples read, errors followed to their whole class |
| Can a weak classification be refuted? | classcheck.py on ROM bytes | One pass over all regions |
| Ids 28, 2E, 38, land form of 55, flag $20 | Pictures in motion, list of flag writers | One run each |

## 1. Second read

Routines: sample.py, seed 0x52320, 12 per bank A-F, probability by length: 72 of 624 routines with six or more instructions, 3456 of 16022 instructions.
The code was read first with comments, own name and local label names hidden. Names of called routines and RAM were visible, so the reading is not fully blind.

| Set | Read | Material errors | Minor |
|---|---|---|---|
| Sampled routines | 72 | 1 (StepTrappedCircle) | 3 (HatchEgg eggplant time, UpdateHud, UpdateObjects) |
| Other routines with numbers in the comment | about 70 | 0 | 0 |
| Sampled objects (objsample.py, 25 of 163) | 25 | 0 | 1 (2B) |
| Remaining object descriptions, compared with their scripts | 138 | 5 (1F with 20, 21, 24, 2C, 50) | 22, 09, 76, 38, 55, 79, 6F |
| Sampled tables with their readers (tabsample.py, 30 of 220) | 30 | 0 | 0 |

The object errors share a cause: the names came from pictures, and the scripts were not compared one by one. MoveForward 0 ends the turn without moving,
so an object with FollowPath and MoveForward 0 bobs in place. That class is now complete: all descriptions of ids 00-A2 were compared with the scripts.
Pictures of these objects were not judged again. Every item: [corrections.json](corrections.json).

## 2. Runtime checks

checks.py runs from scratch/ig.snap with patched RAM; output in [runtime.log](runtime.log). This is artificial state and shows mechanics only.

| Claim | Result |
|---|---|
| One energy unit every 180 frames | Confirmed |
| Eggplant drains five times as fast | Confirmed, 36 frames per unit; stops about 40 frames before its timer ends |
| Fairy protects for 680 frames | Confirmed; she does not circle |
| Stone costs two energy units | Confirmed |
| Apple: 2 units and 50 points; meat: full and 2000; second axe to the stock | Confirmed |
| Stage clear: 100 points per unit | Confirmed |
| A life every 20000 points | Confirmed |
| Top of a jump: ten frames | Confirmed |
| Spring fires at once, rests, is armed by the next own jump | Confirmed |
| Blue shot 4 pixels per frame, gone in frame 18 | Confirmed, 68 pixels |
| Music line kept in the fifth record during an effect; only the jingle runs in pause | Confirmed |
| Bubble and trapped player circle | Refuted: zigzag |
| 21, 24 and 2C travel in a wave | Refuted: x never changes |
| 1F and 20 differ in speed | Refuted: same speed, other wave height |
| Boss stages: no HUD | Confirmed, and energy does not fall with time |
| Green frog croaks, then leaps | Only after the first hit |
| Clam and 38 shoot | Only while the player has the axe |

## 3. Classification

[classcheck.log](classcheck.log), over the whole map:

- 2642 regions without gap or overlap. All 10354 fetched instruction starts lie in code.
- No data region holds a run of three or more instructions that ends in RTS, RTI or JMP and calls the start of a code region.
- 259 absolute accesses to A000-FFFF in code: none reads from a code region. The one exception listed, F:E051, writes the mapper register A000.
- The 28 uncalled or spare entries with confidence 0.85: no JSR, JMP or branch goes to them. Words with the same value are chance matches in level, sprite and sound data,
  except A:B19C and F:E0D7, which are parts of instructions, and the five jumps to F:FFD5, the RTS just before the spare ones.
- Every data record of banks 2, 6, 7, 8 and 9 has a pointer in its bank except headers, the known residues and the song table, which code reads directly.
- D:B0C2, the weakest block: its last 64 bytes (D:B0D1-B110) equal the body of MotionPath0 (C:BE07). This supports data. It is not a swimming curve.
- The fifth demo (3:844E) shares only its run of zeros with demo 1.

No role, boundary or kind was refuted.

## 4. Optional items

- 55: the land form was seen in stages 50 and 54 (captures/elasmosaurus_land.png). Settled.
- 28, 2E, 38: motion seen (captures/ids_28_2E_38.png). Identity stays open. 28 moves like an inchworm. More pictures will not help.
- Flag $20: every located store into ObjFlags was listed. None sets the bit, and it is only cleared. The bit has no effect in the located code. Settled as far as static reading allows.

## Sample

    624 routines eligible; 72 sampled; 3456 of 16022 instructions
    0 A TitleMoveDown 7 line 17394
    1 A FinalWinSub_LoadScene 14 line 19665
    2 A SlideLogoIn 24 line 16903
    3 A AnimateTraveler 12 line 18201
    4 A AnimateBossMarker 17 line 18560
    5 A UpdateTitleObjectSide 17 line 16982
    6 A MapSub_ItemSelect 75 line 18973
    7 A LoadWorldNodes 24 line 18024
    8 A GetNodePosition 19 line 18472
    9 A FinalWinSub_Start 17 line 19692
    10 A MapSub_WaitOnIsland 16 line 18452
    11 A MapSub_LoadIslandMap 11 line 18263
    12 B EndingSub_SetUpSplit 57 line 21144
    13 B AnimateActor 14 line 21495
    14 B ToItemRoom 13 line 23055
    15 B EndingSub_Sail 26 line 21205
    16 B PrintNextCharacter 70 line 23737
    17 B DrawDebugValues 29 line 22528
    18 B TileViewer_LoadScreen 80 line 23288
    19 B StageUpdate_Boss5 16 line 20460
    20 B ItemRoomSub_LoadScene 9 line 21826
    21 B DrawBuildDate 58 line 22620
    22 B StartDebugStage 29 line 22364
    23 B RockArena 36 line 20526
    24 C ScriptOp_ElasmosaurusCompanion 70 line 26538
    25 C ScriptOp_Burst 32 line 26016
    26 C ScriptOp_KnockedOff 51 line 24539
    27 C ScriptOp_Jump 48 line 24608
    28 C ScriptOp_MoveForward 17 line 25620
    29 C ScriptOp_Spring 45 line 25826
    30 C ScriptOp_SpawnAt 19 line 25673
    31 C ScriptOp_WaitForPickup 294 line 24852
    32 C ScriptOp_GotoIfRidden 9 line 24727
    33 C ScriptOp_AddScore 11 line 25475
    34 C ScriptOp_FlySlower 7 line 24328
    35 C ScriptOp_HatchEgg 180 line 25232
    36 D SlowRise 8 line 30447
    37 D BlueAttack 61 line 31353
    38 D ApexStep 34 line 30755
    39 D SwimUp 25 line 30459
    40 D Land 20 line 30797
    41 D PteranodonAir 72 line 31050
    42 D UpdateBlueShot 36 line 31745
    43 D PlayerUpdate 136 line 28060
    44 D SwimOffRight 14 line 29875
    45 D StepTrappedCircle 28 line 29911
    46 D AccelerateRight 37 line 28283
    47 D SkateboardThrowPose 10 line 31334
    48 E UpdateHud 17 line 33093
    49 E LoadStage 262 line 32757
    50 E NextAttrColumn 14 line 34275
    51 E SpawnForHorizontalScroll 102 line 34649
    52 E TestPlayerTile 141 line 32475
    53 E InitObjectFromId 95 line 34915
    54 E QueueLeftColumn 39 line 33926
    55 E DrawDebugPosition 100 line 33433
    56 E FindVerticalSpawnRow 50 line 35028
    57 E UpdateObjects 18 line 35164
    58 E QueueRightColumn 39 line 33880
    59 E AnimateObject 59 line 35200
    60 F FadeSub_OutStep 27 line 39477
    61 F PlaySub_Death 88 line 38880
    62 F FadeSub_InStep 34 line 39425
    63 F GetMetatileTilesPtr 20 line 39702
    64 F DrawScreenLayout 48 line 36281
    65 F SetCollectedBit 31 line 39900
    66 F PlaySub_DeathStart 20 line 38855
    67 F BuildOamFromObjects 52 line 36492
    68 F SoundDriverTick 155 line 36869
    69 F SoundAdvancePtr 11 line 37122
    70 F ApplyObjectVelocity 17 line 37863
    71 F TestObjectOverlap 63 line 39938
