# Round 3 — commentary handoff

Status: **COMPLETE** for current-source readability at checkpoint pass-003 (whole-ROM classification
100%, 0 unknown bytes). The final editorial audit was deliberately not run (editorial_audit pending).

- Input checkpoint: **pass-003** (maps/current.json == analysis/state.json, sha256 fe8c2146...; the old
  commentary baseline was pass-002, so the map had changed).
- Prior commentary preserved: the entire round-2 commentary/ directory was copied (diff-checked
  identical) to [analysis/round-2/commentary/](../round-2/commentary/), with its tools in
  [analysis/round-2/tools/](../round-2/tools/). analysis/round-1/ was not touched. A fresh baseline
  was then prepared with `commentary.py prepare` (807 scaffold entries, byte-identical).
- Source: commentary/source/game.asm is built from commentary/before/game.asm + commentary/notes.txt by
  `tools/cmt.py build`; `tools/cmt_review.py` refreshes review.json.

## Carried vs changed
- Carried: all round-2 notes, keyed by bank:CPU (= physical identity). Only one region changed
  (physical 63778), so every other record is still valid. The rebuild is byte-identical.
- Invalidated: the `unk 63778` note, including its wrong claim that "the next routine starts at $B913"
  ($B913 is the auto_walk arm of the same routine).
- New: local label `@unreachable_rts` at 7:$B912 inside PitStateCrewWalk. Its block comment says the
  instruction is a duplicate RTS with no reference and no reader, and that it never runs. The code
  classification rests on the byte value and layout only (low confidence), and an unread pad or data
  byte cannot be ruled out (L-009). commentary/uncertainties.md has been updated to match.
- tools/cmt.py:
  - The banner now says pass-003.
  - A notes `lbl` placed on a bare region start keeps it as a local label instead of starting a new
    routine. Without this, PitStateCrewWalk's @auto_walk would be split off.

## Verification
- `commentary.py verify` → **byte_identical=true** (fresh, after the final rebuild).
- `commentary.py read` refreshed reading-after.asm.
- review.json:
  - 807/807 entries reviewed (63778 = "PitStateCrewWalk (continued)").
  - 641/641 units reviewed.
  - editorial_audit pending.
- Inconsistency scan found nothing:
  - no stale unknown/unclassified wording;
  - 0 raw RAM or absolute ROM operands;
  - 0 bare @skip labels;
  - 0 placeholder routine names (436 routines).

## Remaining
- Readability: no gaps.
- Unresolved meanings (unchanged from round 2):
  - crew roles come from the manual plus code;
  - the auto-walk route rules are described mechanically only;
  - the purpose of 15:$F3A9 is unknown;
  - the AttractCaptionText wording is not decoded;
  - some helpers have no caller.
- Final editorial audit is reserved for final acceptance. Toolkit: no issues found.
