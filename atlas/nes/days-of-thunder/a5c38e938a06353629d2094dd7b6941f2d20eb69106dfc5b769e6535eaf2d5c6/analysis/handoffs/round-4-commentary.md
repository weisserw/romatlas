# Round 4 — commentary handoff

Status: **COMPLETE** for current-source readability at checkpoint pass-004 (whole-ROM classification 100%,
0 unknown bytes). The final editorial audit was deliberately not run (editorial_audit pending).

- Input: pass-004 (maps/current.json == analysis/state.json, sha256 7dbfa44f...); the old baseline was pass-003.
- Prior commentary preserved: the whole round-3 commentary/ directory is in
  [analysis/round-3/commentary/](../round-3/commentary/) (diff-checked identical), with tools in
  [analysis/round-3/tools/](../round-3/tools/). analysis/round-1/ and round-2/ were not touched.
  A fresh baseline was prepared with `commentary.py prepare` (824 scaffold entries, byte-identical).
- Build: commentary/source/game.asm = tools/cmt.py build (frozen before/game.asm + commentary/notes.txt);
  tools/cmt_review.py refreshes review.json.

## Carried vs changed
- Carried: all round-3 notes (keyed bank:CPU = physical identity); they rebuilt byte-identical before edits.
- Banks 0/1: notes for Bank00_PcmScene1 / Bank01_PcmScene2 / Bank01_PcmScene3 = voice clips for post-race
  scenes 1/2/3 (ScenePcm tables; scenes 0/4/5 have none). Format per PlayScenePcm: two 4-bit samples per byte
  via PcmLevels. The map says raw 8-bit PCM; recorded in uncertainties.md as a wording fix for disassembly.
- Bank 6: header note (RLE format, $C000 mapping, bank-relative pointers) plus `data` labels for all 17 screens at
  their $A000-window addresses: MapScreen0-6 (track intro maps, TrackId 0-6, names from TrackNameTable order),
  SceneScreen1-5 (post-race backdrops; scene meanings inferred from CutsceneSelect), CockpitQualTop/RaceTop/
  Bottom, TrackPreviewMap01 (TrackId 0 and 1) and TrackPreviewMap2.
- DrawCockpitScreens immediates now `#<`/`#>` of the bank-6 labels. DrawRleScreenPair header corrected: it
  decodes one stream into both nametables. SceneParamA/B/C → SceneScreenBank/Hi/Lo. "Scenes 1-3" → 1-5.
- Neutral wording: IntroNmiUnused → IntroLoneRts; `@unreachable_rts` → `@duplicate_rts`; "never runs" removed.
  A scan found no other non-use claim based only on a missing caller.
- tools/cmt.py: banner pass-004; a `data` note named like a map label replaces it with an .org'd label.
  tools/cmt_review.py: continuation summaries include the region-start block comment.

## Verification
- `commentary.py verify` → **byte_identical=true** (fresh, after the final rebuild); `commentary.py read` refreshed.
- review.json: 824/824 entries reviewed, 658/658 units reviewed; editorial_audit pending.
- Scan: 0 raw RAM/absolute ROM operands, 0 bare @skip labels, 0 placeholder routine names.

## Remaining
- Readability: no gaps. Unresolved meanings as in round 3 (crew roles, auto-walk rules, 15:$F3A9, attract caption
  text, caller-less helpers), plus inferred scene meanings for the bank-6/PCM scene assets.
- Next: final acceptance + editorial audit. Toolkit: no issues found.
