# Round 3 commentary handoff

Status: complete for all currently classified source (pass-003). Readability standard met in my assessment; the final
editorial audit was not run (reserved for final acceptance; editorial_audit stays pending).

## Scope
- Checkpoint pass-003 (maps/current.json == maps/pass-003.json == analysis/state.json, sha 683479f5...) differed from the
  round-2 frozen baseline (pass-002). The entire round-2 commentary was moved intact to analysis/round-002/commentary/
  (game.asm sha d2a9f5cf...; tools snapshot analysis/round-002/tools-cmt/); nothing under analysis/round-001/ or
  analysis/round-002/ was overwritten. `commentary.py prepare` built a fresh byte-identical baseline (1157 scaffold entries).
- Carried by physical range: annotations.txt, uncertainties.md, progress.md. Only the five round-2 U (unknown-byte) records
  were invalidated; all other records rebind (tools/cmt/carry.py), 4132 labels unchanged + 5 new (tools/cmt/labdiff.py).
- Review credit: 740 units keep round-1/round-2 credit by (offset, length); 5 new units; 18 carried units with changed
  text are marked "revised": "round-3" in review.json.
- Round-3 helper scripts: analysis/round-003/commentary-tools/ (l013.py, add.py, gaps.py, rd2.py, rdu.py). Toolkit untouched.

## Checkpoint
pass-003; commentary/baseline.json + phase1-state.json frozen; commentary/source/game.asm sha256 dc468a1d66c2...

## Verification
- `commentary.py verify` -> ok, byte_identical true (commentary/verification.json).
- `commentary.py read` -> commentary/reading-after.asm refreshed.
- review.json: scaffold intact; 1157/1157 entries reviewed (1016 code, 141 data, 0 unknown); 745/745 units reviewed;
  editorial_audit pending. input/game.nes unchanged (sha256 e08b1f73...).

## Readability assessment
- Classification (separate): 262160/262160 bytes classified; no unknown notes remain in source (the round-2 U notes were
  replaced; phase-1 "left unknown" evidence remarks carry their pass-002 resolution note).
- Placeholders: 0 zp_/ram_/wram_ operands, 0 Tbl_Bn/Sub_Bn operands, 0 "Purpose not identified".
- 745 named routines with prose headers; 3398 branch labels; 1070 inline comments (was 700): bank 0:21 1:117 2:211 3:145
  4:179 5:164 6:114 7:119. All routines >= 25 instructions in banks 0/1/5/6/7 and >= 40 in banks 2-4 have body comments.
- Examples: ConvPageCondition (page-range -> flag map), NumberToDigits, ChooseWarpTown, SaveScreenForWindows,
  BossAiPatternB/C, BossAiThreeParts, SpawnBossParts, UpdateChannelPitch, GetOverworldTileAt, UpdateSplitMarker,
  DrawBossSprite, EnemyHitCheck, ComputeEnemyDamage, LookupDoorTarget, music command handlers.

## Findings
- Five new code bytes documented as dead RTS (unreferenced, never executed, reachability not claimed; Bank6Start_Rts weaker).
- L-013 applied (lead marked consumed): SceneSlideshow = ending/credits; EndingSequence = opening scroll; ScriptedTownWalk/
  IntroViewPan belong to the ending; conversation script roles; tower record layout and boss rooms; $F6/$F5 notes.
- TestConvPage polarity was backwards in rounds 1-2: a story conversation page is used while its GameFlags bit is CLEAR.
  ConvPageCondition's GameFlags3 bit 2 branch is dead (unreachable range).
- SpawnBossParts: the three-part boss's parts are vulnerable only while item $60 is carried (item $60 is removed after boss
  $F1). DrawBossSprite: boss $F6 is drawn only while item 5 is selected and owned.
- Music commands $F5-$FF identified from MusicCommandTable ($F5 = music marker used by SceneSlideshow page timing);
  routines renamed accordingly. UpdateChannelPitch re-tests a channel byte with a clobbered X (probably harmless).

## Unresolved meanings
Which boss uses BossAiThreeParts and the name of item $60/item 5; story event $F7 (InitAfterReset); conversation page ->
event mapping; GameFlags1 bit 1/4 dual readings; ForcedBattleMode after bosses; reachability of the 16 fragments and 5 RTS
bytes; earlier list in commentary/uncertainties.md.

## Remaining editorial issues for final acceptance
- Short routines (< ~25 instructions in banks 0/1/5/6/7, < ~40 in banks 2-4) rely on headers; check a sample for gaps.
- Legacy names that no longer fit but were kept for record continuity: EndingSequence (opening scroll), IntroViewPan
  (ending walk), TowerIndex reused as a menu selector in MenuSetAttrYesNo; consider renaming at final cleanup.
- Generic data blocks without a consumer keep phase-1 evidence notes only.
- Review summaries in review.json are truncated header text (300 chars).

## Structural questions for redirect (see evidence-policy.md)
None blocking. Optional bounded checks: (1) a $F1 or three-part-boss fight with/without item $60 would confirm SpawnBossParts;
(2) a $F6 fight noting SelectedItem would confirm the visibility rule; (3) trace InitAfterReset's event $F7 on NEW GAME.

## Toolkit findings
None new (prepare/verify/read worked as documented; TK-001..TK-004 unchanged).
