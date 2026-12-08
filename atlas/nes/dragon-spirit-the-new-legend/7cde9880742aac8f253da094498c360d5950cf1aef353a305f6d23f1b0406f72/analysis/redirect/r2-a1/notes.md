# Redirect attempt r2-a1 (round 2 redirect) - research record

Input checkpoint: pass-003 (maps/current.json == maps/pass-003.json, map sha256 38ea1bdf...2604,
262156/262160 classified, 4 B Unknown = L012). ROM, map, state and commentary untouched.
Tools (this directory): tools/l012_check.py, tools/st12.py, tools/progress.py.
Scratch output: scratch/r2a1/ (snapshots promoted to snapshots/ when cited).

## Item 1 - L012 code-vs-data decision (static)

Prior record: round-2 disassembly kept both Unknown ("byte-pattern reference search negative;
$B6C4 epilogue similarity noted but not decisive - unreferenced return opcode"). That rejection
judged one constraint (similar epilogue) in isolation. This pass combines independent constraints
and tests a concrete competing interpretation (data) against them. Reachability is NOT claimed
for either piece; the claim is structural (code role, exact bounds, bank context) only.

Conflict checks (tools/l012_check.py):
- No coverage hit (execute or read) on file 0x1b628-0x1b62a or 0x1c16c in analysis/traces/trace_r1b.json,
  r1-a1 trace_bt0.json, trace_end1.json; not in analysis/traces/prg_reads.json.
- No absolute/indirect operand equals $B618-$B61A/$C15C. The only indexed operands whose
  256-byte window covers $B618 are `lda $B600,y` at bank 15 $E60F/$E655/$E699, which read
  AnimListLo with bank 11 mapped at $A000 (preceded by jsr MapAnimBank) - different bank, no
  conflict. Nothing covers $C15C (fixed bank 14).
- Both pieces sit inside contiguous classified code (no data tables between neighbouring
  routines), so a data interpretation would need an isolated 3-byte / 1-byte table with no consumer.

### $B618-$B61A (bank 13, file 0x1b628-0x1b62a): bytes 86 0F 60 = stx $0F ; rts
Constraints:
1. Exact bounds: starts right after Player_FireSpecial's final `jmp Shot_SpawnPattern` ($B615-$B617)
   and ends exactly at Shot_SpawnPattern ($B61B, Observed entry). Two complete instructions,
   ending in RTS, no overlap.
2. Operand semantics: $0F (ScriptPtr) is, in this shot family, the slot cursor: Player_Fire sets it
   (`lda #$15; sta ScriptPtr` at $B3CF), Shot_Spawn starts its search at `ldx ScriptPtr` and its
   only exit is `stx ScriptPtr; rts` ($B6C4). That is the only other `stx $0F` in classified code
   (grep of commentary/source/game.asm: 1 occurrence). The residual bytes reproduce exactly the
   family's slot-cursor save epilogue with X = the last allocated slot.
3. Edit mechanism: all five Player_Fire* B-button routines end with a tail call `jmp Shot_Spawn*`.
   If FireSpecial was once `jsr Shot_SpawnPattern / stx $0F / rts`, converting the JSR opcode $20
   to JMP $4C (same length) leaves exactly these 3 bytes unreachable. The stx is redundant with
   Shot_Spawn's own exit, consistent with the developer later turning it into a tail call.
4. Competing interpretation (data): no consumer, no read, no indexed base, no neighbouring table;
   value pattern is the code idiom of the adjacent routine rather than any table format in bank 13.
Decision: supported as Code (Static), structural only; reachability: no caller known (likely
orphaned tail after a jsr->jmp conversion). Not Observed.

### $C15C (bank 14, file 0x1c16c): byte A8 = tay
Constraints:
1. Exact bounds: between PixelToNtAddr's final `rts` ($C15B) and NtAddr_Step ($C15D, Observed).
2. Contract fit: NtAddr_Step's only input is Y (direction 1-8): `lda NtStepTableLo-1,y; sta Temp0;
   lda NtStepTableHi-1,y; sta Temp1; jmp (Temp0)`. TAY is precisely the instruction that turns
   an A-argument into that Y-argument.
3. In-ROM idiom: of the 13 JMP (ind) dispatchers, 6 begin `tay` immediately before
   `lda TblLo,y / sta Temp0 / lda TblHi,y / sta Temp1 / jmp (Temp0)`: Player_Special (bank 13, source line
   4640), ShotsUpdate_Next (6643), ObjOp dispatcher (~13984), ObjOpX dispatcher (~13998),
   ObjPattern_Dispatch (15221), Text_DispatchOp (bank 14, line 9482, "tay; lda TextOpTableLo-$C1,y ...").
   $C15C + NtAddr_Step is byte-for-byte this idiom (biased base -1).
4. Dual-entry convention exists: LoadPalette (bank 14 $C213 block, line 8288) is `tay` immediately followed by the
   separately-called Y entry LoadPaletteY (Player_TakeHit calls the Y entry, others the A entry).
   NtAddr_Step's callers (ObjOp_B8_Draw2x2) all use `ldy #imm; jsr NtAddr_Step`, i.e. the Y entry.
5. Competing interpretation (data/padding): a single non-fill byte ($A8, not $00/$FF/$EA) with no
   consumer; no alignment reason ($C15D is not aligned).
Decision: supported as Code (Static): unreferenced A-argument entry (`tay`) of the NtAddr_Step
dispatcher, structurally matching the LoadPalette/LoadPaletteY convention; reachability unknown.

Residual risk (recorded for disassembly review): neither piece has a caller; the inference rests
on exact bounds + operand/contract semantics + in-ROM idioms, not on decoding alone. If the
disassembly reviewer rejects the idiom argument, both stay Unknown (no data alternative is better
supported).

## Item 2 - L005 gameplay (runtime, artificial CPU-RAM patches only)
(see below; filled in as experiments run)

### 2a. Area-end text scene (MainState $0C) exit - RESOLVED
Question: why does the maiden text scene in MainState $0C hang from
analysis/redirect/r1-a1/snapshots/area0_clear_state12.json, while the r1-a1 live boss run continued?
Method: tools/st12.py modes from that snapshot (900 frames each, no RAM patch):
idle / A+Start cycle / B-only presses / RAM-only survival writes -> stays in $0C;
alternating A,B presses (3 frames each, 6-frame cycle) -> MainState $15 at frame 444, area 1
($47=1), card $16, gameplay $05 at ~702. The r1-a1 boss run alternated A/B, which is why it
advanced. The scene needs both buttons (A-only/B-only never advance; round-2 disassembly tried
A/Start presses and B *held*, which produce no new B press). Hang = test-input artefact, not a
game/toolkit problem.

### 2b. Post-area-9 route: AreaIndex 9+ are Dark Castle sub-stages
Static: Area_Advance (blue dragon) takes NextAreaBlue[AreaIndex] (01..08,09,0a,0b,0d,08,0c,00);
values >= 9 go straight to MainState $0D (no area card) with AreaDisplay=8 and
AreaMusic=EndingMusic[idx]. So AreaIndex 9-13 are further castle stages shown as area 9.
Runtime: area0_clear_state12.json + $47=8 (patch once) + alternating A/B (st12.py ... bf end9 47=8):
MainState $0C -> $0D at f444 with $47=9 -> gameplay $05 (castle corridors, lava).
progress.py (survival patch + aim/bomb) in AreaIndex 9: scrolling stops at map $8BB6 /
StageScriptPtr $97AE (ScrollStopDist ran out: ScrollMode bit0, MapStreamDelay $FE) with objects
$8B (HP 2, script bank 3 $8550) and two $90; 15000 frames of shooting/bombing changed nothing.
Static decode of the $8B script at bank 3 $8550: `1E` (follow scroll), `96 $8558`
(Col_PlayerOnly: player CONTACT jumps to $8558), `BB D8` + yield $8550. Hit by shots/bombs is not
tested at all; the trigger is the player touching it ($8558: CB free-scroll on, CC speeds 0, ...).
Col_TestPlayer only checks PlayerState bit 7 and overlap (no $4D test), so the survival patch
does not block it - the earlier runs simply never flew onto it (targeting excluded HP>=254, and
in AreaIndex 9 it aimed at the $90s).
tools/touch.py ai9_end 1200 t9 8b: player steered onto $8B -> f66 ScrollMode $05 (free scroll),
f168 MainState $0D with AreaIndex $0A, f174 gameplay in AreaIndex 10. The r1-a1 area-8 stone room
(StageScriptPtr $9601) holds the same type-$8B object (script $8550, HP 255) -> same mechanism.
Same mechanism confirmed in the r1-a1 area-8 room: touch.py area8_stuck_room.json 1200 t8 8b ->
f72 free scroll, f174 MainState $0D with AreaIndex 9 (no $47 patch needed for 8 -> 9).

### 2c. Castle sub-stages, bosses and ending (logs/a10.out, logs/a12.out, logs/ending.out)
progress.py ... touch=8b from idx10_start: 10 -> 11 (f840) -> 13 (f2640, in-stage switch) -> gargoyle
$9A HP 50 -> 12 (f7080) -> multi-head dragon boss (types $BD-$C7) killed by ~f19200 -> (a12 run)
sorcerer $DA HP 40 -> final boss $DC HP 96 (+$DD parts) killed by aimed bombs -> f11880 MainState
$1A, AreaIndex $0E, objects $F2/$F3/$F4: ending. endrun.py (no input, 10800 frames): maiden on dragon
picture + story text, "The End" book, staff credits with portraits, "Thank you very much for being
with us.", "PRESENTED BY NAMCO" held to the end (MainState stays $1A). frames/r2a1_ending_mont.png.
Ending run untraced (a traced attempt ran ~270 frames/min and hit the 10-min call limit; trace not kept).
Static side note: bank 12 $91F9 `FF 26 0E` (ObjOpX_26 MainState=$0E) ends the type-$F9 script spawned by
MS21_ScoresScreen, so MS0E ("EndingInit") is entered from the scores screen, not after the final boss;
its name is probably wrong (it showed nothing here). Not verified at runtime.

## Item 3 - commentary refinement (lead L013)
MS0E_EndingInit passes $D2DE and MS1F_TextScreen passes $D4C9 to PpuBuf_AppendBlock (length-prefixed copy).
Length bytes $2A/$15 give exactly 43/22 bytes = the full Data regions the commentary calls "no reader
found". Already classified Data; label/comment refinement only.

## Unknown complement (pass-003, unchanged map)
bank 13 file 0x1b628-0x1b62a (CPU $B618-$B61A, 3 B) and bank 14 file 0x1c16c (CPU $C15C, 1 B): both
proposed Code Static by L012 (ready). No other unknown bytes.

## Rejection review (evidence-policy.md)
- Candidate: $B618-$B61A Code. Decisive prior evidence: no reference (byte-pattern search, round-2
  disassembly). That rules out a known caller only, not the code role. Independent constraints now
  combined: exact bounds; operand = family slot cursor with the only other `stx $0F` being the same
  family's exit; same-length jsr->jmp edit mechanism; no read/coverage/indexed base. Strongest
  competitor: unreferenced 3-byte data stub - supported by nothing. Result: supported proposal (L012).
- Candidate: $C15C Code. Prior evidence: no reference. Combined: exact bounds; contract fit (Y input);
  6/13 dispatchers use the identical tay+table+jmp() idiom; LoadPalette/LoadPaletteY dual-entry
  precedent. Competitor: one stray/pad byte ($A8 is not a fill value, no alignment). Weaker than
  $B618 (single byte); supported proposal at low confidence, reviewer may reject independently.
- Gameplay: ending previously "not reachable" because (a) text-scene input never pressed B after A,
  (b) the stone-room warp needs contact; both were premise errors, now corrected and visited.
- Not pursued (with reason): Gold-dragon ending path, sound test, continue screen - no unknown ROM
  bytes depend on them and the main ending is visited; traced ending run - only provenance upgrade
  (code already classified), costly with this toolkit (~270 traced frames/min).
