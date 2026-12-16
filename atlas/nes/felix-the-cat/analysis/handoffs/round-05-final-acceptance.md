# Round 5: commentary final acceptance handoff

Status: **complete**. The final editorial acceptance passed (`commentary.py audit` ok).

The input was checkpoint pass-006 (maps/current.json = analysis/state.json, sha256
8d665488...). ROM classification is 100.00% (262160 / 262160 bytes classified, 0 unknown).

## Scope
- **Preservation:** the entire round-4 commentary was copied to
  analysis/round-4/commentary/, and `diff -r` shows it is identical. The copies in
  round-1, round-2 and round-3 were not touched.
- **Fresh baseline:** `commentary.py prepare` was run from pass-006.
  - byte_identical is true, and there are 1401 scaffold entries.
  - The scaffold ids, offsets and kinds match round 4.
  - The only difference in before/ is the map label at bank 8 $86B0
    (BossBonusDisplayTemplate).
- **Carry-over:** notes/, tools/, review.json, uncertainties.md and progress.md were
  carried by physical identity (bank:CPU keys). Before any edit, the carried build
  reproduced the round-4 source byte for byte.
- **L032:** RoundInfoTable bit 7 marks a longer time limit (250 instead of 200).
  - The flagged rounds are indices 10/11/13/15/17/22, which are rounds 4-2, 4-3, 5-2,
    6-1, **7-1** and 9-3.
  - The bit is tested only by RoundStartMode.
  - The comments in RoundStartMode were updated to match.
- **Round-4 redirect findings:** the boss comments were updated.
  - Worlds 4-7 were seen in states 6-9 with 40 HP, in artificial visits only.
  - World 8 (state 10) was not reached.
  - Also noted: the world-5 state-7 walk, BossReverseX's siblings being fetched
    while its head was not, and the arena helper painting 4 cells in world 7.
  - The BossHitPointsTable values are now given: 40 for worlds 1-8 and 100 for
    world 9.
- **Final acceptance:**
  - Targeted scans of the whole source covered:
    - stale identifiers;
    - raw RAM addresses in prose;
    - raw pointer immediates;
    - phase-1 evidence that contradicts the commentary;
    - "reached through a pointer" region text;
    - generic labels;
    - the file header.
  - Earlier review credit was reused, with no rewrite of the whole source.
  - Key fixes:
    - Bank 8 $862A-$86AF is **StatusBarNametableRle**, a complete RLE nametable of
      $400 bytes, queued by VramCmd_StatusBarNametable at $FAC1. The old text
      described it as palette data.
    - The misnomer VramCmd_StatusBar is now **VramCmd_AttrNt2000/2800**, since these
      are AttrBuf attribute uploads.
    - SceneObjectLists gained sub-labels, and the bank-3 nametable streams were
      renamed.
    - 32 `#<`/`#>` pointer operands were added.
    - Stale names were fixed in prose, for example Sub_E19F becomes
      SpawnObjectList, ObjField7CE becomes ObjHitPoints, and PpuRenderingOff
      becomes DisableRendering.
    - The comment at $F3B1 was wrong and now says it resets HitboxExtraW/H.
    - Var3D0 becomes TitleSeqCounter.
    - 14 table-split region notes were added.
  - The full list is in commentary/editorial-audit.md.

## Audit result
- `commentary.py audit` returned ok. All 1401 regions and 1214 units are reviewed:
  1199 carried units plus 15 new data labels.
- editorial_audit is recorded as reviewed in commentary/review.json, with notes and
  findings.
- Results: commentary/audit.json.
- Structural audit: analysis/current-audit.json. The configured binary validates
  both maps/current.json and analysis/state.json (ok). The file also records the
  hashes and kinds (Code 31308, Data 99764, Text 16, Image 131072).

## Verification
- A fresh verify, run inside the audit, gives byte_identical **true**. The source
  game.asm has sha256 5a882573d56f970de9edb6efe2a520241eab522225690fd11f4d255d0d1a4a80.
- input/game.nes is unchanged (sha256 0a20d72e...). The map, the state and the toolkit
  were not modified, and no new checkpoint was needed, because all edits are
  comment-only.

## Reading copy
- commentary/reading-after.asm was refreshed by the audit (sha256 f8e9a911cfa2...).

## Remaining uncertainties (semantic and reachability only)
- **Natural reachability of Static code:**
  - The boss handlers ran only in artificial arena visits.
  - The world-8 boss was not reached.
  - The lone RTS bytes, $A66B and bank 12 $977A were never fetched.
- **Tentative roles:**
  - the visible effect of BossArenaHelper;
  - the SFX with no caller;
  - the unused DMC;
  - SndStreamParamDD/E1;
  - the zero-page $FF read in SndCmdFadeOut;
  - the TextMode 0 messages.
- **Optional:** add map labels for the new commentary data labels, such as
  StatusBarNametableRle and VramCmd_AttrNt2000.

## Status
Complete. No archive or publish step was performed, and no new toolkit issues were
found.
