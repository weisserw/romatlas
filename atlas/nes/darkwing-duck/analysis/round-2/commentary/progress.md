# Commentary progress (round 1 history, then round 2)

## Round 1 (prepared from pass-001; frozen baseline in before/, baseline.json)

How the source is produced: commentary/source/game.asm is rendered from the frozen
commentary/before/game.asm by commentary/tools/asmtool.py (`python3 asmtool.py build|review`
from commentary/tools) using the hand-maintained database commentary/tools/notes.py. Only
labels, symbols and comments change; instruction encodings are untouched. Make future edits
in notes.py (or extend the renderer) - a hand edit to game.asm would be lost on re-render.

Scope covered (all 913 scaffold entries, 548 units reviewed in review.json):
- Symbols: hardware/APU/joypad registers, MMC1 serial registers, ~150 RAM variables and the
  16-slot object field arrays, joypad masks (BTN_*), PlayerState values (PS_*), ROM tables
  (jump tables, palettes, spawn lists/templates, hitbox tables).
- Every JSR/JMP/branch target inside classified code is a label; fixed-bank calls into
  $8000-$BFFF are resolved only when the same block selected the bank with LDA #n/JSR SetPrgBank.
- Routine comments for every entry point in all banks: fixed-bank engine (NMI, scheduler,
  bank switching, PPU buffers, camera/scroll drawers, collision, movement, player state
  machine, stage/section loading), bank 2 scenes/text/stage-select, bank 3 sound driver,
  bank 4 spawner/pause, bank 5 renderer, bank 6 object types < $47 and bank 1 types $47-$7F
  (bosses, boss doors, lifts, hook points). Spawn-list facts added to object handlers.
- Data regions carry their phase-1 role note; unknown ranges carry an honest note and lead id.
- Region headers for contiguous code runs were merged for readability (provenance per range
  stays in maps/pass-001.json and review.json).

Interpretations changed vs phase 1: object slot roles (0 player, 1 HUD, 2-4 shots, 5-15
enemies); bank-1 handler set = bosses + late-stage gimmicks (not only "types >= $47");
ObjHitbox bit 7 = stand-on platform, bit 6 = shootable; ObjHealth bit 7 = shot-immune.

Remaining gap: descriptive branch labels (mechanical names remain, see uncertainties.md).
Verification: commentary/verification.json byte_identical=true (fresh run at handoff).
Reading copy: commentary/reading-after.asm (refreshed). editorial_audit stays pending.

## Pass B
Scope: replaced every address-only branch label (1,563 locals + 341 continuation globals) with
derived condition names (tools/autolabel.py) or hand names; hand names and block comments for
the fixed bank ($C115-$FC3F) and banks 4/5.  Remaining: in-body comments for banks 6, 1, 2, 3
(see analysis/handoffs/round-01-commentary.md "Pass B").  Verification: byte_identical=true
(fresh); reading-after.asm refreshed.

## Round 2 (pass-002 map)

- Prior commentary preserved under analysis/round-1/commentary/ (full copy, including tools,
  review.json and source).  Fresh `commentary.py prepare` from pass-002 (baseline verified);
  tools copied to commentary/tools and the hand database notes.py carried forward by CPU
  address/bank (all keys still resolve; one stale key, $A4EE code, removed after L-020).
- Tool fixes: Padding region headers parsed (they were mis-printed as UNKNOWN notes);
  RAM symbol offsets up to +255 (OamBuf+128..); phase-1 data labels that duplicate a CPU
  equate are dropped; MMC1 register writes use MMC1_* names; unnamed ROM table operands get
  <Field>Tbl_<addr> names from their consumer (raw ROM operands 346 -> 76).
- New/changed names: EndingScene, StageClearSceneSetup, StageClearBonusTally, BonusTallyLoop,
  AddScore100, ExtraLifeCheck, AddExtraLife, ShowScoreSprites, EndingSceneSetup (bank 2);
  SndCmdPauseMusic/ResumeMusic/FadeIn/FadeOut/PitchScale, SndMusCmdChTranspose (bank 3);
  RenderObjectsAlt, MetaspriteObjectAlt (bank 4); DeactivatePlayerSlot (bank 5); fixed bank
  PpuCtrlNmiOff/On, FillRamPages, ClearSpritesWaitFadeIn, JsrInlineJumpDispatch, MoveUpSnap,
  PartnerTopFragment_F68F, DrawSpritesAltAndWait, FadeOutClearKeepBank,
  SpritesOffRenderingOffKeepBank, RenderingOnFadeInKeepBank, StopTask, EndCurrentTask;
  DecObjTimer2 (bank 1); RAM ExtraLifeStep ($6B); 40+ hand table names (palettes, renderer
  tables, L-016 short tables).  Corrected: bank-5 label @FacingRight -> @FirstFrameSet (it
  selects the frame-record set); stale comments about unclassified gaps (PlayerSt14, GameLoop
  bank-4 drawer, driver commands, SndPitchScale, SndFlags) rewritten.
- review.json: 923/923 entries and 579/579 units reviewed (editorial_audit pending).
- Verification: `commentary.py verify` byte_identical=true; reading-after.asm refreshed.
