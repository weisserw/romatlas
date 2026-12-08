# Redirect attempt r1-a1 (round 1 redirect) - research record

Input checkpoint: pass-002 (maps/current.json sha256 72c549...33d9, 23339 B unknown).
Tools (read-only, this directory): tools/lib.py, bankcalls.py, databank_scan.py, runs.py,
closure2.py (+tables.py), residual.py, refs.py, gapeval.py, proposals.py, route_invuln.py, boss_fight.py.
Outputs: databank_scan.json, closure2.json, closure2_dbg.json, gaps_after_closure2_*.json,
proposals.json, unknown_complement_initial.txt, snapshots/.

## Item 1 - code-vs-data review of whole-bank Data banks 0, 2-10, 12

Question: could any of these banks hold code (e.g. boss/ending code never executed)?

1. Mapper selection sites (tools/bankcalls.py over all classified + newly proposed code):
   - $A000 window (R7) values: 1 ($C35A/$C361 sound), 2 (LDY #$02 + $C3DC: object-type script table
     reads), 11 ($CC76, $E53E MapAnimBank), 13 ($CC7B, $CD03, $CCFA), restore of saved $33/$35.
   - $8000 window (R6) values: data banks via $C3C0/$C3F5/direct writes ($39 bank 9, $37 bank 7,
     $31 bank 1, $30 bank 0, table-driven Y/X, PPU-command operand $0113,y).
2. Control transfers into switchable windows (closure2, 11176 instructions):
   - JSR/JMP abs into $8000-$9FFF: none anywhere.
   - JSR/JMP abs into $A000-$BFFF: only with $A000 = bank 1, 11 or 13 (sound driver, jump tables
     at $A002 and intra-bank calls). None while bank 2 (the only data bank mapped at $A000) is selected.
   - All 13 JMP (ind) dispatchers load their vectors from tables in code banks 11/13/14/15 or from a
     saved return address ($A1C4 jmp (Param25)); no vector comes from a data bank.
   - Object-type script pointers (bank 2 $A007/$A106) feed ScriptPtr, which is only read with
     LDA (ScriptPtr),y by the object VM; scripts are interpreted data (banks 3/12), not executed.
3. Code-likeness scan (databank_scan.json, runs.py) vs. classified code as positive control:
   - JSR to any fixed-bank routine entry: 0 in all 11 banks (code banks 2-44 per KB).
   - LDA #imm; STA idiom: 0 per KB in all 11 banks (code 19-21 per KB in banks 11/13/14).
   - Absolute PPU/APU/mapper register accesses: 0 (code banks 3-17 per KB).
   - Longest linear official-opcode run without BRK ending in RTS/JMP: <= 38 bytes in 90 KB; the
     longest (bank 0 $86BF) is sound data (FD xx 87 pointer commands, FE/FF codes), bank 6 $8436 is
     a run of $01 bytes.
   Outcome: no code evidence in banks 0, 2-10, 12. The Data classification is supported by positive
   non-code evidence (consumer-format reads, absent call paths, absent code idioms), not just absent
   execution. No reclassification lead. Residual caveat: a routine copied to RAM would not show as
   a ROM call; no RAM-execution was observed and no copy loop sources a data bank (not searched
   exhaustively; no evidence suggests it).

## Item 3 - closure2 (L006 + L008 + L002/L003/L004)

Method (tools/closure2.py): round-1 closure rules on analysis/traces/trace_r1b.json plus
 (a) static roots from complete dispatch tables with extent evidence (tables.py):
     ObjOp 256 (unmasked byte index; Hi $E2D2/Lo $E3D2 contiguous), ObjOpX 54 (Hi $E4D2, Lo $E508,
     Lo ends at MapAnimBank $E53E), PatternOp Y=2..16 ($EAC8-$EAD7; handler $EAD8 follows),
     DeathEffect Y=1..32 (Lo $ABB7-$ABD6 / Hi $ABD7-$ABF6 / DeathSfx $ABF7-$AC08: 32+32+18 = the
     82-byte gap exactly; entry 32 = $AD4B, the last 6-byte handler), StageOp $E0-$FA, PpuCmd
     $00-$36 (entry 0 overlaps the JMP operand at $A699), NtStep Y=1..8 (Lo $C16A-$C171, Hi
     $C172-$C179, entry-1 handler $C17A = jsr $C196 falling into entry-4 code $C17D), plus the
     commentary-decoded handler targets (analysis/commentary-table-targets.json);
 (b) JSR fallthrough when the callee has a proven normal-return contract: abstract stack-depth
     interpretation over all static paths (PHA/PHP +1, PLA/PLP -1, depth 0 at RTS; "PLA;PLA" whose
     value is discarded = abort exit to the grandparent, allowed); nested callees recursively proven;
     known indirect dispatchers (PpuCmd, DeathEffect, StageOp) expanded to their table targets;
 (c) bank-context effects of the fixed mapping helpers ($C35A/$C361, $C3DC/$C3F5 with LDY/LDX
     immediates, $CC76, $CC7B, $CD03, $CCFA, $CDA6/$CDAE/$CDB8, $E53E) and MMC3 register semantics
     (writes to $A000-$FFFF never change PRG banks; LD? #6/#7 + ST? $8000 then ST? $8001 changes
     only R6/R7).
