# Redirect r1-a1 (round 1) - research notes

Input checkpoint: maps/pass-001.json (sha256 3be3da2c...1605) = maps/current.json; commentary
round 1 source (commentary/reading-after.asm). Server: tools/rpcd.py on a COPY of the state
store (scratch/r1a1/state-copy.json); ROM, map, state and source untouched.

## Tools (this directory)
- tools/x6502.py: minimal official-opcode decoder; tools/show.py bank16 addr len.
- tools/ledger.py: exact unknown complement (44 ranges, 1768 B) with neighbours and operand refs.
- tools/fragcheck.py -> fragcheck.json: per-gap structural code checks.
- tools/fixedcalls.py: bank-7 instructions referencing $8000-$BFFF.
- tools/exp1.py (E1 Read traces), tools/exp2.py (E2 run_until PC, bank context), tools/sumreads.py.

## Findings
1. L-003 CourtEdge data = CHR tiles (not nametable). StreamCourtEdge: record control byte 3
   (FlushPpuBuffer_Pairs = 16 pairs = 32 bytes, no terminator), PPU address $1B00+col*16,
   col = 0,2..40 (stop at $2A) -> 21 records x 32 = 672 B per side; ScrollEdgeTables words
   $B5B1 (side 1, scroll < $78) and $B851 (side 2, scroll >= $88). Union $B5B1-$BAF0 exact.
   E1 (e1-edge-summary.json): natural play from snap_scroll_mid.json, 408 frames: all 1344 data
   bytes + all 4 pointer bytes read in context [0,1,14,15], not artificial; CHR RAM
   $1B00-$1D9F afterwards equals $B5B1 block. Note: Read events include code fetches and an RTS
   dummy read ($B52B after StopObject's RTS at $B52A) - count only data subranges.
2. Small tables (L-004/L-006 sub_claims in analysis/leads.json): index domains proven from
   writers/loop bounds: ZoneCellTable (CourtZone 0..6), ZoneCellTable2, PlayerAttrTable
   (x=2..11), FoulTextTiles tail (FoulTextMode in {0,1,2}), TeamShortNames tail (teams 0..3),
   menu time digits tail (4 choices x 8 B from $A36C), MenuLevelCursorX (3 used + progression
   byte), Sprite0Template (x=3..0), PlayerCountTable (TitleChoice in {0,1}), DirCellOffsets
   (ObjDir*4; dirs 0..7 => 32 B; trailing 16 B generic data: unofficial NOP/JAM in every
   alignment, no refs).
3. VramStringPtrs ($C78C, 63 words) entries $21 -> 1:$AE48 and $36 -> 1:$AE99; QueueVramString
   format ($FD new record, $FE/$FF end) bounds them to exactly the two L-006 gaps (40 B, 19 B).
   Both ids are queued by bank-1 ending code (Ending_ShowRank and the step after the fade).
4. Branch fall-through defect in the round-1 analyzer (tools-round1/sa.py COMP heuristic reads
   ROM[a-2] without checking it is an instruction start). Only BMI $B16C and BPL $B43D lost
   their fall-through -> L-008 (20 B code). Other 4 false matches had their successors
   classified via other paths.
5. Implicit bank-0 calls from the fixed bank (commentary uncertainty): every fixed-bank
   JSR/JMP to $8000-$BFFF without a preceding `ldy #n; jsr $C159/$C15E` targets an address that
   round-1 coverage observed executing at the bank-0 physical offset (fixedcalls.txt check);
   only $AC31 (after an explicit bank-1 select earlier in the routine) is bank 1. Commentary can
   drop the "assumed" wording, citing observed coverage. $D9D6 table read: see E2 below.
6. Code fragments (L-009, 234 B) graded:
   strong - 0:$8DCA, $8FA3, $907D, $9F51, $A5CA, $AB29; 2:$80CF (identical to reachable $8001,
   orphaned when renderer 2 dropped the flip-check BEQ); 7:$C3FC (multiply), $C444 (sub twin of
   AddAToPtrZpX), $C458/$C462 (ClearMem parameter entries), $D33B.
   moderate - 0:$8B57 (dead JMP), $A004; 7:$C0D3, $C261, $C34B, $C4B3, $C71B, $D85F (dead JMP).
   Negative search: no absolute operand, no word in any data table (only DPCM/VRAM-string noise),
   all 8 inline JSR $C41C tables closed, only 2 indirect JMP sites (both resolved).
7. Residual (L-010, 11 B): lone $60 bytes after RTS/JMP - left unknown per evidence policy.

## Experiments
- E1 edge: tools/exp1.py edge 400 snap_scroll_mid.json -> complete reads (above).
- E1 dir0/dir1: 408 frames each, 0 reads of $8BC8 table in bank 0 or bank 1 (path not hit).
- E2: run_until PC=$D9D6 (untraced, seeded random input) to read effective PRG context; result
  inconclusive (no hit before the run time limit; see e2-summary.json). Static bank-0 argument stands.
- snap_scroll_mid.json: exported after snap_midgame + 38 x 16 frames seeded input (seed 3),
  court scroll crossing to the right; reusable for scroll/edge tests.
