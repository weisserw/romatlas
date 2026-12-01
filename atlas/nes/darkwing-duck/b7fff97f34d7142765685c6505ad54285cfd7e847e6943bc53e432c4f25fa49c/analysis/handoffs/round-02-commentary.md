# Round 2 - commentary handoff

Status: COMPLETE for current-source readability on the pass-002 map (editorial audit still
pending by design; reserved for final acceptance).

## Scope
- Map changed (pass-001 -> pass-002), so the whole round-1 commentary was preserved under
  analysis/round-1/commentary/ and commentary/ was re-prepared with `commentary.py prepare`
  (baseline byte-identical).  The generator (commentary/tools: asmtool.py, render.py,
  autolabel.py, notes.py) was carried forward; notes are keyed by bank + CPU address, so all
  round-1 names, comments and review credit re-applied (one stale key, $A4EE code, dropped).
- Edit flow unchanged: edit commentary/tools/notes.py, then
  `cd commentary/tools && python3 asmtool.py review` (rebuilds source/game.asm + review.json).
- Newly classified ranges commented (routine purpose, branch names, block comments, data
  notes): L-011 fixed-bank continuations (FinalStageClear ending chain, StageClearScene walk
  back/tally/fall-through, ReturnToStageSelect tail, PlayerSt14_DoorTransition text scene,
  DrawSpritesAltFadeIn, GameLoop bank-4 draw); L-012 bank-2 EndingScene,
  StageClearSceneSetup, StageClearBonusTally (+ BonusTallyLoop, AddScore100, ExtraLifeCheck,
  AddExtraLife, ShowScoreSprites), EndingSceneSetup and their palettes; L-004
  RenderObjectsAlt/MetaspriteObjectAlt ($9800-$99E8) and its tables; L-005 driver commands
  $F3-$F7 and music command $0B plus the three inline tables; L-018 routines (each says "no
  caller found ... reachability not established"); $F68F fragment (low-confidence note);
  L-013..L-017/L-020 data (phase-1 role notes kept; consumer-based names for L-016 tables).
- Concrete fixes from the reclassification: removed every "unknown/unclassified" statement
  that is now classified (PlayerSt14, GameLoop_DrawWithBank4, SndDriverCommand, SndPitchScale,
  SndFlags, $A4EE region note); Padding headers were mis-rendered as UNKNOWN notes (fixed);
  bank-5 @FacingRight mislabel -> @FirstFrameSet.
- Backlog: unnamed ROM table operands now named from their consumer (<Field>Tbl_<addr>,
  <Field>OffsetTbl_<addr>; convention in the file header); MMC1 writes use MMC1_* names; raw
  ROM operands 346 -> 76.

## Readability assessment (all source)
- Fixed bank and banks 1-6: every routine has a purpose comment, branches have role or
  shared-exit names, non-trivial bodies have block comments; new round-2 code at the same
  standard.  Data regions: hand role notes where established, phase-1 role notes otherwise.
- Weakest spots (acceptable, documented): 76 raw ROM operands (mostly SpawnChild offset tables
  used through Temp/PHA, reset-stub INC $FFE1, sound driver $8000/$8001 writes); mechanical
  <Field>Tbl names; tentative game meanings listed in commentary/uncertainties.md.

## Remaining gaps
- None for current-source readability.  Classification: 0 unknown bytes (pass-002).

## Verification
- `python3 commentary/tools/asmtool.py review`: 923/923 entries, 579/579 units reviewed.
- `commentary.py verify`: byte_identical=true (commentary/verification.json, fresh).
- `commentary.py read`: commentary/reading-after.asm refreshed.
- Toolkit, input ROM and maps untouched; no new toolkit issues; no scratch left.

## Questions for redirect
- $F68F-$F694 (PartnerTopFragment_F68F): code vs data rests on data flow only (0.5).
- L-018 routines: any natural caller (e.g. via JsrInlineJumpDispatch-style inline tables or
  RAM-built jumps)?  A bounded trace of a normal stage run with breakpoints on their entries
  would settle reachability.
- Driver commands $F3-$F7: no direct call site found; a sound-request trace during pause /
  boss intro could show whether pause/fade commands are used.
- EndingScene / GameHalt=$FF: what happens after the ending (credits, reset?) needs a long
  untraced run past the ending (L-019); actor identities unknown.
- Q2 (SndReadByte $8000/$8001 writes) and Q5 (boss warps via $970C/$971A/$9728) unchanged.
