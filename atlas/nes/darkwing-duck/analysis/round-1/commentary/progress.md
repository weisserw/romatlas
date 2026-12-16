# Commentary progress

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
