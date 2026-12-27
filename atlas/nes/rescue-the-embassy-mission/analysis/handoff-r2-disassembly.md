# Handoff: round 2, disassembly (pass-002)

Status: finished. ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown). File 0x1C2E5 is still unknown, so classification is not complete.

- Map: maps/current.json = maps/pass-002.json = analysis/state.json, SHA-256 85acbef2647bdfbdd4cede768cc94dae4e339a5bf481717b80519607ae4917ec. Rebuild byte identical (analysis/pass-002-verification.json).
- Previous checkpoint maps/pass-001-final.json is unchanged. commentary/ was not touched and is still keyed to it.
- Exact list of changes for the carry-over: analysis/r2/changes.json (`removed`, `added`, `edited`, each with file offset, length, CPU address and label).
- The map is rebuilt from pass-001-final by tools/corrections_r2.py, which also holds the checks.

## What changed

1916 regions became 2100. Kinds and byte counts are the same. 56 regions were replaced by 240 covering the same 18,249 bytes, and 39 were edited in place.

| Place | Change |
| --- | --- |
| 0:$A000, $A680, $AA80, $BE54 | Relabelled: street map, street metatiles and palettes, facade palettes |
| 0:$AB80-$BE53 | FacadeMap (4096) and FacadeMetatiles (724); the old cut at $BE40 is gone |
| 0:$8C59-$8C90 | Four pointer lists relabelled TitleLetterSizes_0 to 3 |
| 0:$8C91-$9121 | TitleLetterSizes_4 and 35 letter sprites |
| 4:$9410-$A631 | Six SearchlightPath regions; the old cuts at $9AD9 and $A4AC are gone |
| 5:$8BF7-$8D9A | RopeLayoutFrames_0 to 5 relabelled, then RopeLayoutFrames_Fall and seven RopeLayout regions |
| 6:$8072-$8BED | 15 TransitionMask regions (relabelled) |
| 6:$A685-$AA8E | VisibilityListPointers and 151 VisibleFromView lists |
| 0:$80BF, $80F0, $895F; 4:$854D; 5:$924A; 7:$C679, $ED15 | Joined with the region that followed (old cuts at $80C1, $80F2, $8961, $854F, $924C, $C67B, $ED17) |
| 4:$A638, $A68D, $A6EE | Relabelled SearchlightSet_0, _2, _1 |
| 6:$8010 | Relabelled ReadTransitionMask |

Evidence text only: 4:$8815, $8E05, $8E0C, $8E13; 6:$92F7; 7:$EF39, $EF5E, $F3C1, $F3CF; the 15 callerless blocks and the 11 regions reached only through them.

## For commentary

- The old second names of the seven joined tables (for example MissionTimeSeconds at 7:$C67B) are now inside a region. Keep them as labels within the data (`S` lines) or write base+2.
- The same applies to SearchlightPath_1_End, SearchlightPath_4_End and FacadeMetatiles_Last, which are no longer region starts.
- The `S` lines for title letters, rope layouts, facade metatiles and visibility lists now sit on real region starts.
- SearchlightSet numbers in the map follow the pointer table, so $A68D is entry 2 and $A6EE entry 1. The commentary series numbers them by address, the other way round.
- 7:$EEBC: only its first 14 bytes have no caller. $EECA-$EEE8 is live, so "no caller" must not cover the whole routine.
- 7:$EF39, $EF5E, $F3C1 and $F3CF have callers. Only the instructions at $EF41, $EF66, $F3C5 and $F3D3 are never taken.

## Leads

- LEAD-06 verified: all 223 proposals accepted with the proposed boundaries and labels; evidence texts rewritten. None rejected.
- LEAD-07 verified, with one correction: the callerless blocks hold 568 bytes, not 599. With the 309 bytes reached only through them the total is 877.
- No ready leads remain. File 0x1C2E5 was not reopened: no new evidence.

## Not done

- No gameplay was run; analysis/scenarios.json is unchanged.
- Use of 6:$A54B and of the unrequested sounds and dissolve patterns is still unknown (no selector found).
- Scratch: logs, unused experiments and the intermediate snapshots of route 17 were deleted. tools/routes/17_mission_natural_search.py makes them again from scratch/menu.snap; the finished input lists are in analysis/redirect/r1-a1/.

Toolkit: no new issues found; see analysis/toolkit-issues.md for the three earlier ones.
