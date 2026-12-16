# r2-a1 static index-domain / extent findings (evidence notes; not a handoff)

All addresses CPU, NROM prg_banks [0,1,2,3]; physical = cpu - $8000 + 16.  Byte dumps via input/game.nes (read-only).

## S1 R3-L2 shared-tail animation sequences (tools/anim_shared.py, tools/r3l2_check.py -> r3l2_sequences.json)
16 starts, each loaded as lda #lo/sta PtrB/lda #hi/sta PtrB+1 and reaching StartAnimSequence ($8334) via bne/jmp
(11 found mechanically by anim_shared.py; E6E0/E6E6 via $E185/$E191 (lda #$FC bne -> clc/adc ObjX/sta ObjX/jsr $8334),
E75C/E77C via $D89B/$D8A8 (jsr ObjFaceRight/ObjFaceLeft, bne/fallthrough to jsr $8334), F2C2/F2C8 via $EE52/$EE45).
Lengths by $FF terminator; every sequence ends exactly at the next proven start or region end:
E6A2(6) | E6E0(6) E6E6(6) E6EC(10) = $E6E0-$E6F5 | E70A(26) | E73E(6) | E75C(14) E76A(18) E77C(14) = $E75C-$E789 |
F27E(4) (tail of $F1E3 region) | F2B6(6) | F2C2(6) F2C8(6) F2CE(10) = $F2C2-$F2D7 | F31A(18) | F366(18) then $F378-$F385 (14, unreferenced).
Unreferenced sequence-shaped remainders stay generic: $E676-$E679, $F2EC-$F2FB (2x8), $F34A-$F357, $F378-$F385.

## S2 LampDarkPalettes $D6BE-$D73D (exact 128)
Task $18 at $D664..: PtrB = #<LampDarkPalettes + BuildingPaletteOffset ((BuildingNum&3)*32, domain 0,32,64,96);
LoadPalette copies 32 bytes (Temp1=$20 -> DrawTileString to $3F00).  4 x 32 = 128 = region, followed by code $D73E.

## S3 $E61D-$E643 player tables (exact decomposition)
- JumpArc reads: PlayerJump y 0..1 (cpy #2) -> +14..+15; JumpPhase2 y 0..6 (cpy #7) -> +0..+6; JumpPhase3 y 0..6 -> +7..+13;
  JumpPhase4 y 0..1 -> +16..+17; PlayerHop y 3,2,1 (lda #3, dec/beq after read) -> JumpArc+18+{3,2,1} = $E630-$E632.
  So $E61D-$E62E (18 bytes) = four jump phases; $E62F (+18, value 02) is never read; HopArc reads $E630-$E632
  ($E632 doubles as CarBobTable[0]).  Off-by-one hop indexing (1..3 instead of 0..2) is an observed property, not a claim of intent.
- CarBobTable $E632-$E639: all three getaway-car loops index with ObjCountdown+7 & 7 -> exactly 8 bytes (00 FE 00 02 00 FE 00 02).
- RiderBitMask (operand base $E633) with X = object 7..11 (ElevRiders bit n = object 7+n) -> effective $E63A-$E63E = 01 02 04 08 10.
- RiderClearMask (operand base $E638) X = 7..11 -> effective $E63F-$E643 = FE FD FB F7 EF.  Block end $E643 exact.
  The map labels CarBobTable(1)/RiderBitMask(5)/RiderClearMask(12) are operand bases, not table extents.

## S4 $F1E3-$F27D enemy tables
- DecisionTimeTable $F1E3-$F1E9: y = min(NmiCounter+1 >> 3, 6) (cpy #6 / ldy #6) -> exactly 7.
- FloorStairLeft $F1EA-$F209 / FloorStairRight $F20A-$F229: y = ObjFloor,x; both bases are consumer operands 32 apart;
  32 entries each, consistent with the 32-floor domain used for the per-floor tables (R2-L5).
- EnemyActionTable $F22A: PtrB = $F22A + (NmiCounter+1 >> 1) (0..127), y = EnemyRandom (x + NmiCounter+1) & 3 ->
  reachable read window $F22A-$F2AC (131 bytes), overlapping EnemyHopArc and the first enemy sequences.  NmiCounter+1 =
  BuildingNum*16 at PlayLife, then +1 per 256 NMIs, so no practical bound below 255.  The 80-byte extent is adjacency only
  and cannot be proven by index domain (negative result; values > 3 act as "turn").
- EnemyHopArc: EnemyHop y = 4..1 -> reads $F27B-$F27E; $F27A (02) unread; $F27E is EnemyStairsAnimRight's loop byte (01).

## S5 $9CA1-$9D61 shaft tables (exact)
- FloorShaftTable: FindShaftAtX row = ObjFloor*5, scan y 0..4 (cpy #5) or until negative; floor domain 0..31 -> 32 x 5 = 160 ($9CA1-$9D40).
- Shaft ids in the table are 0..10; CheckShaftEdge/CenterInCar/@Level map ids >= $0B through ElevLink -> id domain 0..10.
- ShaftXRange $9D41-$9D56 = 11 x 2; ShaftCenterX $9D57-$9D61 = 11.  Three independent domains tile the block exactly to $9D61.

## S6 $D187-$D2B5 shaft/car tile data
- $D187-$D189 lamp row (3 bytes; caller at $D0xx uses Temp0=1 row of 3).
- $D18A-$D193 CarStripPtrs: 5 words indexed by ElevSubTilePx in {0,2,4,6,8} (inc/dec by 2; DrawCarIfVisible runs at 8 before reset).
- $D194-$D19D LinkedCarStripPtrs: same, 5 words.
- $D19E-$D26F tile-row pool (70 rows of 3): read as $D19E (+23, 5 rows), $D1AA (+35, 1/3 rows), and the 10 strip targets
  $D1AA,$D1AD,$D1C5,$D1DD,$D1F5,$D20D,$D210,$D228,$D240,$D258 with 7 or 8 rows (overlapping strips).  Union of reads = $D19E-$D26F exactly.
- $D270-$D275: 6 unreferenced bytes = words $2B00,$2000,$20C0, i.e. the same 10-word period as FloorVramTable (cannot be read:
  FloorVramTable consumers add floor*2 with no negative carry; no absolute/immediate reference found).
- FloorVramTable $D276-$D2B5: 32 words (floor 0..31), ending at code $D2B6.
- Readability gap: $CB7C, $CC8E, $D0B7 (commentary lines ~6576, 6728, 7446) still use raw `adc #$76` / `lda #$d2` for #<FloorVramTable/#>FloorVramTable.

## S7 FloorScrollY / FloorNametableBit
SetCameraForFloor: y = FloorProgress, cpy #$1F beq exit -> domain 0..30 (31 entries).  Tables are 40 entries of a period-5/10
pattern; entries 31..39 (9, not 8) are never read by this consumer.  Keep 40-byte regions; correct the note.
