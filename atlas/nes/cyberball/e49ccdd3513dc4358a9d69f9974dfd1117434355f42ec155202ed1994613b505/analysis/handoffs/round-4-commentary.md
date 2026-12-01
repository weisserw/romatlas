# Round 4 commentary handoff (final acceptance)

Status: COMPLETE.  Final editorial audit passed; current-source readability complete on pass-004.
Whole-ROM classification is a separate gate (already 100.00%, 262160/262160, 0 unknown).

## Audit / verification
- `commentary.py audit`: ok, byte_identical true, reviewed_regions 1314, reviewed_units 1475
  (589 named units + code-fragment parts), editorial_audit true (commentary/audit.json).
  source/game.asm sha256 9de38e19ef8c...; reading copy commentary/reading-after.asm refreshed
  by the audit.  review.json editorial_audit = reviewed, with notes and findings.

## Baseline handling
- pass-004 differed from the round-3 baseline -> whole round-3 commentary preserved at
  analysis/round-3/commentary (+ tools analysis/round-3/tools); fresh prepare (byte-identical).
  Only difference in before/: 40 inserted map labels, so names/comments/review carried by
  physical range; 39 duplicate `data` lines dropped (map labels become MAPLABELS from before/).

## Fixed
- PlaySelectHeadingTexts ($B339): records decoded (BLUE TEAM / RED TEAM / demo slogan / BLUE /
  RED) and tied to DrawPlaySelectTitle and DrawFormationTitle.
- R3-1 (SfxSweepDown, ShowYardMarkerSprites) and R3-2 (BehaviorScripts, RunRobotScript,
  AdvanceScriptPc) applied; leads.json R3-1/R3-2 -> applied.
- Last 5 numeric operands symbolized (new `operand` directive in annotate.py, same encoding).
- 45 header lines naming RAM/routines by raw address now use symbols.
- SelectRunPlays/SelectPassPlays: play-book kind marked tentative.

## Residual uncertainties (commentary/uncertainties.md)
Tentative game meanings (play-book kinds, GetPlaySelectMode, SideIsB, OfferRobotUpgrade sides,
ShowYardMarkerSprites context); no reader for ScreenBaseAddrs/ScreenAttrAddrs, bank 5
$A749-$A7FF, bank 11 $BCED-$BCFF; SfxSweepDown and ids $8D-$96 apparently unused but
reachability unresolved; 22 unreferenced islands (743 B).

## Honest residuals
8839 B of code is Static-only (structural classification, no execution observed).  Observed
provenance includes RAM-patched experiments: they prove decoding, not natural reachability.
No full hardware/game compatibility claim.  Toolkit: no new issues.

## Disk / processes
~1.9 GB free; commentary/ 9.0 MB, analysis/round-3/ 8.9 MB.  No scratch left, no processes
started.  Archive/cleanup not run (by instruction).
