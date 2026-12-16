# Round 2 commentary handoff

Status: complete for all currently classified source (pass-002). Readability standard met in my assessment; the final
editorial audit was not run (reserved for final acceptance; editorial_audit stays pending).

## Scope
- Checkpoint pass-002 (maps/current.json == maps/pass-002.json, analysis/state.json; sha 9fe1aa5e...) differed from the
  round-1 frozen baseline (pass-001), so the entire round-1 commentary was moved intact to analysis/round-001/commentary/
  (workspace tools snapshot: analysis/round-001/tools-cmt/), then `commentary.py prepare` built a fresh byte-identical baseline
  (1157 scaffold entries). Nothing under analysis/round-001/ was overwritten.
- Carried by physical range: commentary/annotations.txt (the commentary database), uncertainties.md, progress.md. Source is
  regenerated from the new before/ by tools/cmt/gen.py (not hand-edited). Carry checks: tools/cmt/carry.py (every annotation
  binds to an instruction start / region), tools/cmt/labdiff.py (old vs new labels).
- Carry result: pass-002 removed no instruction (521 added). All 4062 round-1 code labels unchanged except two renumbered
  branch labels (NameEntry_Loop2/3 -> _Loop3/4). All 721 round-1 units have identical ranges and keep their review credit
  (review.json `carried: round-1`); 19 new units (`carried: round-2`). Invalidated: the 50 round-1 unknown-range notes
  (replaced) and the notes that called $ACE9/$BE62/$C0A0 unknown.
- New work: bank-4 BossDefeatSequence ($ACE9), ShiftExplosionSlots ($AFA3), LevelUpCheck ($BE62) with RAM/alias/table names
  (ExplSlotTimer/DX/DY, ExplOriginX/Y, ExpStepTmp, ExplosionScript/Tiles/FlashColours, Level*Table); 16 unreferenced
  fragments (DeadJumpCaveWait1/2, CaveWaitWalkDone, PackMidCellOffset, DeadJumpNameEntry, LoadPalette17,
  DeadJumpCaveEntrance, AnimatePlayer30Frames, IncVramPtr, HideAllSpritesB4, ConversationCloseToFE, WaitFourFramesB5,
  CopyToPpuData, WaitReleaseThenPress, ClearBothNametables, FarCall_PushBorrow); data notes for the overworld rows, the six
  bank-0 text structures, BossPaletteTable, level tables, EncounterRecords/EnemyFormations, NoteLengthTableA/B, CureMask, the
  bank-4 $AFB1 block and generic runs; specific notes for the 5 lone-$60 unknown bytes.
- Concrete defects fixed in carried material: TestLandmarkFlag polarity (redirect finding) plus FieldEnterLandmark comments
  and GameFlags1 bit meanings; ~60 prose spots where round 1 had substituted zero-page RAM names for numeric constants
  (e.g. "Y MidCellY" = $B1, "far-calls EventLocation" = $6F, frame tiles "ScrollY/ScrollX/PpuMaskShadow" = $FC/$FD/$FE);
  33 stale Tbl_/Sub_ names in prose; 24 round-1 inline comments that never bound to an instruction; bank-0 decoder notes
  (DecodeTextString sums TextGroupTable); vague helper notes (wall/corner stamps, door cells, FlashStoryColours, ...);
  branches into BIT-skip operands now explained.
- gen.py changes (workspace tool only): F tag (fragment ownership), data map labels vs CPU equates, K/X constants for
  immediate pointer halves, BIT-skip branch comments, pass-002 remark on phase-1 "left unknown" evidence, unit ranges that
  span fragments. Toolkit untouched.

## Checkpoint
pass-002; commentary/baseline.json + phase1-state.json frozen; commentary/source/game.asm sha256 d2a9f5cf66d8...

