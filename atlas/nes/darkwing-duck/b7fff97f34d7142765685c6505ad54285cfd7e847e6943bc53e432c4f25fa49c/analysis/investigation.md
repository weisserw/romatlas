# Investigation ledger

## Round 1 - disassembly pass (checkpoint pass-001)

Game: Darkwing Duck (Capcom/Disney 1992), NES MMC1, PRG 8x16 KiB, CHR 16x8 KiB.
MMC1 runs with the last 16 KiB bank fixed at $C000 (8 KiB banks 14/15); every observed
context had slots 2/3 = 14/15. PRG switching only through $FF55 (A = 16 KiB bank,
serial writes to $FFF0); CHR via $FF21 ($BFFF) and $FF3B ($DFFF). No mapper writes
outside the fixed bank (byte scan of STA/STX/STY/INC to $8000-$FFFF).

### Regions classified and evidence

1. Header (16 B, Data) and CHR ROM (131072 B, Image): hardware role; no $2007
   read opcode anywhere in PRG.
2. Vectors: every 16 KiB bank ends with NMI=$C000, RESET=$FFE0, IRQ=$FFE0 (6 B Data
   each), an 8-byte reset stub (SEI; INC $FFE1; CLD; JMP $FE00; Code, Static except
   the bank-7 copy which was executed) and 18 bytes between stub and vectors (Data).
3. Observed code (17,513 B): every instruction start had an actual opcode fetch in
   round-1 traces (8056 instruction starts; analysis/evidence/round-01/observed-insn.json).
   Contiguous instruction boundaries merged into runs; views use [pair,pair+1,14,15] for
   switchable banks and [null,null,14,15] for the fixed bank.
4. Static code (25,139 B incl. the seven 8-byte reset stubs; provenance Static, confidence 0.8), two sources:
   - Direct successors of classified code (branches, JMP abs, JSR targets, JSR
     continuations) restricted to the fixed bank or the same 16 KiB switchable bank,
     official opcodes only, no overlap with other boundaries. JSR continuations are
     not followed when the callee pops below its entry stack depth within 16 linear
     instructions (inline-data dispatchers such as bank 6 $8023 and fixed $C2B0), when
     an observed call site of that callee never fell through, or for $FF55 calls from
     switchable banks.
   - 25 split lo/hi jump tables consumed by `LDA lo,Y; STA $00; LDA hi,Y; STA $01;
     [push return]; JMP ($0000)` dispatchers (analysis/evidence/round-01/dispatch-tables.json).
     Main object-type dispatcher bank 12 $8000 (types < $47, 72-entry tables
     $825F/$82A7, handlers start right after at $82EF); second object set bank 2 $8814
     (types $47-$7F; 128-entry tables $8836/$88B6, entries 0-70 all point to $8936);
     per-object state tables (`LDA $04D0,X; AND #$0F; TAY`) where hi-lo = entry count and
     the hi table ends exactly at the first handler. All targets begin with official
     opcodes; the follower found no boundary conflict. Bank 2/3 handlers were never
     executed (object types >= $47 not spawned in round-1 play).
   Tables themselves: 50 Data regions (labels JumpTblLo_/JumpTblHi_xxxx).
5. Generic data (79,560 B of the 80,420 B PRG Data total; confidence 0.75-0.85): unknown gaps (or sub-ranges) with
   >= 30% BRK/unofficial opcodes on linear decode, or uniform runs >= 8 bytes, with no
   direct JSR/JMP/branch reference from classified code; a 16-byte margin around any
   plausible >= 7-instruction code chain is kept unknown; gaps right after a JSR whose
   continuation was suppressed need >= 50% bad ratio. Consumers (indexed reads from
   classified code) are cited in the region evidence when present. Banks 0, 1, 7, 9, 11
   are almost entirely data (no observed or static code; 40-60% non-instruction ratio).

### Attempted leads / experiments

- Stage warp: RAM $31 = stage index, written at the YES/NO prompt: verified for 0-6
  (stages load and play). $31=7 -> soft reset to copyright; $31=8 -> game-over menu
  (artificial). See analysis/scenarios.json S05/S08/S09.
