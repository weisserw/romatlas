# Round 4 commentary handoff

- Input: pass-004 (map unchanged since round 3, 100.00% classified, 0 unknown). The round-3
  commentary was resumed in place; there was no new prepare.
- Applied **L-020** (commentary only, 0 bytes) through commentary/notes/f3_e100.txt, then
  tools/cmt/gen.py and tools/cmt/review.py. Each claim was checked against the code, the ROM
  bytes, scene_end_s5.json and round03-cover-s29.json:
  - **CheckSceneExit.** After a boss, SceneIndex advances by 2 in total (4->6, 28->30), and the
    dispatch uses PrevSceneIndex, so the BossSceneEnd entry runs. The $E5A8 SceneIndex==$1D
    test sees the already-incremented value, so it means the scene-28 exit. The old EOL comment
    said "scene 29"; that is fixed.
  - **CheckExitZone.** Scenes 5, 9, ..., 29 return carry clear at entry. BossDefeated selects
    the rectangle from entry (SceneIndex>>2)+$1C ($1D-$23). The first increment is at $E8E8.
  - **CheckWarpZones and StageIntroEnd.** The bit-7 warp calls StageIntroEnd and decrements
    SceneIndex. The jsr is at **$E700**; the lead's "$E6FC" is the bit-7 `beq` just before it.
  - **SceneEndHandlers.** Its only readers are the `lda abs,x` loads at **$E618/$E61D** (the lead
    gave $E616/$E61B). Only entry 0 among the StageIntroEnd entries is selectable. This is
    static reading only and is not called dead.
  - **BossSceneEnd.** The $1E test is true only after the final boss (StageClearScreen is
    skipped). After stages 1-6, StageClearScreen runs.
  - **StageClearScreen.** The password shown is 5431 (PasswordTable entry 1). The earlier
    "5481" was a misread glyph.
- commentary/uncertainties.md: the Round-3 SceneEndHandlers item is closed (artificial-route
  provenance kept).
- review.json: the units with changed summaries (CheckExitZone, SceneEndHandlers,
  StageIntroEnd, StageClearScreen) were re-reviewed and their credit kept. Source line refs were
  refreshed, and a round-4 note was added to editorial_audit.
- Results: verify reports byte_identical true (game.asm sha fd85ab36...), the reading copy is
  refreshed, and audit is ok (763 regions, 1101 units, editorial_audit true).
- L-020 is marked done in analysis/leads.json. No remaining gaps in classified source. ROM, map,
  state and toolkit are untouched.
