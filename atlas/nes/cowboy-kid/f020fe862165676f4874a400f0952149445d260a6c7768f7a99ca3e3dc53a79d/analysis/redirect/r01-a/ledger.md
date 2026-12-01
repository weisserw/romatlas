# Redirect r01-a — unknown-complement ledger (input checkpoint pass-001)

Input: maps/current.json == maps/pass-001.json (2934 unknown bytes, 95 ranges).
Tools (this directory, read-only on ROM/map): tools/unknowns.py (exact complement),
tools/nbr.py (neighbour kinds), tools/refs.py + tools/wfind.py (word / word-1 / split
immediate references anywhere in PRG; output refs.txt), tools/xref.py (linear decode of
every classified Code region; branch/JSR/JMP/abs operands landing in unknown ranges),
tools/dups.py (identical >=8-byte runs inside classified Code), tools/d6502.py (bank-aware
decoder), tools/hx.py (hex), tools/checkprop.py (proposal check: exact partition of the
complement, legal decode, no overrun, every branch/JSR/JMP target in classified Code or in
another proposed code range, fall-through into classified code). dd_hex.txt = hex context
for all data-neighboured ranges. proposals.json = machine-readable partition.

checkprop result: the 95 ranges (2934 B) are partitioned exactly into 41 code proposals
(1011 B) and 63 data proposals (1923 B); 0 bytes left without a disposition; every code
proposal decodes legally, ends in RTS/JMP or falls into classified code, and all its
control-flow targets are classified code or other proposed code.

Reachability: none of the code proposals has a known caller (xref.py found no classified
branch/JSR/JMP into any of them; refs.py hits were coincidental byte pairs — each checked:
31:E927 is inside an instruction stream, 31:EA75 straddles two FarCallTable entries,
17:BCE3 is an `lda abs,y` operand, 31:FDA5 is ProbeOffsetTable data). They are proposed as
Static code (structural role), NOT as reachable code. Exception: bank-10 handlers (L008)
are reachable through the RTS jump tables (static dispatch evidence).

## A. Code proposals (Static; reachability unknown unless noted)

