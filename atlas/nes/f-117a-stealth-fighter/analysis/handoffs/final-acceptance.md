# Final acceptance (editorial audit) - F-117A Stealth Fighter (NES, MMC3)

Date: 2026-12-09. Status: COMPLETE.

## Results
- `commentary.py audit`: ok=true, byte_identical=true, reviewed_regions 3,059, reviewed_units 1,294,
  editorial_audit=true (commentary/audit.json).
- Fresh `commentary.py verify`: ok=true, byte_identical=true; game.asm sha256
  a2c1cdecda5f21fd55fef04d2b6fdb5aab52ab4e258f1ab15fd5f894461045a1 (commentary/verification.json).
  ROM sha256 b8ac6ebe...f722 unchanged. Reading copy refreshed (commentary/reading-after.asm).
- Map: maps/current.json is byte-identical to maps/pass-002.json (sha256 241c639d...56cd) and
  `romatlas map validate --rom input/game.nes` returns ok. Classification unchanged: 100.00%
  (524,304/524,304, 0 unknown), byte_identical (analysis/pass-002-verification.json). No re-export,
  so no new checkpoint was taken.

## Fixes made (details: commentary/editorial-audit.md)
Edits went through commentary/tools/notes.txt and build.py, then build.py + review.py regenerated
source/game.asm and review.json (only source line numbers and 3 unit summaries changed).
1. Source header: "Observed code" qualified - 39 regions (922 bytes) observed only in artificial
   RAM-patched redirect runs; Observed != normal-play reachable, Static != unused.
2. Source header: zero-page $93-$99/$9E-$BF documented as per-routine scratch kept numeric.
3. RAM notes RadarMode/PanelMode/AutoMode and NmiSubStateTable: raw handler addresses -> labels.
4. FlightEndCheck: wrong "flight phase ($35)" wording corrected to the PlayerCellType landing-site test;
   `jsr a:$a000` -> `jsr a:B07_LandingSequence` (the only unresolved fixed-bank call).
5. ReadJoypads: "$0C = 4" -> "ActivePlayer = 4".
Records: commentary/editorial-audit.md (new), progress.md and uncertainties.md appended,
review.json editorial_audit = reviewed with findings. Pre-edit copies: scratch/final-acceptance-backup/.

## Residual uncertainties
- 152 absolute operands into the $8000-$9FFF data window stay numeric (mapped bank depends on caller).
- Rarely used numeric ZP/RAM operands ($00, $0E/$0F, $14, $18, $1A, $1C-$1E, $38, $C9; object fields
  $0400+n) remain numeric.
- Game meanings listed in commentary/uncertainties.md (FlightResult values, ActivePilot fields, weapon
  types, NMI screen jobs, sound stream contents, outcome scenes) remain tentative.
- Reachability of the 39 patch-observed regions in normal play is not established.

## Toolkit findings
- TK-006 (new, non-blocking): audit validates source locations only for file/line bounds, not that
  they point into the entry's section. Recorded in analysis/toolkit-issues.md. Toolkit not modified.
