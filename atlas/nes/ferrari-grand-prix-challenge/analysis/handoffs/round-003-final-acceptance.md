# Round 3 final editorial acceptance

Status: **done.** The editorial audit is accepted and `commentary.py audit` passes.

Classification is a separate result and is still **incomplete**: pass-003 is 100.00%
(262159/262160), and 1 explained unknown byte remains (L-019, bank 12 $86DC). This is not
whole-ROM completion. Nothing was published, archived or deleted. The map, the classification
and input/game.nes are unchanged (sha256 0f10d13b...).

## Scope
- Final acceptance of commentary/source/game.asm against checkpoint pass-003.
- The source is generated from commentary/notes/*.txt by commentary/tools/annotate.py.
- The round-3 reviews were reused: 889 scaffold entries and 874 units.
- There was no whole-source reread. I used targeted searches for:
  - raw ROM and RAM operands and comment addresses where a symbol exists;
  - generic or placeholder names;
  - TODO markers and wording about unknown items;
  - certainty, reachability and completion claims;
  - bank wording.
- The pre-audit source and review.json were saved to scratch/final-acceptance-pre/. Before any
  edit I rebuilt both from the notes and they matched the saved copies, so the regeneration is
  deterministic.

## Fixes
- **Missing structures / raw table operands:** 264 indexed reads of unlabeled generic tables
  were found. I added 129 table labels in commentary/notes/08-final-labels.txt.
  - 109 are labels placed at the data.
  - 20 are header equates, with a marker comment at the data site. A label in the middle of a
    routine would end its ca65 @local scope. A first attempt did that and renamed 29 branch
    labels to Top_xxxx; I reverted it. The final label diff against the pre-audit source
    shows additions only.
  - Names are descriptive where the consumer makes the role clear, for example SpeedDigitTilesTop,
    TrackPalettePtrs, SfxDataPtr_Lo and WarningArrowTiles.
  - Otherwise names are mechanical, for example OpponentTable_DDAA. Generated region notes and
    their L-011/L-014 caveats are kept.
- **Wrong bank attribution avoided:** fixed-bank reads of $8000-$BFFF stay raw, through O
  overrides where needed. The phase-1 context had resolved ResetRaceState's $8145 to bank 0,
  but the code maps PRG_BANK1 (8K bank 2).
- **Contradictory name:** PRG_BANK1_SPRITES became PRG_BANK1_SCENERY. Roadside sprites are drawn
  with PRG_BANK0_ROAD. The HEADER bank list and the constant comments were corrected to match.
- **Misleading symbols:** ClearRam now uses page bases ($00, $0200-$0700) instead of variable
  names. StartSoundEffect's `$0742,x` is now `SndFxVar_07BE-$7C,x`.
- **Stale numeric aliases in comments:** about 40 raw table and RAM addresses in notes were
  replaced by their symbols.
- **Misleading certainty:**
  - L-017 fragments are now "statically unreachable".
  - 16K bank 4 is "not selected by any SetPrgBank value in the classified code" instead of
    "never mapped".
  - DrawSceneryRows says "no static path … apparently not drawn".
- **Inaccurate prose:** State07 said the pit picture came from "pointer $AB25". That table is the
  initial OAM list, now named PitStopOamInit. DrawRoadsideSprites bank wording was clarified.
- **Inventory:** data-unit source locations now point at the label line, through a fix in the
  local tool.

## Audit and verification
- `python3 /root/romatlas/scripts/commentary.py audit <workspace>`: ok true, byte_identical true.
  - game.asm sha256 05865843e177849a1727fb0769bf07cd5631ee1ac057fe02ad5156eb0b9000c8.
  - reviewed_regions 889, reviewed_units 1003, editorial_audit true.
  - The unknown byte did not cause a rejection.
- Artifacts:
  - commentary/audit.json
  - commentary/verification.json
  - commentary/reading-after.asm (refreshed)
  - commentary/review.json (editorial_audit status reviewed, with notes)
  - commentary/editorial-audit.md
  - commentary/uncertainties.md (new "Round 3 final acceptance" section)
  - commentary/progress.md
- Intermediate `commentary.py verify` runs after each edit batch were all byte-identical.

## Remaining limitations
- Whole-ROM classification is incomplete: 1 unknown byte (L-019). The orphan-RTS and padding
  readings are equally supported, and this is explained in the source.
- Some names are address-based or mechanical where the role is not established: Var_xxxx,
  SndChanVar/SndFxVar, RoundVar006B and some table names. Table extents inside large generic
  regions are inferred.
- 20 raw ROM operands are deliberate:
  - 7 `jmp $C096` in the reset-stub copies;
  - `bit $877C` and `$8125/$8126`, which have no static context;
  - 10 fixed-bank reads of switchable banks.
- Branch-level comments in the longest handlers cover only the main phases.
- The audit cannot judge prose quality. commentary/editorial-audit.md records the judgement.
- No toolkit issues; analysis/toolkit-issues.md is unchanged.
