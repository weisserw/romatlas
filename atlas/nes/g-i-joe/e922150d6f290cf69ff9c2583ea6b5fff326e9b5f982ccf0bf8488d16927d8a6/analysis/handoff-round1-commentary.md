# Handoff: round 1, commentary

- **Scope:** all 393,232 bytes of checkpoint pass-001-r2. The map and analysis/state.json were not changed. The phase was reopened once for branch labels, control flow and constants; this version replaces the first handoff.
- **Source:** commentary/source (game.asm, symbols.inc, prg00-prg15.asm, chr.asm). Start with the reading order at the top of game.asm.
- **Rebuild:** notes live in commentary/annot; see the README there. mksource.py overwrites hand edits in source/.

## Verification (2026-12-15)
- `commentary.py verify`: byte_identical true; also run after the notes of each bank.
- archive.py recipe/render in a temporary directory gives the same 23 source files. Nothing was archived.
- review.json (line locations) and reading-after.asm were refreshed after the last source build.
- input/game.nes is unchanged (sha256 e922150d...d8a6).
- Static reading only; the emulator was not run in this phase.

## Coverage
| Bank | Routines | Other code labels | Generated labels | Uncommented runs of 20+ instructions | of these 40+ | Longest |
|---|---|---|---|---|---|---|
| 6 | 27 | 230 | 0 | 34 | 0 | 38 |
| 7 | 60 | 369 | 0 | 77 | 10 | 62 |
| 8 | 83 | 375 | 0 | 57 | 4 | 45 |
| 9 | 78 | 436 | 0 | 71 | 7 | 44 |
| 10 | 85 | 316 | 0 | 73 | 10 | 65 |
| 11 | 6 | 29 | 0 | 3 | 0 | 33 |
| 12 | 70 | 368 | 0 | 57 | 7 | 55 |
| 13 | 76 | 328 | 0 | 64 | 10 | 54 |
| 14 | 142 | 365 | 0 | 81 | 16 | 63 |
| 15 | 134 | 264 | 0 | 62 | 18 | 89 |

- All routines and branch labels are named by hand. Banks 0-5 have no code.
- The run counts are from analysis/tools/gp.py. The number of 20+ runs did not fall against the start of the second pass, because a comment splits a long run into shorter ones that still count; the longest was 213 and is now 89.
- The remaining long runs are mostly unrolled copies, upload and interrupt sequences, field-by-field set-up and draw code whose header gives the steps. They were left bare on purpose.
- comment_gaps.py shows two "generated" labels in bank 13. They are data regions (AlignmentRemnant_BA2D, TailRemnant_BFE0), not code.
- review.json: 2,551 regions and 2,620 units reviewed, none pending. editorial_audit is pending on purpose.
- **Read closely:** the code of banks 6-15 and the 24 overlays in CHR.
- **By script:** 1,599 of 1,841 data regions were named and described from the structures that point to them; their review summaries say so. The second pass did not look at them again.

## Named constants
Object states (ST_*), object types (OBJ_*, TYPE_*), sounds (MUS_*, SFX_*), services (SVC_*), buttons (BTN_*), player states and kinds, scroll and split modes, stage flags, scroll locks, hit sources, shot and weapon kinds, control modes and sprite CHR banks. Still numeric: speeds, timers, coordinates, frame numbers, background CHR banks, range tests on ObjState, and values the script could not trace to one variable.

## Headers corrected in the second pass
- Bank 6: Condor crash timing and palette sets; Raptor entry direction; Fragments_Create input; Condor_StandPosition range.
- Bank 7: Agp (entry, what it leaves behind, arrival test); the two Beam time tables had their names exchanged; Bugg_State2.
- Bank 8: object $16 is a Stingray, not a diver; Climber; SeaRay_Init; GunCarrier_Draw; Crawler_Update states.
- Bank 9: HookSoldier (its drop never happens), Golobulus states, Shadow.
- Banks 10/11: FlashLookup index; CutsceneFrame buttons.
- Bank 12: lightning interval (4-7 s) and its colours; tempo arithmetic of SoundDriver; scroll mode 4 limit in MoveHorizontal.
- Bank 14: which side sets TestFlag in DistanceXToPlayer/DistanceYToPlayer; PlaySound registers; parameter order in ScrollAltMap.
- RAM: ShotType 1 and 2.

## Weak spots
- Names of enemies, effects and sounds are descriptions, except bosses and texts taken from the game.
- Suspected mistakes of the original program are listed in commentary/uncertainties.md. They come from reading and were not tried.
- 6502 overlays in CHR stay Data; their routines are explained in comments.

## Leads raised (analysis/leads.json)
- L-7: 1:$BE26 is the alternative map for stage 24, not an unused tail.
- L-8: 7:$B2DE jumps into another object's code.
- L-9: 7:$B6D5 reads a sound variable as hit points.
- L-10: scene record and label corrections (11:$A1CE/$A1F3, stream $4E1D, stage 4 screen index).
- L-11: the HURRY UP time table has five entries for six missions.

## Remaining ranges
None.
