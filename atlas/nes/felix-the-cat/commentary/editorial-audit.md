# Final editorial acceptance (round 5)

Baseline: checkpoint pass-006 (maps/current.json = analysis/state.json, sha256
8d665488...). Whole-ROM classification is 100.00% (262160/262160 bytes, 0 unknown).
The previous commentary is preserved unchanged in analysis/round-4/commentary/.

## Scope

- A fresh `commentary.py prepare` was run from pass-006, and notes/tools/review were
  carried over by physical identity (bank:CPU keys).
  - The carried build reproduced the round-4 source/game.asm byte for byte before
    any edit.
  - The only baseline difference was the map label at bank 8 $86B0, which was
    already renamed in the notes.
- Earlier review credit was reused. The whole source was **not** reread or
  rewritten. This acceptance pass covered:
  - The round-4 redirect findings (L032, L033, the world 4-7 boss visits) and the
    places that depend on them.
  - A mechanical scan of every comment for identifiers that no longer exist
    (stale names).
  - A scan for raw RAM addresses in prose where a symbol exists.
  - A scan for raw pointer immediates (`lda #lo / sta Tmp0 / lda #hi / sta Tmp1`).
  - Phase-1 evidence text that contradicts the commentary next to it.
  - Data regions that kept the generic "reached through a pointer" text.
  - Leftover generic labels, and the file header.
  - Each concrete finding was checked against the code and ROM bytes.

## Findings and corrections

- **L032.** The RoundInfoTable bit 7 marks rounds with a longer time limit:
  RoundStartMode starts them at 250 instead of 200.
  - That BPL is the only test of the bit; every other read masks it off.
  - The rounds are now listed as indices 10, 11, 13, 15, 17 and 22 (4-2, 4-3, 5-2,
    6-1, 7-1, 9-3). The old text named a non-existent round 6-3 and called the
    meaning "not established".
  - The RoundStartMode header and the branch comment now cite the bit.
- **Bosses.**
  - The StateList_Type27, BossHopper_Run, BossFlyer_Run, BossFireControl,
    BossReverseX and BossArenaHelper_Run comments and the bank-13 file note now say:
    - worlds 1-7 and 9 were seen in states 3-9/11, in artificial visits only;
    - worlds 4-7 have 40 hit points;
    - world 8 (state 10) was not reached;
    - the state-7 walk ran in the world-5 visit;
    - the arena helper painted four cells in world 7.
  - BossHitPointsTable now gives its values: 40 for worlds 1-8, 100 for world 9.
- **L033.** The stale "map still says StatusBarTemplate" text was updated, since
  pass-006 renamed the map label.
- **New data role: StatusBarNametableRle.**
  - Bank 8 $862A-$86AF was described as palette data. It is a complete type-3 RLE
    nametable stream (StatusBarNametableRle).
  - It decodes to exactly $400 bytes, and its terminator is the last byte before
    BossBonusDisplayTemplate.
  - It is queued by the 12-byte command at $FAC1 (now VramCmd_StatusBarNametable)
    and targets the $2000 nametable.
  - This changes commentary only; the structural region is unchanged.
- **Misleading name corrected.**
  - VramCmd_StatusBar ($EBA1) is actually two AttrBuf attribute uploads:
    - $23D8, rows 3-7 of the $2000 nametable;
    - $2BC0, all of the $2800 nametable.
  - They are now VramCmd_AttrNt2000 and VramCmd_AttrNt2800.
  - The InitLevelView header also named a non-existent routine; it now names
    DecodeMapColumn/DrawColumnRight.
- **SceneObjectLists.**
  - New labels mark the spawn lists for the card, continue, scene and ending
    screens, plus eight 12-byte VRAM commands (five full-screen RLE nametables and
    three continue-screen cursor/timer/count commands).
  - The bank-3 nametable streams were renamed for their screens:
    ContinueNametableRle, StorySceneNametableRle and EndingNametableRle. Before,
    they were SceneNametableRle/B/C.
- **Pointer operands.** 32 pointer-immediate pairs now use `#<Label/#>Label`:
  - title, scene, card, continue and text-line commands;
  - FelixSpawnList, RamVramCmd and PrgRamBuf.
  - The bytes are unchanged and verified. The FelixJump Y-speed pair is a value,
    not a pointer, and now has a comment instead.
- **Stale names in prose were replaced:**
  - Sub_E19F becomes SpawnObjectList and Sub_DDC3 becomes AddScore.
  - ObjField734/78C/7CE become ObjAnim/ObjContactA/ObjHitPoints, and ObjSavedState
    becomes ObjXFrac.
  - PpuRenderingOff becomes DisableRendering, and EndingScreen becomes StoryScene.
  - 15 raw RAM addresses in prose became symbols.
- **Wrong comment corrected.** RoundStartMode $F3B1 said "per-round counters"; it
  actually resets HitboxExtraW/H. LoadLevelHeader's sprite-set note had an
  off-by-one address.
- **Generic RAM name.** Var3D0 became TitleSeqCounter. It is the title object's
  sequence counter: the bounces, a 60-frame countdown, then the colour-variant step.
- **Region notes.**
  - 14 phase-1 regions that sit inside known tables now say which table and which
    entries they hold. These include SndEnvCmdTable, SndStreamCommandTable,
    SfxPriority, the attack tables, RoundInfoTable and RoundMusicTable.
  - Before, they said "reached through a pointer" or "consumer not yet
    identified", next to commentary that named the consumer.
- **File header.** It promised Sub_XXXX/Tbl_XXXX/Bnn_ names and _Skip labels that
  no longer exist. It now describes the current naming.
- **Kept on purpose:**
  - Address-suffixed return stubs and lone RTS bytes (ObjReturn_/ReturnStub_/
    OrphanRts_). For these the address is the identity.
  - The informal family references CameraXMax, MetaPatch* and ScrollX/Y.
  - The intentional StatusBarTemplate rename note.

## Inventory

- review.json has 1401 scaffold entries, all reviewed with summaries and source
  locations.
- It has 1214 units, all reviewed: the 1199 carried units plus 15 new data labels.
  Every Code entry has units.
- 942 of 942 code entries are named. There are 825 local labels, 274 data labels
  and 429 routine headers.

## Remaining uncertainties (semantic or reachability only)

- **Natural reachability of Static code.**
  - The boss handlers ran only in artificial arena visits.
  - The world-8 boss (state 10) was never reached.
  - The lone RTS bytes, BossReverseX ($A66B) and bank 12 UnusedFloater_Run ($977A)
    were never fetched.
  - This affects classification confidence, not readability.
- **Tentative roles:**
  - the visible effect of BossArenaHelper;
  - SFX with no caller;
  - unused DMC output;
  - SndStreamParamDD/E1, which are written but never read;
  - the zero-page $FF read in SndCmdFadeOut;
  - the TextMode 0 messages;
  - the ColumnSliceTable sharing;
  - the metatile-set overrun in bank 11.
- **Map labels.** The new data labels exist only in the commentary. Adding the
  matching map labels would be optional.

The mechanical audit checks the inventory and rebuild fidelity. It does not judge
semantic or prose quality; that judgement is the review described above.