| Bank | CPU range | Bytes | Evidence (structural) |
|---|---|---|---|
| 30 | $CB82-$CB85 | 4 | `lda #9; clc; rts` inside SubtractDigit between its two exits; same return contract (A=digit, C=borrow) as SubtractDigit_StoreRam0018. Weak-ish (3 instrs) but no data reader; competing: dead filler. |
| 30 | $CD92-$CDA3 | 18 | Alternate entry of QueueVramRows: stores A/X like the main entry, reads rows/cols nibbles from (Tmp00) and falls exactly into $CDA4 (`sta Tmp05`) which the main entry JMPs to over these bytes. |
| 30 | $CE59-$CE7F | 39 | Six PPUMASK stubs `lda PpuMaskShadow; and/ora #mask; jmp WritePpuMask` (masks EF/10/F7/08/F9/06); last one falls into WritePpuMask $CE80. Siblings of DisableRendering/EnableRendering ($CE4B/$CE52, same shape). |
| 30 | $CEB3-$CECC | 26 | Inverse of PixelToNametableAddr ($CE99): nametable address in Tmp00/01 -> pixel Y/X in Tmp02/03; same scratch convention. |
| 30 | $CF0A-$CF13 | 10 | DisableNmi: `lda PpuCtrlShadow; and #$7F; sta shadow; sta PPUCTRL; rts` — mirror of EnableNmi at $CF14. |
| 30 | $D47C-$D520 | 165 | Three UploadBuffer ($050D) helpers: fill 128 B with $FF; copy A bytes from (TmpPtr) (same body as CopyPaletteBlock $D468); set 2-bit attribute cells in the buffer (body duplicates bank-19 SetAttributeBlock code at $A2F6/$A312/$A339 per dups.py). |
| 30 | $D668-$D6A1 | 58 | WriteTileAt twin using $1E/$1F as base (WriteTileAt $D652 uses WorkB); ClearScreen helper: JSR FillNametable $CDFD, clears PpuCtrl nametable bits and scroll, JSR WriteScrollAndCtrl $CE86. |
| 31 | $ECE2-$ECE6 | 5 | `lda #$12; jmp FarCall` — sibling of FarCall13 stub $ECDD (JV $C0CF); FarCallTable entry $12 exists. |
| 31 | $F70C-$F721 | 22 | Object flip helper: bit 7 of Obj_AnimFrame,x -> bit 6 of ObjF0E,x. Identical 22-byte routine also at 18:$881D, 19:$B4F1, 23:$ADE2, each directly after the same -4 progression table (library pair linked together). |
| 10 | $827C-$8291 | 22 | MusicCmdTable ($81DD) entries $81/$82 = $827C/$8287 (`ldx $2F; inc/dec $041B,x; jsr NextMusicByte; jmp MusicReadByte`). Reachable via RTS dispatch $8208 (word-1 push). Lead L008. |
| 10 | $8422-$842C | 11 | MusicCmdTable entry $8F ($8422) `dec $03C8,x` handler, same tail. L008. |
| 10 | $8711-$8721 | 17 | SfxCmdTable ($8680, dispatch $86BF) entry 2; tail `jmp $8820` like neighbouring handlers. L008. |
| 10 | $87C2-$87D6 | 21 | SfxCmdTable entry 7; tail `jmp $8886` like $87B1 handler. L008. |
| 16 | $82D5-$82F2 | 30 | Ride helper between RidePumpSpeed/RidePumpPress: tests $A1 range, sets $0460, returns 0/$FF (same return convention as neighbours). |
| 16 | $8363-$8375 | 19 | If $06F3==0: ScreenSeqState=$23, $06B4=0, JSR JV $C0A2; 9 bytes identical to code at 28:$89B6. |
| 17 | $B3A8-$B3AA | 3 | `lda #$FF; rts` alternate exit after `lda #0; rts` of PickupOverrideBits. Weak (same caveat as $CB82). |
| 17 | $B9BD-$B9BF | 3 | `jmp StartAreaEventAndLeave` directly after RewardByEntry's $FF terminator; identical to Kind8Stage5_Done $BAC4. Weak; competing: data residue (no reader beyond terminator). |
| 18 | $869F-$86D0 | 50 | Stage-clear-to-poster-board routine: AreaSpawnListId=$FF, ScreenSeqState=$11, GameState=4, AreaId=$40, JV $C087, AreaEntryMode=$80, clear $06B4/HudEnabled, Var06F4 |= mask[StageNumber-1] read from the adjacent table $86D1 (data, see B). First 12 bytes identical to 28:$9CA5. |
| 18 | $881D-$8832 | 22 | Flip helper copy (see 31:$F70C). |
| 18 | $8995-$89FE | 106 | Object displacement step: table $89FF (4-byte dx/dy records, classified data that starts exactly after the RTS) indexed by Obj field*4, adds to world X/Y with page wrap, decrements Obj_AttackPending. Large parts byte-identical to bank-23 code $AF5A/$AF81/$AFAC. |
| 18 | $992F | 1 | Lone RTS skipped by `jmp $9930` at $992C (routine NextSeatTurn). Weak; competing: 1-byte data pad. Either role is harmless; propose code, reviewer may choose generic data. |
| 19 | $B4F1-$B506 | 22 | Flip helper copy. |
| 23 | $A793-$A7AC | 26 | Busy-wait delay loop, first 16 bytes identical to DelayLoop 18:$86D9 (classified code). |
| 23 | $ADE2-$ADF7 | 22 | Flip helper copy. |
| 24 | $9678-$967A | 3 | `jmp EnemyDamageCheck_Return` trampoline between two routine pieces (pattern of neighbouring `To...` trampolines). |
| 25 | $A0C3-$A0C5 | 3 | `jmp $A0FC` trampoline after an always-taken branch chain in EnemyAi00_Charge. |
| 25 | $A368-$A36A | 3 | `jmp EnemyAi06_Hover_Return` trampoline after always-taken beq/bne pair. |
| 25 | $A3B0-$A3BC | 13 | JSR NextRandom; and #7; tay; lda $A359,y; sta Obj field; rts — reads the 8-byte table $A359-$A360 (classified data ending right before EnemyAi06_Hover) with exactly its 8-entry domain. |
| 26 | $8165-$8170 | 12 | PlayerMovementStep fragment: branches to $814D/$8162 (classified). |
| 26 | $8439-$845C | 36 | JumpStageMachine case for state 3: JSRs CellIsClass3x $85A5, $8535, and $858F (proposed below); exits to JumpStageMachine_RetFF $849D. |
| 26 | $858F-$85A4 | 22 | Cell-class test ($DF/$E0 high nibble == 3) returning $FF/0 — same shape as CellIsClass3x $85A5 next to it; called from $844D (proposed). |
| 26 | $85BB-$85C5 | 11 | Snap object Y to cell: `ldx $8F; lda $043E,x; and #$F0; sta` — 9 bytes identical to 26:$836E. |
| 26 | $8655-$8656 | 2 | `lda #$10` falling into SampleTerrainAroundPlayer_Scale; previous cases are `lda #n; jmp _Scale`. |
| 26 | $8DF2-$8E2F | 62 | Two entry points pushing object X by +/-2 depending on facing ($044B,x = 2/6); pieces identical to code in banks 24/27. |
| 26 | $9A18-$9A1C | 5 | `lda #4; jmp CountPitCells` — sibling of CountPitCellsByDir_Pick02 at $9A13. |
| 27 | $A7CE-$A7F1 | 36 | Object world->screen conversion via JV $C03C with the object field layout; between StepObjectMovement and data. |
| 28 | $8102-$8128 | 39 | `jmp $9C9A` + two entries (dec/inc Var82) into a common area-reload tail (JSR $812F, $822C, AreaSpawnListId=$FF, AreaEntryMode=2) that falls into CheckPauseAndExits_Ret00 $8129. |
| 28 | $8EA6-$8EB0 | 11 | JSR $87CD; ldy #8; JSR $8836; JMP $90D2 — event-command-shaped handler before EvtCmd_EC_GotoEntry; not in the event command table. |
| 28 | $936B-$9371 | 7 | `ldy $AF; lda #0; sta $06C8,y` falling into SelectScreenConfirm_RetFF $9372. |
| 29 | $A3F0-$A3F6 | 7 | `lda $5C; and #1; bne $A3EB; rts` (branch into StartSpriteFrame tail). |
| 29 | $A525-$A535 | 17 | Text-code check ($F6/$F7 -> dec $04DF, dex, dey) between TextNumberCode and QueueTextTiles. |

