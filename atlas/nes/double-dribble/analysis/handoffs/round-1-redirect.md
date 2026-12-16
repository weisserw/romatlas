# Round 1 redirect handoff (attempt r1-a1)

Status: COMPLETE with ready leads -> recommend another disassembly cycle.

## Scope / checkpoint
- Input: maps/pass-001.json (sha256 3be3da2c...1605) -> generated/pass-001; commentary round 1
  (commentary/reading-after.asm). 1768 unknown bytes in 44 ranges (ledger:
  analysis/redirect/r1-a1/unknown-ledger.json). ROM, map, state, source unchanged; server ran
  on a copy of the state store.
- Research records: analysis/redirect/r1-a1/ (notes.md, fragcheck.json, fixedcalls.txt,
  e1-edge-summary.json, e1-dir-summary.json, tools/, snap_scroll_mid.json).

## Findings
1. L-003 is CHR-RAM tile data, not nametable columns: StreamCourtEdge uploads 21 x 32-byte
   records (control byte 3 = 16 pairs) to PPU $1B00-$1D9F from ScrollEdgeTables words $B5B1
   (left) / $B851 (right) -> exact extent $B5B1-$BAF0. Natural-play Read trace (E1) read all
   1344 bytes + the 4 pointer bytes in bank context [0,1,14,15]; CHR RAM afterwards matches.
2. Every small data-like gap has a consumer index-domain proof (L-004, L-006 sub_claims),
   including two bank-1 VRAM strings ($21 -> $AE48, $36 -> $AE99) found in VramStringPtrs.
3. The round-1 local analyzer dropped two branch fall-throughs ($B16C BMI, $B43D BPL) through a
   faulty complementary-branch heuristic -> 20 bytes of ordinary static code (L-008).
4. The remaining code-like fragments decode exactly, join classified code at instruction
   boundaries, target only classified instruction starts and match neighbouring idioms
   (2:$80CF is a byte-identical copy of reachable $8001) -> structural code proposal L-009.
5. Commentary assumption "fixed-bank calls to $8000-$BFFF assume bank 0" is supported: every
   such target was observed executing at its bank-0 physical offset (fixedcalls.txt + round-1
   coverage). FindOpenCellAhead's $8BC8 read: bank 0 by static contract (same routine calls
   bank-0 $8C36/$9097 with no mapper write); E2 runtime PC check was inconclusive (no hit in budget, e2-summary.json) and is not required.

## Ready leads (analysis/leads.json)
| ID | Bytes | Recipe |
|---|---|---|
| L-003 | 1344 | data 13761+1344 (CourtEdgeTiles; may split 672/672), cite E1 |
| L-004 | 93 | data: 0:$8452(14) $8BC8(48: 32 table + 16 generic) $9938(2) $9EB3(10) $AC73(7) $B52B(4) $BB6A(2); 7:$C0FC(4) $C3BA(2) |
| L-006 | 66 | data: 1:$AE48(40) $AE99(19) VRAM strings; $A389(3) time-digit tail; $A58F(4) |
| L-008 | 20 | code Static: 0:$B16E(12) $B43F(8) |
| L-009 | 234 | code Static, reachability unknown, 20 fragments (strong/moderate grading in notes.md); reviewer may reject moderate ones |
Expected if all accepted: +1757 B (98.65% -> 99.99%); residual 11 B (L-010).

## Rejected / deferred
- L-010 (11 B, lone $60 after RTS/JMP: 0:$8FA2 $9017 $90B2 $A5C9; 7:$C140 $C476 $C689-$C68A
  $CDA3 $CEB7 $D989): no reference; an unreferenced RTS alone is insufficient (evidence-policy).
  Missing fact: a caller/table/observed fetch. Blocked, not actionable.
- L-001/L-002: superseded (split into L-004/L-008/L-009/L-010).
- L-005 gameplay (in-play dunk, fouls/free throws, overtime, natural full game): deferred - no
  unknown range depends on it; ending/loss/half-time/versus already visited (scenarios.json).
  Next recipe if wanted: enter free throws via StartFreeThrows contract ($98A3: FreeThrowPending
  $FF, ball state $0B, InboundState $FF) from snap_midgame.
- L-007 sound byte-code semantics: optional, no classification gain.

## Commentary follow-ups (next commentary pass)
Rename/explain CourtEdgeColumns as CHR tile sets (and ScrollEdgeColumn as tile-record index);
TeamShortNames values look like palette colours (re-check name); drop "assumed bank 0" wording
for observed implicit bank-0 calls.

## Recommendation
Run disassembly round 2 with L-003, L-004, L-006, L-008, L-009 (then commentary + redirect).
Not terminal; no rejection review required. Toolkit: no new issues (analyzer defect is in local
analysis/tools-round1/sa.py, not the toolkit).
