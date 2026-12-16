# Editorial audit (round 3 final acceptance, pass-003)

Scope: final editorial acceptance of the current commented source (commentary/source/game.asm,
generated from commentary/notes/*.txt by tools/annotate.py) against checkpoint pass-003.  Prior
reviews (889 scaffold entries, 874 units from round 3) were reused; there was no whole-source
reread.  Targeted searches only, with fixes where a concrete inconsistency was found.

This audit covers readability and editorial consistency.  It is not whole-ROM classification:
1 byte stays unknown (bank 12 $86DC, L-019, explained in source and uncertainties.md).

## Checks and findings

| Check | Finding | Action |
|---|---|---|
| Raw ROM operands where a table could be named | 264 indexed reads of tables in generic data regions had no label | 129 data labels added (notes/08-final-labels.txt); 109 are labels at the data, 20 are header equates (see below). 20 raw ROM operands remain on purpose |
| Labels that would split a routine | A data label between two parts of one routine ends the ca65 @local scope; a first build renamed 29 branch labels to Top_xxxx names | Those 20 tables are header equates with a marker comment at the data site. No existing label was renamed (label diff against the pre-audit source: additions only) |
| Fixed-bank reads of $8000-$BFFF | Phase-1 context resolved ResetRaceState $8145 to bank 0, but the code maps PRG_BANK1 (8K bank 2) | These reads stay raw (O overrides): $8125/$8145, $8142/$8143 in fixed code, $A5B0-$A9B0 |
| Contradictory names | PRG_BANK1_SPRITES: roadside sprites are drawn with PRG_BANK0_ROAD from 8K bank 1 | Renamed to PRG_BANK1_SCENERY; constant comments and HEADER bank list corrected |
| Misleading symbols | ClearRam used variable names (PpuCtrlShadow, RoadCurveOffset, Var_0300, OamBuffer, RoadObjType) as page bases | Changed to raw page bases $00/$0200-$0500, matching the existing $0600/$0700 |
| Stale numeric aliases (code) | StartSoundEffect `sta $0742,x` with X=$7C-$7E | Now `SndFxVar_07BE-$7C,x` with an inline note |
| Stale numeric aliases (comments) | Comments cited raw table/RAM addresses that now have names ($8142, $A1A0, $9A35, $8A1F/$8A39, $A40B/$A41D, $906A/$909C, $EBE6, $0637/$0638, $03AA, $07DB, $0570, ...) | Rewritten to the symbols. Address ranges, vectors and PPU addresses are left as numbers |
| Misleading certainty | "Unreachable" on L-017 fragments; "never mapped" for 16K bank 4; DrawSceneryRows "is unreachable" | Now "statically unreachable", "not selected by any SetPrgBank value in the classified code", "no static path ... apparently not drawn" |
| Inaccurate prose | State07_PitStop said the pit picture comes from "pointer $AB25"; $AB25 is actually the initial OAM list | Corrected (PitStopOamInit) |
| Ambiguous bank wording | DrawRoadsideSprites "drawn from bank 1" (8K or 16K?) | "8K bank 1 (mapped with PRG_BANK0_ROAD)" |
| Generic placeholders | Var_xxxx, SndChanVar_xxxx, SndFxVar_xxxx and RoundVar006B remain | Kept as address names: their roles are not established (documented convention). No Top_/Sub_ placeholders remain |
| TODO/FIXME/??? | none | - |
| Completion wording | HEADER says pass-003 classifies all but 1 byte; nothing claims whole-ROM completion | - |
| Review inventory | 889/889 entries reviewed with summary and source; 1003 units, all reviewed (874 plus 129 new table units) | Data-unit source lines now point at the label line (local tool fix) |

## Remaining limitations
- New table names are mechanical where the purpose is not known (e.g. OpponentTable_DDAA,
  GpResultTilesA, SndTable_8B94).  Extents are the read range or the gap to the next label.
  Inside large generic regions they are inferred.
- 20 raw ROM operands remain on purpose: 7 `jmp $C096` in the reset-stub copies, `bit $877C`
  and `$8125`/`$8126` (no static context), 4 fixed-bank reads overridden above and 6 status-bar/horizon
  reads in DrawRaceNametables/DrawHorizonStrip.
- Branch-level commentary in the longest handlers covers only the main phases, as in round 3.
- The audit tool checks inventory, a fresh byte-identical build and the reading copy.  It cannot
  judge prose quality; this file records the editorial judgement.