## B. Data proposals with specific extent evidence

| Bank | CPU range | Bytes | Evidence |
|---|---|---|---|
| 16 | $84E7-$84F8 | 18 | TriggerBoxes fields 2-3 read as `$84E7,y`/`$84E8,y` (16:$8492/$8497) with y=Tmp03*4, Tmp03 in 0..4 (4 TriggerAreaIds + special 4 for area $A7) -> records 0..4 end exactly at $84F8; TriggerEventIds starts $84F9. |
| 18 | $8D99-$8DB0 | 24 | GalleryPositions (2-byte X/Y, base $8D91) indexed by (rand & $0F)*2 -> 16 entries end at $8DB0; GallerySpawnWalker code starts $8DB1. |
| 18 | $8E58-$8E70 | 25 | WalkerPositions (4-byte records, base $8E31) indexed by (rand & $0F)*4 -> ends $8E70; GalleryInit starts $8E71. |
| 28 | $8084-$8091 | 14 | Pair-$0E far-call word table: FarCallTable entries 10,15,16,17,22,26,27 select word indices 66-72 of pair $0E = offsets $8084-$8090; words $8B90,$98B1,$9923,$9864,$9C9A,$AD64,$AD9B are classified code entries. Next region $8092. |
| 17 | $B9AC-$B9BC | 17 | Rest of RewardByEntry (2-byte id/value pairs scanned from $B992 until $FF); the terminator $FF at $B9BC lies on the 2-byte grid. |
| 18 | $86D1-$86D8 | 8 | Bit-mask table 01..80 read by $86C7 `lda $86D1,y` (proposed code) — same content as StageClearBits 23:$A77E. |
| 31 | $F707-$F70B | 5 | Continuation of SpriteCenterOffsets ($F6FC, -4 progression FC..C0, 16 values); consumer index = nibble-1 (0..14) covers through $F70A; $F70B continues the progression. |
| 18/19/23 | 18:$8818-$881C, 19:$B4EC-$B4F0, 23:$ADDD-$ADE1 | 5 each | Same -4 progression continuation (F0 EC E8 E4 E0) after each copy's classified table part. |
| 19 | $A193-$A2C3 | 305 | Card/seat graphics data: attribute rows read via pointer $A193/$A197/$A19B/$A19F (HighlightSeat1/2 at $A14D/$A170) and DrawCard tables $A1A3/$A1A7/$A1B4 (18:$9B61..$9C3D); tile-id content (84/B1/D2 D3 runs); ends at SetAttributeBlock $A2C4. |
| 18 | $8010-$8013 | 4 | Two data words ($B8DC, $B903) between JMP vectors of the pair-9 header; both point into the classified bank-19 data region $B83C-$BFFF (like $8000/$8002 words). Not JMP opcodes. |
| 18 | $8020-$80FF | 224 | Words $BA43,$BA82 then a 97-word pointer table ($8024; word at $8000 = $8024) to 3-byte records starting $80E6, records continue to $80FF; next region data $8100. |

