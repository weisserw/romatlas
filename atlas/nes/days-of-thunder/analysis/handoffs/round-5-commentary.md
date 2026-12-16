# Round 5 — commentary handoff

Status: **COMPLETE** for current-source readability at checkpoint pass-005 (whole-ROM classification 100%,
0 unknown bytes). The final editorial audit was deliberately not run (editorial_audit pending).

- Input: pass-005 (maps/current.json == analysis/state.json, sha256 6f341fba...b616); old baseline pass-004.
- Prior commentary preserved: the whole round-4 commentary/ directory is in
  [analysis/round-4/commentary/](../round-4/commentary/) (diff-checked identical), tools in
  [analysis/round-4/tools/](../round-4/tools/). analysis/round-1..3 untouched. Fresh baseline prepared
  with `commentary.py prepare` (824 scaffold entries, same offsets/lengths/kinds, byte-identical).
- Map delta (before/game.asm): 10 comment lines only (PCM regions 826-828, bank-6 regions 809-815).

## Carried vs changed
- Carried all round-4 notes by physical identity; carried build byte-identical before edits.
- Region text reflects L-012 a-d: PCM headers show "packed 4-bit PCM speech sample, post-race scene N";
  bank-6 MapScreen0-6 notes say track intro map, TrackId N (DrawTrackMapScreen, bank 12);
  SceneScreenBank/Hi/Lo names; 7:$B912 neutral wording.
- L-012(e): PcmWaitLoop note GaugeShapePtr -> PcmRate; obsolete bank-0 "map says 8-bit" sentence removed;
  uncertainties.md item closed; leads.json L-012 attempt recorded. tools/cmt.py banner pass-005.

## Verification
- `commentary.py verify` -> **byte_identical=true** (fresh, after final rebuild); `commentary.py read` refreshed.
- review.json: 824/824 entries reviewed, 658/658 units reviewed; editorial_audit pending.
- Scan: 0 raw RAM/absolute ROM operands, 0 bare @skip labels, 0 placeholder routine names.

## Remaining
- Readability: no gaps. Unresolved meanings unchanged from round 4 (crew roles, auto-walk rules, 15:$F3A9,
  attract caption text, caller-less helpers, inferred post-race scene meanings).
- Next: final acceptance + editorial audit. Toolkit: no issues found. Scratch cleaned.
