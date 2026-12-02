# Round 4 commentary handoff

## Status
COMPLETE for all currently classified source at checkpoint pass-004 (262153/262160 classified, 7 unknown
bytes in 5 runs; classification unchanged by this phase).  Editorial audit (final acceptance) left pending.

## Scope and carry-forward
- Map changed pass-003 -> pass-004 (map sha256 ac3a71b1...d036ea): the entire round-3 commentary/ was moved
  (not copied) to analysis/round-3/commentary/ with analysis/round-3/labels-round3.json (same convention as
  rounds 1-2).  commentary/ re-prepared from pass-004 (prepare byte_identical true, 1571 scaffold entries).
- Round-3 annotations (notes/*.ann) re-applied with analysis/tools/commentate.py; review credit carried by
  identical (offset, length, kind) for 1567 entries; 4 entries reviewed this round (`reviewed_in: round-4`).
  analysis/tools/review_update.py now compares with analysis/round-3/commentary/review.json.

## Changes
- Bank 14 BonusMessageTable $C8C0-$C8D1: label size 17 -> 18; block note explains indices 0-16 (random,
  values $35-$45) and index 17 ($18, used only by RandomItemBonus_Credits via PickBonusMessage_Index with
  A = $11).  PickBonusMessage head revised accordingly.  Stale $C8D1 unknown note removed.
- Bank 15 $E6F2-$E765: both data parts ($E6F2-$E753, $E754-$E765) now say they form one 116-byte record
  parallel to $E5F2-$E665 (stride $100); consumer/format not established.  Stale $E764-$E765 unknown note
  removed.
- commentary/uncertainties.md and commentary/progress.md: round-4 sections appended.

## Unknown bytes (honest notes in source, unchanged)
b12 $98FC, b13 $B81E-$B81F, b14 $CA64, $D042, b15 $E7F9-$E7FA (L-026, blocked).

## Verification
`commentary.py verify`: ok=true, byte_identical=true; game.asm sha256 982ddf67cce5...e3b6
(commentary/verification.json).  Reading copy refreshed: commentary/reading-after.asm.

## Remaining ranges
None for commentary of classified source.  7 unknown bytes remain (classification work).

## Toolkit
No toolkit changes or new issues.  Workspace-local helper changed: analysis/tools/review_update.py
(round names/prior review path).
