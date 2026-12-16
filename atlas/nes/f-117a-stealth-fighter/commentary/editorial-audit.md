# Final editorial audit (final acceptance, 2026-12-09)

Scope: final editorial review of the round-2 commentary on maps/pass-002.json (= maps/current.json,
sha256 241c639d...56cd; validates with `romatlas map validate --rom`). Not a whole-source reread:
the 3,059 scaffold entries and 1,294 units reviewed in rounds 1-2 keep their credit; this pass
sample-checked the source and review records and fixed concrete issues.

## Checks performed
- Inventory: review.json scaffold unchanged (3,059 entries partition the ROM), every entry/unit
  reviewed with summary and source location; all 3,059 entry source locations re-derived and checked
  to land on the matching physical section header.
- Stale "unknown" wording: no source comment, notes.txt line or review summary refers to unknown /
  unclassified bytes (pass-002 has 0 unknown). Remaining "unknown" words describe game meaning only.
- Observed vs static claims: the 39 code regions upgraded to Observed via artificial RAM-patched
  redirect runs (analysis/pass-002/observed-upgrades.json) were located; their section headers said
  "Observed code" with no qualification in the source.
- Numeric aliases: comments that cited raw addresses of now-labelled routines; remaining numeric
  operands (zero-page scratch, $8000-window data addresses).
- Random sample of 14 routine/data units for name/summary consistency (no defects found).

## Fixes (via commentary/tools/notes.txt and build.py, then build.py + review.py; byte-identical)
1. Source header: states that "Observed code" headers mean a recorded instruction fetch, that 39
   regions were observed only under artificial RAM patches (not proof of normal-play reachability),
   and that "Static code" does not mean unused.
2. Source header: documents zero-page $93-$99/$9E-$BF as per-routine scratch kept numeric
   (1,200+ operands), explained in routine headers.
3. RadarMode/PanelMode/AutoMode RAM notes: "bank-3 handler at $A121/$A0FF/$A140" replaced by
   B03_ToggleRadarMode/B03_TogglePanelMode/B03_ToggleAutoMode.
4. NmiSubStateTable: "bank-7 routine at $BA5B" -> B07_UpdateMapCell.
5. FlightEndCheck: misleading "flight phase ($35 & $1E)" corrected to the PlayerCellType landing-site
   test (4 = airfield, $1E = other site), consistent with the PlayerCellType symbol; "$0512" tied to
   VramCommandBuf+18; the only unresolved fixed-bank call `jsr a:$a000` now `jsr a:B07_LandingSequence`.
6. ReadJoypads: "$0C = 4" -> "ActivePlayer = 4".
review.json: only source line numbers and the three affected unit summaries changed.

## Accepted residuals
- 152 absolute operands into $8000-$9FFF stay numeric (bank depends on caller; source header).
- A handful of rarely used numeric zero-page operands ($00, $0E/$0F, $14, $18, $1A, $1C-$1E, $38, $C9;
  < 40 uses) and some absolute RAM operands (e.g. object record fields $0400+n) remain numeric.
- Game-meaning uncertainties in uncertainties.md are unchanged.