Result: 11176 instructions, 0 boundary conflicts, 0 undecodable, 97 callee contracts proven
statically, 0 remaining unproven JSR fallthroughs, 0 unresolved targets. New code inside
Unknown bytes: 7655 B (bank 11 448, 13 1333, 14 1006, 15 4868) in 157 runs, all Static.
New-code opcode mix is ordinary (LDA/STA/JMP/JSR/INY/RTS dominant; no BRK/RTI/stack tricks).
Only one newly proposed code byte was also observed as a data read: $A953 (bank 13), the 6502
dummy read after RTS at $A952 - not a conflict.

Residual after closure2: every remaining gap has no control-flow reference from 11176
instructions; most have data-operand consumers (gapeval). Data proposals: 64 ranges, 15502 B
(proposals.json, rationale per range). Left unknown: bank 13 $B618-$B61A (stx $0F; rts skipped by
jmp $B61B, no reference) and bank 14 $C15C (one $A8 byte before NtAddr_Step; a possible TAY entry
with no reference).

Unreferenced pad-2 routine bank 14 $D9D9-$DA8A (178 B): starts right after jmp $D655 at $D9D6;
reads pad 2 ($2B/$29) and pad 1 new ($28); toggles ScrollMode bit 0, PlayerPower bit 2,
CheatInputIndex bit 7, PlayerNoGround bit 7; cycles SoundTestId 0-11 via 12-byte table $DA48 and
PlayerState/PlayerInvuln via a 13-byte table $DA54 in subroutine $DA61. Internal constraints:
tables bounded by cmp #$0C / cmp #$0D give 12+13 = 25 bytes, exactly filling $DA48-$DA60
between rts $DA47 and the jsr target $DA61. No JSR/JMP/pointer/push reference found (searched
abs operands, lo/hi immediates, d8/d9 push pairs). Proposed separately (code 153 B + data 25 B),
Static, reachability unknown (likely a debug feature).

## Item 2 - bosses / ending (L005)

Static contract: bank 13 player update ($A87F, $A8ED, $A98A, $AD2E): when 0 < PlayerInvuln ($4D)
< $20 the hit check JSR $AE82 is skipped (blink only). Ground collision is gated by
PlayerNoGround ($50) bit 7. Round-1 "scroll position $81:$80" is actually MapPpuAddr (nametable
row address) - progress lives in MapDataPtr $84/$85 (counts down to $8006) and StageScriptPtr
$A6/$A7.
Runtime (artificial, CPU RAM only): area0 snapshot, every 8 frames write $4D=$1F, $51=3:
player still died (PlayerState $84/$88) - collision not gated by $4D. Adding $50=$80: no death in
14000 frames; MapDataPtr reached $8006 and StageScriptPtr stopped at $8353/$8354 with the area-1
boss on screen (snapshot snapshots/area0_boss.json).
Boss: head ($A1, HP 94) is damaged only by bombs (B); A shots never reduce it (even forced HP=1).
Aimed bombing (boss_fight.py ... bomb, no HP patch) killed it naturally: HP 94 -> 22 in 1200 frames,
then main state 12 (area clear, $D935) -> next area ($47 0->1, state 22). Traced run
traces/trace_bt0.json: 833 new opcode addresses vs round 1, 694 of them inside L009 code proposals and
all at predicted instruction starts; 0 inside proposed data or already-classified data.
Area 9 (index 8) with the same patches: progress until a stone room where scrolling stops
(ScrollMode bit0, MapStreamDelay $FE), StageScriptPtr parks at $9601, enemies ($91/$12, spawner $8B
HP 255) respawn; bombing them did not open it (snapshots/area8_stuck_room.json). Frontier: find the
stage-script op waiting at $9601 (bank 8 script data) and its release condition.
Ending attempt: state 12 picks the next area from $D980 (blue) / $D98F (gold); blue $D980[8] = 9
-> cmp #9 -> state 13 with $1B from $D995 (likely the ending path). Patching $47=8 during state 12
after the natural area-1 kill (snapshots/area0_clear_state12.json) showed a maiden text scene
"I'm a maid of ARLIA ... MONSTER OF DARKNESS" (snapshots/area8_clear_maiden_text.json) that did not
advance in 2400 frames with pad-1/pad-2 A/B/Start/Select/Up/Down; joypad RAM $28-$2B stayed 0 (no
polling in this state). traces/trace_end1.json: 55 new opcodes, 46 inside L009 code, all at
predicted starts. Frontier: the state-12 object scripts (types $E1/$E7) that should leave state 12;
try reaching state 13 by killing the real area-9 boss, or analyse the $E1/$E7 scripts' exit op.
