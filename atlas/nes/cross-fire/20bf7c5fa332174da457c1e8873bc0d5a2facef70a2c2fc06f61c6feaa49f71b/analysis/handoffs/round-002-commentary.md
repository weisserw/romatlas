# Round 2 commentary handoff

Status: **complete** for current-source readability on checkpoint pass-002 (editorial audit not run;
reserved for final acceptance). Classification is separate: ROM still incomplete (1 unknown byte).

## Scope and method
- maps/current.json / analysis/state.json (pass-002, sha256 2c4a12c2...7de6) differed from the frozen
  round-1 baseline (pass-001), so the entire round-1 commentary was preserved intact at
  `analysis/round-1/commentary/` (moved, 8.6 MB) and a fresh baseline was prepared with
  `commentary.py prepare` (1349-entry review scaffold).
- Names/comments carried by physical range: the overlay annotations (commentary/annotations/*.txt,
  keyed by PRG bank + CPU address) were copied and rebuilt against the new baseline; every record that
  no longer hit an item start (the 4 boundary corrections) was rewritten. Review credit carried only for
  scaffold entries with identical offset/length/kind (1275 entries, `review_round: 1`); 74 new/changed
  entries reviewed in round 2. review.json: 1349/1349 entries reviewed with summary + source, 847 units.
- All classified source covered: all 16 PRG banks, header, vectors, CHR.

## Newly written (former unknowns, 592 B code + 1059 B data, and corrected boundaries)
Examples: `ShotHandler_Impact` / `ShotImpact_ByKind` (bank 0 shot types), `PaletteFlashTables` and
`FlightPaletteCycleTables` (documented layouts), `EnemyAiScriptTables`, `SoundCommandTable` + `SndCmd_Halt`,
`PaletteEditor_ShowValues`, `DemoInputRecorder`, `EnemyShotHandlers` (8 entries) with `EnemyShot_Bullet`
moved to $8A80 and `EnemyShot_Waypoint`, `BossA/B/D/F/G_Init`, boss flash-sprite tables, the overlapping
BPL/explosion-delay tables (`Boss*_ExplosionDelays`), wreck scripts (bank 9 $BA17-$BA71, bank 10
$8EFC-$8F56), `BossC_PartList`, `BcdSubtract`, `TogglePauseOnStart`, `PrimeRowBuildAtOrigin`,
`RetreatColumnRing`, `Far_PaletteEditor`; dead-code notes for $C0DC, $C139, $EAB5, bank 2 $8210.
Full list: commentary/progress.md.

## Carried and revised
Carried unchanged: all round-1 prose outside the changed ranges. Revised for concrete defects or new
evidence: ObjCmd_* command codes (round 1 had SetX/SetY as $80/$81; real: $80 Delay ... $90 Move, $92 SetX,
$93 SetY), EnemyInit_Kind16 -> EnemyInit_Kind00 and kind lists for all KindInitTable initialisers,
Far_BossInit/Handler -> Far_BossA_Init/Handler, BossC_PartKind description, boss stub/KindInitTable notes,
symbolic far targets at $FAF7 (PlayerHurt) and $FE01 (QueueSound). Numeric operands left: 1 (RAM $D0,
role unknown).

## Readability assessment
Good across all banks; the new ranges are at the same standard as round 1. Coarser areas unchanged:
bosses B-G helper names by analogy with the bank-9 boss; large generic data blocks (banks 3/4/5/8/13)
have role notes only.

## Verification and reading copy
Fresh `commentary.py verify`: byte_identical=true, source sha256
f30c3b4a5c3ec77087138af616571857ecfe9bc829ac2c70245d2451bf9cb092 (commentary/verification.json).
Reading copy refreshed: commentary/reading-after.asm.

## Unresolved meanings (commentary/uncertainties.md)
Static-only routines without known callers (CheckPlayerOutOfEnergy, StepBlinkSequence, DemoInputRecorder,
BcdSubtract, TogglePauseOnStart, PrimeRowBuildAtOrigin, RetreatColumnRing, Far_PaletteEditor) - "leftover"
readings tentative; RAM $D0; SndCmd_Halt meaning; unused colour set PaletteFlashTables+48; wreck-script
record meaning; owning records of small generic data pieces; $F0F3/$F101 7-word extent inferred from stride.

## Remaining gaps
None in current-source readability. Classification: bank 2 CPU $8E6E (physical 20094, 1 byte) unknown,
explained in source.

## Questions for redirect
1. L-R2-001: the lone RTS at bank 2 $8E6E. No reference of any kind; a single return opcode gives no
   structural discriminator. Only a new evidence class (e.g. an observed fetch or a computed-address
   producer) could settle it; otherwise accept it as the terminal residual.
2. L-C2-001 (low): callers of the static-only routines above (reachability only; no byte gain).
3. L-C2-002 (low): does any stream use command $CC (SndCmd_Halt)?
4. L-R2-003 (existing): boss A/F/G spawn contract, useful to observe the new boss init code at runtime.

Toolkit: no new issues (analysis/toolkit-issues.md unchanged).