## Verification
- `commentary.py verify` -> ok, byte_identical true (commentary/verification.json).
- `commentary.py read` -> reading copy commentary/reading-after.asm refreshed.
- review.json: scaffold intact; 1157/1157 entries reviewed (1011 code, 141 data, 5 unknown), 740/740 units reviewed;
  editorial_audit pending. input/game.nes unchanged (sha256 e08b1f73...).

## Readability assessment
- Placeholders: 0 zp_/ram_/wram_ operands, 0 Tbl_Bn_xxxx / Sub_Bn_xxxx operands, 0 "Purpose not identified" routines,
  0 unexplained "not an instruction start" branch targets.
- Coverage: 740 routines with descriptive names and prose headers; 3392 branch labels; 490 named RAM variables, 103 local
  aliases, 254 ROM table symbols, 18 constants; 700 inline/body comments (bank 0:8 1:53 2:199 3:112 4:137 5:64 6:55 7:72);
  22 hand-written data notes plus phase-1 evidence notes on every other data block; 5 unknown-byte notes.
- Remaining gaps: inline density is light in banks 0, 1, 5, 6, 7 (short routines explained by headers); generic data
  blocks without a known consumer keep phase-1 evidence notes only; some story meanings remain mechanical (below).
- Classification is separate: 262155/262160 bytes classified, 5 unknown (not complete).

## Findings
- BossDefeatSequence: 12-slot explosion show driven by a count/(dX,dY) script; victory flags $F0-$F4 -> GameFlags1 bits
  0-4 (the tower landmark bits), $F5 -> GameFlags3 bit 7, $F7 -> GameFlags4 bit 0 (unreachable from its only caller);
  $F6 is re-entered via BossSpiralEntrance (probably the final boss's second form); full heal afterwards.
- LevelUpCheck: 29 levels, next threshold = old * 1.25 + 31; level 29 threshold 99999 is above the 99998 exp cap.
- GameFlags1 bits 0-4 = tower bosses defeated; combined with LandmarkFlagBits this confirms the redirect's polarity fix
  (a set bit hides the tower and blocks entry; SavedFlags1/LandmarkVanishShake play the vanish after the boss).
- UpdateSplitMarker keeps an opaque tile $99 under the sprite-0 hit marker while scrolling vertically.
- BossDefeatSequence writes $7122 into ZpContext rather than PalettePtr before a palette upload (probably harmless).

## Unresolved meanings
Story meaning of ForcedBattleMode++ after bosses, item $60 taken after boss $F1, collected bit $7E after boss $F4;
GameFlags1 bit 1/bit 4 dual readings (HP regeneration / encounter ward vs boss victories); purpose of the unreferenced
fragments; earlier list in commentary/uncertainties.md (scenes, write-only variables, enemy stat order).

## Structural questions for redirect (see evidence-policy.md)
1. Five lone $60 bytes (phys 0x0C555, 0x0DF1A, 0x18010, 0x194DA, 0x1D1CA): search for an RTS-trick / computed-jump table
   whose entries (target-1) are $8544/$9F09/$7FFF/$94C9/$D1B9; otherwise accept "unresolved" or filler per policy.
2. Runtime confirmation of BossDefeatSequence/LevelUpCheck: a bounded kill trace (any enemy -> LevelUpCheck; a boss
   formation $F0-$F6 -> BossDefeatSequence) would also settle the PalettePtr/ZpContext question and the GameFlags1 bit 1/4
   dual meaning (check whether HP regeneration/ward start after bosses $F1/$F4).
3. Are the 16 fragments reachable through any computed transfer (e.g. FieldStepDone/CaveMain dispatch slots)? Static search
   found none; a coverage trace through the cave loop and name entry would show.

## Deferred work
- Final editorial audit (`commentary.py audit`) - reserved for final acceptance.
- Denser inline comments in banks 0/1/5/6/7 and consumer research for generic data blocks: optional polish; headers
  already explain every routine.

## Toolkit findings
None new (commentary.py prepare/verify/read worked as documented; TK-001..TK-004 unchanged).
