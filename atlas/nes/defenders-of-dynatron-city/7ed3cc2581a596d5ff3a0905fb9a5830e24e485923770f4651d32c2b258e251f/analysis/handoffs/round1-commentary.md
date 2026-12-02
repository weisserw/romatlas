# Round 1 commentary handoff

## Status
COMPLETE for all currently classified source (checkpoint pass-001; classification unchanged at
94.91%, 13354 unknown bytes).  Editorial audit (final acceptance) intentionally left pending.

## Scope covered
- Prepared commentary/ from pass-001 (frozen before/, baseline.json, phase1-state.json).
- All 513 code regions / 25,527 code bytes in PRG banks 3, 5, 8, 9, 10, 11, 12, 13, 14, 15:
  1715 code labels (all JSR/dispatch/vector entries named; only 12 branch labels mechanical),
  325 routine/block comments, 232 hardware/RAM equates used in operands, 43 CPU-anchored ROM data
  labels, 46 cross-bank call targets named with the bank-context reason; every code run has a header
  or a "continues X" note; static-only code is marked with `; [Static a..b]` provenance markers.
- All 441 data blocks: phase-1 note plus code consumers (81 blocks) or an explicit "no consumer" note.
- All unknown blocks: boundary/uncertainty note; 11 blocks carry concrete leads (below).
- review.json: 1450 scaffold entries reviewed (summary + source location), 322 routine units.
- Method/tools: commentary/notes/*.ann + analysis/tools/commentate.py (rewrites labels/operands/
  comments of before/ only) and analysis/tools/review_update.py.  See commentary/progress.md.

## Readability assessment
Major systems are explained in source: NMI frame pipeline, MMC3 bank-switch retry protocol, reset/
level loop and LevelMode dispatch, column streaming/metatiles/floor map, VRAM queue, CHR-ROM text and
palette reader (texts/palettes live in CHR-ROM, read through PPU_DATA), message queue, IRQ status split,
sprite builder (frame-definition formats), object table layout (32 slots, companion slot X+16),
animation/script system (ScriptCmd + ChooseNextAnimation dispatch), joypad with auto-repeat, sound
driver, status bar, title/hero-select/roster/story screens, touch handlers, hero/enemy decisions.
Weaker spots (honestly tentative): game meaning of object types and several flags; immediates (sound,
message, animation IDs) stay numeric with meanings given in comments where known.

Examples: NmiHandler (bank 14 $C08E), MapPrgBankPair ($C34F), BuildMapColumn ($CB71),
BuildObjectSprites (bank 3 $BCBB), RunObjectAnimations ($CEFF), CopyChrTextRun (bank 15 $FB09),
SoundTick (bank 10 $80CA), GameplayMain (bank 8 $8C77), CheckLevelExit (bank 12 $8E6E).

## Verification
commentary.py verify: ok=true, byte_identical=true, source game.asm sha256 96a21813...b296
(commentary/verification.json).  Reading copy: commentary/reading-after.asm (refreshed).

## Questions for redirect (structural; classification not changed here)
1. Bank 14 $C026-$C06D (72 B unknown): unrolled LDA $0550+k,Y / STA PPU_DATA; entries selected by
   VramQueue handler bytes (bank 8 table $83B2: $C026..$C080 step 6). Very probably code.
2. Bank 15 $FE9C (3 B): JMP $FF8A; IrqVector low $9C set by UpdateSplitScroll -> IRQ entry; $FF8A-$FF9D
   unknown (bank 15 block 130970..130990).
3. Bank 15 $E9DB: CLC/RTS = AnimEndVector for LevelModes 3-7 (bank 5 AnimEndVectorLo/Hi).
4. Mode handler entries from ModeHandlerLo/Hi ($D5F9/$D601): mode 0 $840B (bank 8, 1220 B unknown),
   mode 1 $9A88 (bank 8, 1042 B), mode 6 $A09F (bank 9), mode 7 $A6CA (bank 9) - table-backed code entries.
5. Bank 13 $BF50: JSR target (5 callers in bank 12 with banks 12/13 mapped) inside unknown 114528..114596.
6. Bank 5 level tables: 70-entry parallel tables $BBCC..$BF1D (LevelTextPtrLo..LevelChrRecHi,
   consumers LoadLevelPointers/LoadLevelChrBanks) straddle unknown gaps (e.g. 48092..48161,
   48253..48281) - these gaps are likely table data.
7. Rejected dispatch targets: B13_ObjDispatch[11] $A5CF and ScriptCmd[87] $A046 (bank 13).
8. Bank 9 $A61C-$A62D precedes HeroSelectPage ($A62E, entry not classified); bank 9 $B871 entry
   CheckStageClear is static-only; bank 1 $BEC8/$BE10 and bank 11 $AE5B/$BA8A are call targets in
   data-classified or unknown bytes.
9. RAM overlap: Obj540 slots 16-31 share $0550-$055F with VramJobData; ObjAux460.. vs CheckpointRecord
   $0461-$0468 - confirm intended sharing at runtime if it matters.

## Remaining ranges
None for commentary of classified source.  Unknown ROM bytes remain unknown (separate classification work).

## Toolkit
TK-003 added (generated NES source lacks branch labels; data labels have file-offset values).
analysis/toolkit-issues.md.