## C. Generic data (visible non-instruction content; no specific claim)

Bank 0 $8017 (pointer words), $82FC/$83EC (attribute AA/55 patterns, two identical copies), $93FE, $9CD0;
bank 2 $9018 and bank 3 $B4C6 (identical tile-id pair lists); bank 3 $BC8E/$BD62 (pointer words $BCxx/$BDxx);
bank 4 $8109/$84CD, bank 8 $9523/$9DA0, bank 9 $ABB5/$AF34/$BCE7/$BDD7, bank 15 $A122 (attribute bytes AA/55/A0/F5/FA runs);
bank 10 $9636/$9733/$9E82 and bank 11 $A586/$A604/$A629 (music stream bytes with $80-$8F command bytes, inside song data);
bank 12 $8120 (4-byte records xx 83/84 ptr), $9F76 (tile ids);
bank 16 $8904/$8944/$89FB/$8B29/$8BFD/$8C95 (pointer words $890A.. then 4-byte `xx 78 lo hi` ride records), $90D4/$92F3/$935A/$941B (metasprite tile/attribute pairs with count bytes $23/$24);
bank 17 $A387/$A43C/$AA83 (event-script bytecode, $D0-$FE command bytes as in RunEventScript);
bank 19 $A145 (8 x $AA attribute row); bank 21 $ACA8 (pointer words $AD36..); bank 24 $975D, bank 27 $BA7E, bank 28 $90B7/$9787, bank 29 $A19F (small sparse byte tables between routines; no decode as sensible code: BRK/zero runs);
bank 26 $8032 (word $B49F + zero fill before the JMP table at $8040).
See dd_hex.txt for every range with 24 bytes of context.

## D. L007 check

Only one call `lda #$B4; jsr $C0AE` (26:$8EEF) and no direct `jsr $D27B` exists in PRG;
no banked JSR/JMP follows within 12 bytes. No static bank context depends on the CHR
select -> L007 verified, no affected region.
