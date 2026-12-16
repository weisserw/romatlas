# Investigation ledger

## Round 1 disassembly (pass-001)

Method summary (scripts in analysis/tools/round1/, originally run from a scratch dir):
1. Observed code: trace contextual roots (capacity 0 aggregates) over natural sessions;
   routes in analysis/scenarios.json; roots in analysis/evidence/round1/observed-contextual-roots.json.
2. Static extension (seeds.py): from every observed instruction, follow static successors
   (branches, jmp abs, jsr target + fall-through) within the same 16 KiB pair or fixed
   banks; fixed-bank calls into $8000-$BFFF not followed. A seed is rejected wholesale if it
   reaches an unofficial opcode/BRK, crosses a bank or overlaps observed bytes. Result:
   +5.4k instructions, 0 rejected seeds, 0 conflicts.
3. Orphan routines (orphan.py/orphan2.py/extend.py): whole gaps (or manually checked
   entries) that linearly decode with official opcodes, end in rts/jmp/rti or fall into known
   code, call/branch only to known code and touch hardware or call known routines.
   Manually checked alternate entries: $E40A (ldx #1 into $E40C), $F5BD, $F5D0, $F5DC,
   $FCC2 (called from bank10 $802B), $C620, $D174 (called by jsr at $D1E1), $8902 bank10.
   Rejected: suffix candidate $D172 (lay inside the $D138 word table; table is $D138-$D173).
4. Generic data: remaining PRG gaps checked for (a) direct abs,x/abs,y references from code,
   (b) non-code score = fraction of byte alignments whose linear decode hits an illegal
   opcode/BRK within 24 bytes, (c) 48-byte window scan for code-like islands (found only
   pointer tables, repeated records with ASCII team text, note/duration-like streams),
   (d) JSR-to-known-entry signature scan (found and promoted two code islands $BC6D bank11,
   $A07F bank13). Uniform $FF/$00 runs ending at bank/code boundaries -> Padding.
5. PRG banks 0-4: 29+ uncompressed 1 KiB nametable+attribute screens (32-byte tile rows,
   attribute tails identical across screens), no execution in any session; generic Data.
6. Banks 6-9: PCM speech samples. Observed player (bank6/8 $8006) indexes a 4-word table
   at $8000 ($8200,$9CCE,$AB2C,$B66A in pair 6/7; $8200,$95BE,$A68C,$B99A in pair 8/9) and
   streams nibbles to $4011 with NMI masked (this stalls input for ~2 s on menu entry).

Uncertainties / not verified:
- Static code is structurally inferred; reachability unresolved (not labelled Observed).
- JSR fall-through assumed to return (no stack-manipulating callees found by a pla/tsx scan).
- Generic data roles mostly unresolved; table extents beyond the referenced starts unproven.
- Read-trace confirmation of data consumers was attempted but abandoned (see toolkit TK-002);
  data claims rest on static references + pattern evidence.
- Script interpreter at bank12 $9107-$911D (`jmp ($00AD)` over 3-byte records via ($AF)):
  script tables not yet mapped; candidate for redirect (lead L2).

## Round 1 redirect (attempt r1-a; input checkpoint pass-001 + round-1 commentary)

Record: analysis/redirect/r1-a/notes.md (sections S1-S6 + Experiments), tools in
analysis/redirect/r1-a/tools/, evidence in analysis/redirect/r1-a/evidence/.
Leads: R1-1..R1-10 (ready), L1 verified, L2 superseded, L3/L4 partly addressed.

Static findings:
- Only data-read conflict with Code in the whole map: bank 12 $903C-$9044 explosion frame
  lists inside the $8C9B static region (R1-1). Other code-region data operands are MMC3
  register writes or the PowersOfTen-1 base trick (no conflict).
- Bank 11 $BD00-$BFFF is the 768-byte logo nametable/attribute fragment copied by
  ShowLogoScroll; the 548 B "Padding" there is consumed data (R1-2).
- Bank 13 music: 7 page-aligned song blocks (6-byte self-relative header + 3 note/length
  streams) with $FF fill that some streams run into (R1-3).
- Tables crossing the 8 KiB bank boundary inside a PRG pair: DefenseFormations (13 x 35,
  bank 10 -> bank 11 $A08F) and PlayReceiverSlots (105 x 6, bank 12 -> bank 13 $A013);
  BehaviorScriptPtrs is exactly 256 words (R1-4, R1-5).
- Bank 15: $F745/$F765 16-word screen/attribute address tables (no reader), BgChrPairTable
  only 4 bytes, 16 x 33-byte palettes $F789-$F998 (R1-6). SfxScripts tile $9121-$9182 (R1-7).
- No-caller static routines: no pointer/immediate/jsr references anywhere; structural
  claim retained, reachability unresolved (notes S6).

Runtime (artificial RAM patches, ROM unchanged): period end, halftime screen, final
period + crane removal + match over + return to title, team-funds upgrade offer, ball
explosion + crane, reserve-quarterback replacement screen, attract demo and its timeout;
natural route: 2-TEAM mode play.
Union of traced segments (+ natural 2-TEAM e8): 3814 B of Static code observed executing (124 regions), none
outside Code and none off the instruction grid (R1-10). Game meanings corrected: the
"final score" screen is the HALFTIME screen; 6 periods; QbCondition 0 = destroyed
quarterback replaced by a reserve (R1-9).

Unresolved/deferred: purchase branch of the upgrade offer,
banks 0-4 individual screen splits (readability only), BehaviorScripts semantics of ids
sharing the $F2 run, consumer of the $F745/$F765 address tables.

## Round 2 disassembly (pass-002; input pass-001)

Method: analysis/tools/round2/build.py recomputes Static code regions from the 9 r1-a
contextual-root dumps (natural/artificial flag per root from context tag `artificial`),
apply.py edits the loaded map through the serve RPC (map.remove + map.annotate, each
validated), then validate/save/export. Checks re-run before editing (chk.py, dis.py):
- R1-1: $903B rts; $903C/$9040 lists read by lda abs,x at $90AA/$90A0; no root inside. Code->Data 9 B.
- R1-2: ShowLogoScroll $EBAA copies $0300 B from $BD00 to PPU $2100 via CopyToPpu $EDA3. Padding->Data 548 B.
- R1-3: 7 song headers + 7 uniform $FF fills; fills kept Data (streams may read into them).
- R1-4: 13 x 35 DefenseFormations straddle banks 10/11; 256 monotonic pointer words; scripts end $A960.
- R1-5: PlayReceiverSlots 630 = 105 x 6 straddles banks 12/13.
- R1-6: all 16 immediate PalettePtr loads land on the 33-byte palette grid; BgChrPairTable 4 B.
- R1-7: 14 sfx pointers all inside $9121-$9182.
- R1-10: 9121 roots, 0 outside Code, 0 misaligned, 0 bank-context mismatches; 3814 B promoted
  to Observed (181 regions); evidence text separates artificial (RAM-patched e1-e7) from natural (e8, pre-patch e7).
Reachability: Observed in artificial scenarios is execution evidence only, not natural reachability.
Unresolved: 8964 B Static code (no-caller routines S6, purchase branch); consumers of
ScreenBaseAddrs/ScreenAttrAddrs; ExplosionFrameTables variant semantics ($06D9); BehaviorScripts
ids sharing the $F2 run; bank 0-4 per-screen splits; bank 5 $A749-$A7FF consumer.

## Round 2 redirect (attempt r2-a; input pass-002)

Record: analysis/redirect/r2-a/notes.md (Q1-Q6), evidence analysis/redirect/r2-a/evidence/.
- Code/data structural audit (new method: whole-ROM control-edge graph + transitive closure):
  0 control edges into Data/Padding or mid-instruction; 0 jsr/jmp-to-known-entry byte
  patterns inside any Data region; 8199/8964 Static code bytes lie on a static control path from
  Observed code; 765 B in 24 islands have no reference and were each inspected: coherent
  library-idiom code (unused bank 15 helper library, dead tails). No classification change.
- $F2 behaviour run: complete static writer domain shows ids $8D-$EF are never produced;
  the run is placeholder entries for unused ids $97-$EF plus stumble id $F0 (R2-3).
- Screen-address tables: their only neighbouring reader group (SetBgChrFromTableA/B) is
  itself unreferenced; generic data stands.
- Upgrade purchase executed (artificial e9): $30,000 cost (funds displayed x100), QbCondition
  -> 5; 125 B Static code observed (R2-1, R2-2).
- No separate ending in any mode (MainLoop_GameOver is mode-independent).
- Screen pages: UploadNametable1K contract ($0400 copy, $400-aligned pointers) gives a 1 KiB
  page grid for banks 0-5 with consumer labels (R2-5).

## Round 3 disassembly (pass-003; input pass-002)

- R2-1: e9.ctx.json.gz (r2-a upgrade purchase, artificial RAM-patched) 1458 roots; within Static
  code regions 692/1254/1258/1269/1285 all roots on the decode grid with banks [*,*,14,15];
  125 B promoted to Observed with an artificial-scenario note. Natural reachability not claimed.
- R2-4: evidence appended to the 24 r2-a island regions (structure supported, reachability
  unresolved, not called dead). Correction to r2-a Q1: closure.py ignored data-word edges;
  $92FB (103179..103199) appears as handler word `FB 92` in SfxScripts at $9131 (phys 102721,
  record after `E6 92 78`) and is thus an indirect jmp (SfxHandlerLo) target; IRQ $F5AE (rti) is the
  CpuVectors IRQ target. Other data-word hits listed by r2-a ($EDE8, $EF37, $F5BD, $F5AD) lie inside
  nametable/PCM data and are coincidental byte pairs. 22 islands / 743 B remain fully unreferenced.
- R2-5: consumer table for the 1 KiB grid (pair p -> banks 2p/2p+1): pair 0 = SelectRunPlays
  (PlayBookPagePtrs words 0-8, $8000-$A000) + SelectPassPlays (words 10-16, $A400-$BC00);
  pair 1 = SelectOptionPlays (words 0-9) + SelectDefensePage (words 17-19, A=0..2) + reserve QB
  $B400 / options $B800 / halftime $BC00; pair 2 = credits $8000 (+ $8400 read column-wise by
  ShowCreditsScroll), rookie/advanced play selects $8800-$9400, upgrade offer $9800, period end
  $9C00, goal-line defense $A000, title $A800, field $AC00/$B000, clock speed $B400, team select
  $B800/$BC00 (SelectTeams sets pair 2 before SelectTeamA/B). All 47 grid pages have a consumer.
Unresolved: 8839 B Static code (743 B unreferenced islands; rest statically connected);
ScreenBaseAddrs/ScreenAttrAddrs and bank 5 $A749-$A7FF consumers (generic data).

## Round 3 redirect (r3-a; input pass-003 + round-3 commentary)

Record: analysis/redirect/r3-a/notes.md (Q1-Q3 + rejection review). No map/state/source edits.
- Q1 sfx effect 2 / SfxSweepDown $92FB: only starter is ShowYardMarkerSprites (lda #$02/jsr PlaySfx,
  jsr at $AAC6); its fixed NmiCountdown-paced sweep lasts ~154 frames and ends with PlaySfx 0, while
  step 3 needs ~182 NMI ticks. Natural no-patch run (sfx2.py/sfx2b.py from duel_start.snap): step 2
  at frame 61, replaced at frame 154, step 3 never ran. Structure unchanged -> R3-1 (commentary).
- Q2 ids $8D-$96: Script_RotateFacing ($F1) never advances field +4, so id $8C (F2|F4 40 EE|F3 00|F1)
  parks on $F1 and cannot fall into $8D; with r2-a's writer domain no entry exists -> R3-2
  (commentary, plus RunRobotScript command-length wording).
- Q3: 40 unlabeled map Data regions keep pass-001 generic evidence although the source documents
  them -> R3-3 (editorial audit, map evidence/labels only).
Unresolved (non-actionable, see rejection review): reachability of 22 unreferenced islands (743 B),
consumers of ScreenBaseAddrs/ScreenAttrAddrs, bank 5 $A749-$A7FF, bank 11 $BCED; Static->Observed
provenance of statically connected code. No classification question remains (0 unknown).

## Round 4 disassembly (pass-004; input pass-003)

- R3-3 (verified/applied): 40 Data regions (label null, evidence "role/format not further
  resolved") relabelled from commentary data labels with consumer evidence (e.g. OffenseFormations
  -> LoadFormations $906E+35*play, MessageTexts -> ShowMessageBox $A0F7+128*msg, PlaySlotRobots ->
  GetSlotRobotForPlay, PlayReceiverSlots via BuildReceiverSlotsDown/Up, 111433 $B339
  PlaySelectHeadingTexts -> DrawPlaySelectTitle/DrawFormationTitle TextPtr immediates; others via
  direct abs,x reads). Roles are mechanical consumer roles; game meanings that the commentary marks
  tentative (play-book kinds) are not strengthened. No kind/bound/provenance change; no new
  classification question. Full list analysis/evidence/round4/r3-3-labels.txt.
Unresolved: unchanged from round-3 redirect (Static-only code reachability; generic-data consumers
of ScreenBaseAddrs/ScreenAttrAddrs, bank 5 $A749-$A7FF, bank 11 $BCED).
