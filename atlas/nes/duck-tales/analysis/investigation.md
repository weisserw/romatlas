# Investigation ledger

## Round 1 disassembly (checkpoint round-01-disassembly)

Game: DuckTales (Capcom, NA), UxROM 8x16 KiB PRG, CHR-RAM. Fixed 16K bank 7 at $C000 (8K banks 14,15);
switchable window $8000-$BFFF selected by BankSelect $FFDE (records current bank in $E7) / $FFE0 (temporary,
used by NMI) through the bus-conflict table $FFE5-$FFEB. Vectors NMI=IRQ=$C000, RESET=$FEE0.
Architecture notes: cooperative task scheduler at $FF35 (task slots at $80+4n: state, saved SP; yield $FFAC /
wait-X-frames $FFA5; first task created at reset = $D4E6 via $FF7D); NMI at $C000 does OAM DMA, PPU
buffers ($0400/$0440 lists via $C139/$C15E), controller read $C1AB ($14 new, $16 held), then sound driver
in bank 3 ($8003 per queued command, $8000 per frame). CHR-RAM page uploader at $C344.

### Method
- Toolkit static discovery stops at every JSR and indexed store on mapper 2 (toolkit-issues TK-002), so a
  local bounded recursive descent (analysis/round-01/tools/descent.py) was used. Rules: stop at RTS/RTI/
  JMP(ind)/BRK/unofficial opcodes; follow JSR targets; continue after a JSR only if the callee reaches
  RTS/RTI without popping its return address; inline JSR dispatchers ($8554 bank 3) parse word tables bounded
  by the lowest entry target; split lo/hi jump tables (lda LO,r/sta ptr; lda HI,r/sta ptr+1; jmp (ptr)) use
  count = HI-LO with all entries required to resolve in-bank; pushed-return idiom (lda #hi/pha/lda #lo/pha)
  continues at the pushed address+1; known-constant flags make branches always-taken (lda #imm; bne,
  branch-pair complements) with invalidation at jump targets; bank window tracked through `lda #n; jsr $FFDE`.
  Fall-through after a JSR to a $8000-$BFFF target with unknown window is assumed (fixed-bank continuation).
- Seeds: vectors, task $D4E6 and all observed context roots (5729 unique ROM opcode addresses from the
  traced tour of title/land select/all 5 lands, analysis/round-01/ctx2.json).
- Sanity: the final traversal reached **zero** invalid/unofficial opcodes and no instruction overlap conflicts;
  every observed opcode address is inside the static set.

### Results
- Code: 28,410 bytes (12,033 observed-execution bytes in Observed regions, rest Static).
  Per 16K bank: b3 2,375; b4 186; b5 1,317; b6 11,586; b7 12,946.
- Data (Static): iNES header, vectors, bank-select table, 2 inline jump tables (bank 3 $85C3/$87BB),
  8 split jump tables incl. bank 6 object-handler table $802C/$806F (67 entries; HI table ends exactly at entry 0 = $80B2).
- Data (Observed reads): 27,648 bytes of 256-byte page runs in banks 0-2 read during land loads (S03),
  consistent with the CHR uploader; listed in analysis/round-01/chr_pages.json.

### Open / not attempted (see leads.json)
- L-R1-01 bank 3 sound data; L-R1-02 sparse level/metatile tables (banks 0-2,4); L-R1-03 RAM contract for
  bosses/ending; L-R1-04 fixed-bank residual gaps (indirect task entries, interleaved word tables);
  L-R1-05 bank 5 and bank 6 tail; L-R1-06 dispatcher $C2C8 without callers.
- Reachability: Static regions are structural claims only; no claim that unexecuted static code is reachable
  or unused.

## Round 1 redirect (attempt r01-a) — see analysis/handoffs/round-01-redirect.md
- Static: CHR record lists decoded (chr_lists.json), LevelGfxBank metatile/block bounds, 200 screens in bank 4,
  sound header table extent, bank-5 sprite/text tables, bank-6 spawn lists/templates, bank-7 tables and
  SectionScrollSteps routines; return-contract continuations (L-R2-01).
- Runtime (artificial): E1 death path observed; E2 final sequence observed; E3 preset warps did not reach bosses.
- Remaining: $8512-$8513 ambiguous; bosses/ending reachability (exit-screen trigger recipe in scenarios.json S04).

## Round 2 disassembly (checkpoint round-02-disassembly)

Input: state restored from analysis/state.json (round-01-disassembly classifications preserved; tools copied to analysis/round-02/tools, run logs/frames analysis/round-02/runs; pre-pass copy
scratch/r02/state-before-r02.json). Tools: scratch/r02/ (common.py decoder over the current map, v_ledger.py,
v_data.py, v_refs.py, prev.py, dis.py, annotate_r02.py, count.py, covchk.py, boss.py/boss2.py/cont.py/ending.py).

### Independent verification of redirect leads (r01-a ledger)
- Conflict check (v_ledger.py): decoded all 12,825 instructions of classified code (0 invalid) and collected every
  branch/jmp/jsr target and absolute data operand with bank context. **No proposed Data range contains a control-flow
  target** from classified code; no ledger range overlaps classified bytes; ledger tiles all 74,703 unknown bytes.
- CHR pages (L-R1-01/02): own decode of UploadChrSet ($C358/$C363 x11) and StreamChrStep ($C563/$C583 x32) record
  lists (format confirmed against the consumer code): pointer-table min targets = hi-table ends ($C36E, $C5A3);
  0 of the 58 unknown CHR-page ledger pages unnamed.
- LevelGfxBank tables: GetMetatilePtr computes $B3+(hibit<<2|n>>6) high byte -> $B300-$BAFF; Block tables are
  abs,x 256-entry tables at $BB00-$BF00 (labels BlockTileTL..BlockAttr).
- Sound (L-R1-01): SoundHeaderTable 56 words, min target $8AB0 = table end, max $A7F9; $A8F3-$A8FF zero pad.
- Bank 4 (L-R1-02): 10 layouts use screen numbers {0..199, $FF empty}; GetScreenDataPtr = $8000+72n -> $8000-$B83F.
  Message ptrs (refs $ED53/$ED58) min target $B8AC = table end; last $AE terminator $BC48; fills uniform.
- Bank 5 (L-R1-05): Frame/Layout/Anim pointer tables: min targets $823B/$9871/$AFA1 each equal the end of the
  preceding table; 4 frame entries = $04C0 (RAM placeholder). $B519-$B57F is an all-zero run without a direct
  consumer -> generic data (narrowed from "consumer-referenced").
- Bank 6 (L-R1-05, L-R2-02): SpawnPtrTable (LoadSpawnTablesX, 10 fields x 9 maps) -> 45 targets $B205-$BD60 plus
  $B0AA empty list. Narrowed: per-map template ids max $77 (-> $BFF5); $BFF6-$BFF9 is one more same-shape record
  (kept in the template region as data). 22 handler tables all have consumer refs at their start; 3 $FF runs uniform.
- Bank 7 tables (L-R1-04): consumer refs at/near each start except $FFEC-$FFF9 (14 bytes between BankSelectTable
  and vectors, no reference/entry; generic data).
- Code (L-R1-04/06, L-R2-01): every code range decodes with no invalid opcode and ends exactly at the next
  classified instruction/table; L-R2-01 callees verified to return (prev.py / dis.py listings). $CA4A-$CC84: own
  descent from the 5 new jump-table targets covers it contiguously. Uncalled routines accepted as Static code with
  confidence 0.8 (complete routine contracts between rts and classified code); $E521-$E528 accepted with 0.6 after
  a new coherence check: `lda $16; and #3; sta SlideDir($72); bne $E54A` where $E54A (classified) is `lda $72`.
  Reachability of uncalled routines unknown; not claimed unused.
- Retained unknown: bank 3 $8512-$8513 (`a9 07` between `jmp $8228` and branch target $8514; no reference; the
  loaded value is immediately overwritten). Code-vs-data remains materially ambiguous; no new evidence.

### Result
129 regions annotated (74,701 B: Static data 73,742 B incl. CHR pages, Static code 959 B).
Generated source verified byte-identical (scratch rebuild and checkpoint round-02-disassembly).

### Gameplay progression (artificial RAM shortcuts; see scenarios.json S04/S05)
- Boss rooms: patch Section ($F1) = ExitSection[$D04D][land] and ObjXHi ($0730) = ExitScreen[$D052][land] from
  traces/lvlN.snap (+2 frames). CheckSectionExit fires, transition via map 5, then ScrollLock=$FF, boss music,
  BossHP=5. Land 0 via preset warp $7E=$90 + ObjXHi=4 (scratch/r02/boss.py); lands 1-4 via direct patch (boss2.py).
- Execution in all these runs: no instruction fetch from a Data or unknown byte (covchk.py) — the classification
  is consistent with the new runtime evidence.
- Lands 1-4 boss rooms reached (ScrollLock=$FF, BossHP=5): logs analysis/round-02/runs/bl1..4.log, frames bl?_c.png. Land 2's
  background shows mixed tiles (section patched without a reload) - artificial state. Bosses were not defeated (bounded
  inputs only).
- Ending: lvl0.snap +2 frames, write $A0=$1F, $AC (SpecialScene)=1 -> MainLoop calls FinalSequence: tally, music 5,
  Land=9 ending map, ShowEndingScreen; $E1EC-$E1F8 executed (ending counter $24 -> 2), Scrooge ending scene rendered
  (runs/en_6.png, en_end.png, ending.log). Artificial state; credits not followed beyond ~1000 frames.
- covchk (runs/covchk.txt): zero executed bytes outside Code regions in all 7 runs.

### Lead outcomes
L-R1-01, L-R1-02, L-R1-04, L-R1-05, L-R1-06, L-R2-01, L-R2-02 verified (narrowings noted above);
L-R1-03 advanced (all 5 boss rooms and the ending scene visited under RAM shortcuts; natural reachability not claimed).

## Round 3 disassembly (2026-12-07) — leads L-R3-01..03 applied; 0 byte change

Input: analysis/state.json (round-02-disassembly, 131,086/131,088). Tool: analysis/round-03/tools/annotate_r03.py
(map.annotate edits by id; offset/length/kind unchanged). Checkpoint round-03-disassembly, byte_identical=true.

- **L-R3-01 verified** (data-in-code overlap, note only). Bank 6 $ACE2-$ACEC: `lda #$01 / sta $0770,x / inc $0700,x /
  jsr $F312`; SetObjSpeedXFromTable $F312 does `asl / tay / lda $F330,y / lda $F331,y`, so HoppingThief (A=1) reads
  $F332-$F333 = `a9 00`, the first instruction of FindSolidObjectX. Artificial read trace
  analysis/redirect/r02-a/x2_inject.txt (4 Read events, phys 127810/127811; ObjSpeedX=$A9, ObjSpeedXHi=$00).
  ObjSpeedTable (region 506) stays 2-byte Data; $F332 stays Code (region 338, observed fetches). Evidence notes appended
  to both. Reachability of the entry-1 read under natural play: unresolved (thief natural spawn not observed).
- **L-R3-02 verified.** $E520-$E528 = `60 | a5 16 29 03 85 72 d0 21`; bne -> $E54A (`a5 72`, PlayerMoveIfInput);
  fall-through $E529 classified; same latch idiom as PlayerWalk_slippery (which inserts `beq @done`). Region 520
  confidence 0.6 -> 0.8 with constraints (a)-(d). The other seven uncalled routines stay Static code (0.8).
  Reachability unknown (refsearch.json: no reference); not labelled dead.
- **L-R3-03 verified (commentary matter).** LandGfxBankTable $DA10 = `01 02 02 03 03 01 00 03 03`. Code stores to
  SubMapRequest $78 occur only at three `sta $78` sites: `lda #$81` (sign/sub-map entry), `lda #$82`, and EnterSubMap's
  own `and #$0F` rewrite; no abs/inc/shift writers in code. Land writers give 0-5 or 9 (or a stack restore). Hence
  EnterSubMap selects maps 6+n with n in {1,2} = maps 7, 8 only; map 6 (LandGfxBankTable[6] = bank 0) is never
  selected; SubMapSpawnIndex,x reads only $DFCF/$DFD0 (its base $DFCE is the rts byte). **For commentary:** correct the
  EnterSubMap note ("map 6+n, n=1..2"), uncertainties.md "sub-maps 6-8", and the LandGfxBankTable note (entry 6
  unconsumed); label SubMapSpawnIndex as base-1 overlapping the rts.
- **L-R3-04 not retried** (blocked, accepted rejection review; no new entry evidence). Bank 3 $8512-$8513 remain Unknown.
- Gameplay: not repeated (S01-S08 milestones already visited, analysis/scenarios.json).
