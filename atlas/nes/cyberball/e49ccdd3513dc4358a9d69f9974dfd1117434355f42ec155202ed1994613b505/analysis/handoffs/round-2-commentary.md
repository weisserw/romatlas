# Round 2 commentary handoff

Status: COMPLETE for current-source readability on pass-002. Editorial audit (final
acceptance) not run, by design; whole-ROM classification is a separate gate.

## Scope / baseline
- Map changed (pass-001 -> pass-002), so the whole round-1 phase dir was moved to
  analysis/round-1/commentary (+ round-1 tools in analysis/round-1/tools); fresh
  `commentary.py prepare` from pass-002 (1266 scaffold entries, baseline byte-identical).
- commentary/source/game.asm = analysis/tools/commentary/annotate.py `build` from
  commentary/before/game.asm + commentary/annotations.txt; review.json from review.py.
  Edit annotations, rebuild, verify. `todo` (routines lacking name/header) is empty.

## Carried vs new
- Carried: all round-1 labels/symbols/headers/notes (keyed by bank:CPU address or physical
  offset). Instruction stream of old vs new before/ compared: identical except bank 12
  $903C-$9043 (now data). Other changes were provenance splits / data relabels.
- Invalidated + rewritten: duplicate map labels dropped (BgChrPairTable, SfxScriptPtrs,
  BehaviorScriptPtrs, ExplosionFrameTables label/comment); block notes for every changed data
  range (bank 5 $A749 split, bank 11 $A000-$A960 and $BCED-$BFFF, bank 12 explosion
  tables/sfx scripts, bank 13 $A000 tail + Song1..7Block + fills, bank 15 $F745-$F998).
- R1-9 applied: ShowHalftimeScreen (was ShowFinalScoreScreen), 6 periods / halftime after 3 /
  final period only ends with unequal scores, crane removes losing robots at match end, no
  separate ending screen, QbCondition 0 = reserve quarterback. R1-10: source header explains
  Observed now includes RAM-patched runs; stale "static-only" headers revised.
- New: headers for 195 previously header-less routines; 7 address-named bank trampolines
  renamed (CallAwardSafety, CallResolveContact, CallWipeScreenTile2C/13, ...); branch naming
  fixed: _LoopN only for real loops, 55 shared tails now _JoinN, 24 JMP trampolines now
  _GoTo<Target> (e.g. RunRobotScript dispatch); map data labels usable as operands.

## Readability assessment
All classified code has named, commented routine entries (602 explicit labels, 777 header
lines, ~200 symbols); branch targets inside long routines keep structural (non-misleading)
names. Every data/padding/CHR block has a note or label. Only 5 numeric operands remain
(RAM-clear pages, PowersOfTen-1 indexing; explained).

## Verification / reading copy
`commentary.py verify`: ok, byte_identical true (commentary/verification.json, game.asm
sha256 e52e8c71...). `commentary.py read` refreshed commentary/reading-after.asm.
review.json: 1266/1266 reviewed with summary+source, 531 units; editorial_audit pending.

## Unresolved meanings (commentary/uncertainties.md)
BehaviorScripts shared $F2 run (ids ~$9A-$EB); no reader for ScreenBaseAddrs/ScreenAttrAddrs,
bank 5 $A749-$A7FF, bank 11 $BCED-$BCFF; OfferRobotUpgrade purchase branch unobserved;
tentative play-book/GetPlaySelectMode/SideIsB meanings; screens in banks 0-5 not split.

## Structural questions for redirect
None blocking. Optional: (1) reachability of no-caller static routines (SetBgChrFromTableA/B
$E5BB/$E5D3, $ED2F, $F5DC, $D174/$D180/$D1CA, bank 11 $BC6D, bank 10 $8158, $E424, $E50A,
$EF37, $C620); (2) whether the shared $F2 behavior ids are ever selected (watch field +3).

## Remaining gaps
None in current-source readability. Final editorial audit and whole-ROM acceptance remain.
Toolkit: no new issues (TK-001..TK-003 in analysis/toolkit-issues.md).

## Disk
~2.0 GB free; commentary/ 8.5 MB, analysis/round-1/ 7.0 MB; scratch (/tmp/c2) removed;
no processes left running.
