# Round 2 commentary handoff (Cowboy Kid, NES MMC3)

Status: COMPLETE. Every byte is classified, the source is readable, verification is fresh,
and the final editorial audit passed.

## Scope / baseline
- Input checkpoint is pass-002 (100% classified; maps/current.json == analysis/state.json == pass-002).
  The map changed from the round-1 baseline. The round-1 commentary was moved, unchanged, to
  analysis/round-01/commentary/. A fresh baseline was then prepared with `commentary.py prepare`
  (byte-identical).
- Carried forward by CPU address in each bank: commentary/notes/*.txt and commentary/tools/annot.py.
  Source is regenerated from the frozen before/ (the build checks that every carried
  label and comment lands on an instruction or data start). review.json was rebuilt on the new
  scaffold. Round-1 review summaries were all generated, so no hand-written prose was lost.
- No structural classification changed. input/game.nes is unchanged (sha256 f020fe86...). Toolkit not modified.

## Work done
- All 40 pass-002 code regions are named and explained. Examples: the L008 sound handlers (MusicCmd81_VolumeUp,
  MusicCmd82_VolumeDown, MusicCmd8F_DropRepeat, SfxCmd2_VolumeAdd, SfxCmd7_WaitAdd), fixed-bank
  library code (HideSprites..ShowLeftColumn, NametableAddrToPixel, DisableNmi,
  FillUploadBufferFF, CopyToUploadBuffer, MergeAttributeRect, WriteTileAtAlt, ClearScreen0,
  FarCall12, SetObjFlipFromFrame + B18/B19/B23 copies), StageClearToArea40, ApplyDirDisplacement
  (with the DirDisplacement table), PickRandomWalkLength, CellsBothClass3x, NudgeObjBackward/Forward,
  ObjScreenToWorld, EvtGotoPageExit8, StartSpriteFrameOdd. The three weak stubs and the
  fragments with no known path into them are described as such. Their reachability is not claimed and they are not called dead.
- New data: curated notes for the consumer-proven extents (L009) and the 18:$992F padding byte.
  The rest of the new data carries generic notes. Map process text was removed from the source.
- Editorial fixes:
  - Var06F4 -> StagesCleared.
  - Bank 31 $F15F CheckAllPlayersOut -> CheckStageTimeUp. It tests the timer digits and
    calls $8075 = JT_GameOver.
  - StageTimerDigits are m:ss, which resolves an uncertainty.
  - $07EE -> ExitFreeze.
  - Scratch $0C-$0E/$18/$19/$26 are now symbolic.
  - Stale UNKNOWN/L008 comments removed.
  - Generated branch labels fixed: jmp/rts trampolines are no longer called "Loop", `Set<Var>To<value>`
    replaces the misleading numeric suffixes (e.g. "SetPlayerJumpStage2" stored 1), `_N`
    disambiguators are used, and the echoed routine name is dropped from Load/Check names.
  - JumpStageMachine and UpdateEnemies branches have hand-written names.

## Readability assessment
- All classified source (code in banks 10, 12, 16-31) has descriptive routine names, header explanations
  and symbolic operands. Data-only banks have banners and region notes. The header and CHR are described.
- Accepted limitations, recorded in commentary/uncertainties.md and editorial_audit notes:
  - About 2,500 local labels in banks 22-31 are still derived from control flow. They are accurate but not game-specific.
  - About 160 tables are named after the routine that reads them (`<Reader>Data`).
  - About 620 raw RAM operands keep their addresses because their roles are not established.

## Verification / audit
- `commentary.py audit`: ok, byte_identical true, 1888 regions reviewed, 2470 units,
  editorial_audit true. Source game.asm sha256 1b245ed2...29e (commentary/audit.json).
- Reading copy refreshed: commentary/reading-after.asm.

## Leads raised (commentary/notes/questions.md)
- Q4 (optional): check with a bounded run that time-up at CheckStageTimeUp reaches JT_GameOver
  (that pair $0E is mapped there).
- Q5 (optional): the writer and role of $0139 (bit 0 gates UpdateEnemies' AI step, bank 24 $80CA).
- Q2 (L008) is resolved. TK-004 is recorded (commentary.py has no rebase path, minor).

## Remaining gaps
- None for readability or editorial acceptance. The optional work is to give game-specific names to the
  remaining control-flow-derived local labels and the `<Reader>Data` tables.
