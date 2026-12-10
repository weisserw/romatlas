# Round 1 redirect handoff

- Attempt dir: analysis/redirect/r1-a7/ (tools d65.py, refs.py/q.py, gapinfo.py, nb.py, tr.py,
  checkcode.py, proposal.py -> proposal.json, write_leads.py, rt.py/e2.py; evidence e1/e2/e3.json,
  PNGs, paused_timeout.snap.json.gz).
- Status: ended normally, not interrupted. Input checkpoint pass-001 (98.57%, 258411/262160;
  3,749 unknown B in 80 ranges). Map, state, commentary source and binary unchanged.

## Ready leads (all ranges, bank context, evidence in analysis/redirect/r1-a7/proposal.json)
| Lead | Scope | Unknown bytes -> |
|---|---|---|
| L-007 | Fixed SceneFrameTable handlers: $D86A scene 4 (observed, natural 3rd out), $D91B/$D93B scenes 8/9 (observed, Start time-out + A/B), $DAD0 scene $0F RTS, $DAD1 unref. menu routine, $DB29 metasprite | 265 code + 5 data |
| L-008 | Fixed unreferenced routines: NMI CHR-split variant $D6BA, MMC1 writers $E331/$E391, math $E957-$E9FE | 309 code |
| L-009 | Bank 13 ($A000 half of 16K bank 6, prg_banks [12,13,14,15]): Seq1 handlers 0-9 (coroutines via NextPathPoint), FormationStep/Handler 9, helpers $B937-$BC50, position/target/pose tables, metasprite; + correction 0x1BEC8+14 Data->Code (trampolines) | 1,060 code + 201 data |
| L-010 | Bank 5 (16K bank 2) $BB97: metasprite, unref. $BB9C sprite routine, 12-metasprite chain | 196 code + 349 data |
| L-011 | Small code gaps + split tables (banks 0,1,2,8,9,11,12,13); includes reopened $9B2F/$9B95 (beq $9B2E anomaly) and correction 0x3F76+7 | 630 code + 108 data |
| L-012 | Data: 7 consumer-anchored tables/strings ($8BAC/$A21A PPU address lists, $8A86 16x5, $B3C2, $BCE8, $AF33 strings, $8C32) + 25 data-run interiors | 617 data |
| L-013 | Nine lone RTS bytes after terminal instructions (confidence 0.5, review decision) | 9 code |
| L-014 | Far-call trampolines classified as generic Data (banks 0/1/9) | 98 B correction (no % change) |

Total: 3,749 / 3,749 unknown bytes have a proposed disposition (2,469 code, 1,280 data);
119 B data->code corrections. If all accepted: 100.00% classified. Every Code item verified by
checkcode.py (official opcodes, exact end, terminal last instruction); no control-flow target
into any proposed Data item. Code without a caller is Static, reachability unknown (not dead).

## Notes for disassembly
- Apply per item with map.annotate (offset/length/kind/prg_banks from proposal.json).
- 0x11BA5 ($9B95): beq at $9B99 targets $9B2E = operand byte of jmp $9BC2 (original-code
  anomaly); emit as label expression / raw bytes as the toolkit allows. This corrects phase-1's
  overlap rejection (investigation.md).
- 0x7AE4+1148 Data must be split to 0x7AE4+1141 before annotating trampoline 0x7F59+7.
- L-013 is policy-weak (unreferenced RTS); leaving those 9 B unknown is acceptable.
- Observed provenance only for fetched instruction starts ($D91B-$D95A all; $D86A partial, see e2.json).

## Deferred / rejected
- Sequence-1 runtime (home-run trot): needs a natural home run ($DE flag + runner status 4);
  random batting rarely produces one and a RAM patch would not show natural reachability.
  Structure is already supported statically; optional.
- L-006 remaining milestones (loss path, wrong/Amazons passwords, games 3-5, 2P pro park):
  no unknown range depends on them; camera cheat now visited (e3).
- L-005 semantic review of generic data: open, low priority (non-blocking).
- No rejection review needed (not a terminal handoff).

## Recommendation
Run disassembly round 2 to review and apply L-007..L-014, then commentary for the new code,
then a short redirect only for anything disassembly rejects. Toolkit: no new issues.
