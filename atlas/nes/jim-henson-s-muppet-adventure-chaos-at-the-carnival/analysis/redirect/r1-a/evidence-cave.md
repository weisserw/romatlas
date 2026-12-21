# Cave (8K banks 10/11, PRG context [10,11,14,15]) - static redirect evidence

Scope: every unknown range of pass-001b in physical 81936..98320 except the music streams
89059..91269. Result: 84 items in proposals-cave.json, 5181 unknown bytes covered; 5 one-byte
residuals (lone RTS bytes). Coverage check: every unknown byte in the area outside the music
range is in an item or a residual; items don't overlap each other; every item's neighbours
are classified regions, other items, or the music range.

## Method
- Scratch scripts: scratch/cave/h.py (cpu<->phys for pair 5, map lookup, instruction-boundary
  test by linear decode from the start of the containing Code region), xref.py (all abs/rel
  operands of Code in banks 10/11/14/15 that land in unknown cave ranges), gen.py (writes the
  proposals, computes unknown_bytes/conflicts, coverage and overlap checks).
- Consumers came from commentary/source/bank10.asm/bank11.asm/bank15.asm, re-checked against
  ROM bytes with d6502.py. Immediate pointer pairs (#</#>) were found by grepping the asm, plus a raw
  byte search (lda #lo near lda #hi, and raw little-endian words) over banks 10/11/14/15
  for every unreferenced candidate. Nothing was found for any item marked "unreferenced".
- No branch/JMP/JSR from established code lands in any unknown range (xref.py). Only
  indexed data reads do, and each one is cited in its item.

## Handler word lists (Cave_TypeHandlerLists, 21 words at $8289)
Consumer: Cave_RunObjectHandler $876B: x=objType*2 -> lda $8289,x/$828A,x -> srcPtr; y=objState*2;
(srcPtr),y -> auxPtr; jmp (auxPtr). The 21-entry count is fixed by the literal bases of the
following per-type tables ($82B3,$82C8,$82DD,$8331,$8346,$8370), spaced by exactly 21 x the
record size. Each list was decoded word by word. Every word lands on an instruction boundary
of established Code (or of code proposed here), and the first word that doesn't is exactly the
start of the next object. In every case that next object is Code, the next list, or proposed code:
type0 $89C7 x3, type20 $8A3B x4, type16 $8AB8 x7, type17 $8B20 x5, type19 $8CC9 x5,
type1 $8DF0 x15 (word 8 = 0), type2 $92B0 x12, type3 $9509 x3, type18 $9560 x6, type4 $964D x5,
type5 $96E7 x9, type6 $9785 x9, type7 $9823 x9, type15 $9887 x9, type8 $9899 x9, type9 $991F x9,
type10 $9982 x5, types11-14 $99D7 x9. Unreferenced list of the same shape: $8C33 x9.

## Motion templates
Cave_ApplyMotionTemplate ($87FA) reads bytes 0-1 (sprite layout) and 8-15 (4 x 16-bit motion).
Referenced through #</#> immediates: Zero $87BF (18 bytes, ends at Code), Blank $89E7, FinalBoss $8B47,
PlayerShot $8DBB, BossShot $963A. Unreferenced: $96D4 and $9810. All 19-byte ones share
[word, 01|3F, 00, 00, 20|40|C0, 00, 40|C0, 11 x 00] and each is followed at +19 by an established
object (layout/handler/list). Every sprite word is a layout record start (Blank -> $89FA, the
7-byte layout right after it). Bytes 2-7 and 16-18 have no reader in this pair.

## Bank 10 table region 82577..83635
OamSlotIndexArena (cpx #8 copy loop), TypeHandlerLists, HitWidth/HitHeight (21 each),
TypePalettes (21x4; slot byte 0/4-7, colours <= $39), TouchValue (21; $00/$01/$FF),
TypeSpriteLayouts (21 words; non-zero ones are layout record starts), RoomSpawnTables.
Rejected commentary detail: the room pointer table has 30 words, not 31. Word 30 would be $00FF, and
$83AC.. tiles as 3-byte [FF 00 00] records. The 30 pointers are spaced exactly 24 apart ($83EB..$868B;
$83EB is shared by rooms 25, 27 and 28). The rest, 82876..83635, is 253 spawn records [type, Y/4, X/4] (types 0-19 or $FF),
read by Cave_SpawnObjectFromTable at 3*slot (slot<8). $83AC-$83EA and the table at $865B have
no pointer. The arena only incs spawnGroup without re-reading this table.

## Other bank 10 data
Each byte table is bounded by its index domain and/or the next established object: ModeStepTable
(7 words, modeStep 0-6, ends at its entry-6 target $8025), PauseStepTable (5), RumbleNoiseSteps
(state*4, 4 states -> 16), FinalBossFrames (objXPos&6 -> 4 words), PlayerShotFrames (workC<=2 ->
3 words), PlayerShotFrameTimers (3 bytes up to the type-1 list; y=2*workC reads into the list:
quirk), PlayerXVelocities (6 words), PlayerPoseSprites (6), PlayerPoseHitPoints (10 bytes up to
the type-2 list; pose 5 reads into the list: quirk), PushBossPoseSprites/Boxes (5 poses),
BossShotXVelocities (y=0/2), SlotRespawnDelays (slot 0-7), Two/Carrier/Bobber/Diver frames
(2 words each by index masks), WalkerFrames (3 words, index 0/2 only; $B106 is still a real layout,
the type-9 default). 88528..88536 is an unreferenced copy of the delays; byte $14 is not a valid opcode.

## Code proposals (all decode exactly, tile with no gaps, no undocumented opcodes, every branch internal,
every JSR/JMP target an instruction boundary in Code: $D112 StartMusicChannel, $E73F
BuildRowBuffer, $8A82, $88B0, $8932, $883C, $8F97, $8FC3, $8ED7, $8EFF, $885A, $9186, $9AE5, $927B)
- Referenced: $8E0E-$8E88 (type-1 states 12-14), $8FDF-$909C (type-1 states 3-7,9,11; every entry
  is preceded by an RTS), $927B-$9299 (called by jsr at $900B inside the latter).
- Unreferenced (static only): $811E, $81D4/$81D7, $871F, $8A01, $8AAF, $93D1, $96BC, $98F5, $9A9B,
  $A484, $A495, $A561, $A5EC/$A601. Each one starts right after an RTS/JMP or a data object, so code
  can't fall into it.

## 91644..91698: code vs "Data; Observed"
$A5EC-$A60B decodes as two complete routines (row twin of Cave_DrawScrollColumn ending in jsr
BuildRowBuffer/rts at $A600; clear 64-byte attrShadow at $A601-$A60B), with an RTS before $A5EC and
Cave_HudPlacementList (immediate $A60C) right after. The existing observed "reads" of
$A600-$A603, $A605-$A609 and $A60B are explained by NMOS 6502 page-crossing dummy reads.
LoadPlacedBlock/BuildColumnBuffer/BuildRowBuffer use lda (placementPtr),y. With placementPtr = $A6FF
(Cave_FirstRoomPlacement) and y>=1, the effective address $A7xx crosses the page, so the CPU first reads
$A6xx. The observed/unobserved pattern of $A600-$A60B matches the observed/unobserved pattern of
the room-0 list bytes $A700-$A70B exactly ($A604/$A60A unobserved <-> $A704/$A70A unobserved).
Decision: Code 91644..91676 (medium, unreferenced). This conflicts with the existing Data regions 91664..91668,
91669..91674 and byte 91675. One bounded trace would confirm it: the reads at $A6xx should happen
only on page-crossing (placementPtr),y accesses.

## Bank 11 data layout
- HUD list $A60C-$A621 (7 records + $FF), then 3 x $FF filler (91698..91701; $FF is not code).
- Cave_RoomExitTable $A625: x=spawnGroup*4+caveExitIndex. Max value 32, so 33 rows, ending exactly at the
  literal base $A6A9.
- Cave_RoomPlacementLists $A6A9: 43 words, ending exactly at the lowest target $A6FF.
- Placement lists $A6FF-$A924: 16 lists (15 pointer targets plus the unreferenced $A8D9). They tile
  contiguously, with extra $FF pads ($A724-6, $A796, $A7B6, $A7F5, $A815, $A8F8, $A924). blockIds used: 4,5,6,8,10-13.
- Cave_BlockDefs $A925: 14 records (max blockId 13). All map pointers are map record starts, and a
  15th record would point at $2030.
- 92525..92541: Cave_PaletteSets base $A95E. Only bytes 4k+0..2 (k=0-2) are read. $A95D and
  $A969-$A96C have no reader but are colour-range bytes. Ends at observed Code $A96D.
- Sprite layouts $AA41-$B22F: 49 records [n, ptr, n x 4]. The chain ends exactly at $B230. 47 records
  carry a self-pointer (rec+3); $B078/$B0BB repeat the previous record's pointer. 35 distinct
  referenced pointers, all record starts; 13 records are unreferenced (listed in the item).
- Block tile maps $B230-$B45B: 13 records [rows, cols, tiles]. The chain ends exactly at Cave_BgChrTiles
  $B45C. $B459 (1x1) is unreferenced.
- $A475 record [$A47D,$204A,0,0] + "battle",0: the word points exactly at the string, and the string
  bytes include undefined opcodes. Unreferenced.
- $A55D/$A56D 4-byte OAM entries: the first is read by $A551 (x=3..0), the second only by the
  unreferenced twin $A561.

## Residuals
84400, 84426, 84437 ($89A0/$89BA/$89C5, after jmp $896D in the sprite drawer), 86326 ($9126,
after jmp $91D3), 88593 ($9A01, after jmp $8C6A). Each is a lone $60 with no reference. The JMP+RTS
idiom occurs ROM-wide (banks 0/4/6/8/12/14/15); in banks 14/15 and 6 the RTS after a JMP is
classified Code (Observed or Static). Per policy a lone return opcode is not enough by itself, so these are left for a
consistent ROM-wide decision.

## Conflicts reported
- Existing Data Observed 91664..91668, 91669..91674 and the first byte of 91675..91698 are code
  bytes (see above). The HUD list really starts at 91676.
- Commentary "31 room pointers" -> 30.