- Natural game over by repeated falls: one death/respawn observed; further lives not
  exhausted within 720 frames (deferred, low value).
- Boss/stage-clear/ending: not reached; RAM contract for section/boss trigger unknown
  (L-001).
- Static discovery via analysis.discover_context: not usable for this mapper because
  every JSR stops propagation (TK-003); replaced by the local bounded follower in
  analysis/evidence/round-01/tools/build.py (decisions logged above).

### Remaining unknown (8,000 B)

Per bank unknown: b0 1137, b1 91, b2 1508, b3 225, b4 1401, b5 155, b6 128, b7 52,
b8 1284, b9 310, b10 87, b11 1016, b12 29, b13 63, b14 376, b15 138.
Mostly (a) code-like islands without a known entry (L-002, L-003, L-004, L-005),
(b) margins around suspect chains inside data (L-007), (c) the bank-2 pre-dispatcher
block (L-006). Unknown bytes were not claimed unused.

## Round 2 - disassembly (checkpoint pass-002)

Verified each r01-redirect-a proposal against ROM bytes and the pass-001 map before annotating
(analysis/evidence/round-02/verify-log.txt; tools in analysis/evidence/round-02/tools/):
- Code proposals: official-only linear decode, targets on instruction starts, terminal RTS/JMP
  or join to an existing instruction start, caller bank selection (JSR $FF55 with A=2/A=4).
  L-004's proposed start $9808 is mid-instruction; real entry $9800 (callers $C264/$CAD1/$F8C2);
  code 0x11810-0x119f8, last instruction BNE $99DC always taken (A=#$F8).
- Data proposals: no branch/JMP/JSR target or observed fetch inside; long plausible chains
  inside were uniform fills ($81/$FD/$DD/$F0) or monotonic hi-byte tables; every L-016 range
  has an indexed consumer; L-013 script parse tiles $8049-$8BAE; L-005 tables follow JSR $8023
  and all words hit bank-3 instruction starts; record run $8AB3-$8C56 flag byte every 4th byte.
- L-020: region 177 ($A4EE-$A4FF b9) decodes NOP $F906/ISC/BRK and overlaps sprite-offset
  records $A4DB/$A4F1 (tables $AF27/$AFAF): runaway fetch -> Static data.
- $F68F-$F694: CMP #$10 / STA $11 / BCC $F679 between RTS $F68E and exit $F695; data-flow
  consistent with the routine ($11 stored then consumed by SBC $11 at $F679) -> Static code 0.5,
  no caller (reachability unknown). Strongest competing interpretation: unreferenced filler data;
  no table pattern or consumer supports it.
- Structural vs reachability: all new code is Static; artificial redirect fetches (E2/E2b/E2c)
  are cited in evidence text only. No routine is claimed unused.
Result: 0 unknown bytes. Remaining work is commentary for new ranges and optional gameplay
(bosses L-019, ending completion) for reachability evidence.

## Round 3 disassembly (pass-003, input pass-002)
- L-021 verified from ROM bytes and SpawnFromList code (not just redirect notes): template base
  $8AB3 / health base $8C57, Y=4*type; type indices over all 7 SpawnTypeLists max 104 with $FF
  terminators (stage-6 list ends at $8AB2, adjacent to $8AB3) -> 105 records each. Health bytes
  1-3 are zero in every record. Remainder $8DFB-$8EFF: 5 zeros then alternating 32-byte $FF/$00
  blocks (not a pure $FF fill as the r02 note said); kept generic data 0.75.
- $F68F-$F694: 0.6 (carry-contract consistency); reachability still unknown.
- Observed-provenance upgrade from r02 boss/ending runs NOT applied: the 816 fetches come from
  RAM-patched artificial states (snapshot evidence/bossroom0.snap.json is available), which show
  execution only in artificial scenarios; they remain cited in evidence text and
  analysis/redirect/r02-redirect-a/observed-new.json. Provenance left Static, structure unchanged.
