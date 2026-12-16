# Final editorial audit (checkpoint pass-004)

Scope: final acceptance of commentary/source/game.asm (single ca65 source, rendered by
tools/cmt_apply.py from commentary/before/game.asm plus commentary/notes/*.txt) against map
checkpoint pass-004. Prior review credit from round 2 (pass-003) was reused: the round-2 notes
were carried by bank + CPU address (= physical range), and only the one changed record plus
concrete editorial defects found by targeted scans were edited. No whole-source rewrite.

## Baseline change
pass-004 differs from pass-003 only at physical 0x14254 (bank 5 CPU $8244, 1 byte): previously
Unknown, now region 607, Data, Manual provenance, label b5_ManualFallbackByte_8244. The previous
commentary was preserved at analysis/round-2/commentary/ (identical copy, diff-checked) and
commentary/ was prepared fresh with scripts/commentary.py prepare (607 scaffold rows, baseline
byte-identical). The carried render differed from round 2 only at that byte's header/label.

## Manual fallback (reported separately from evidence)
b5_ManualFallbackByte_8244 is generic data of unknown meaning. It is Data only because the user
explicitly authorized a manual fallback for the last residual bytes; nothing establishes that it
is data. Its value would decode as RTS right after the JMP that closes BuildingMaze's input loop,
so it may be an unreachable routine end; no branch, call, pointer, table reader or observed fetch
reaches it (lead L-013). The source note, its review.json row/unit and uncertainties.md say so.
No further research was done on it.

## Checks performed
- Stale classification wording: no "Unknown (unclassified)" section headers remain; remaining
  "unknown in round 1" phrases are accurate classification-history notes on L-003/L-010/L-012
  data. The file header still described "L_xxxx fallback labels" (none exist) and gave a wrong
  example of an address-suffixed symbol; rewritten.
- Labels: 1,113 code labels, 0 mechanical fallback labels; 0 numeric RAM operands, 0 numeric
  absolute/zero-page operands.
- Numeric immediates with understood roles (sampled per category across banks 4-7):
  sound/music request ids, palette ids, GameModeRequest/AreaType values, object/shot slot loop
  strides and bounds.
- Contradictory names: palette constants whose ids are shared by more screens than the name said.
- Duplicated or opcode-paraphrase comments: comments restating the symbolic operand.
- Address-only cross references in prose where a label exists.
- Inventory: every review.json row and unit status=reviewed with summary and a valid
  game.asm line; every Code row has units.

## Fixes
- $8244 note/label/unit rewritten as above.
- New constants (notes/01-ram.txt) used via notes/70-final-audit.txt: SND_TITLE, SND_INTRO,
  SND_STREET, SND_BOSS, SND_NOOSE_SCENE, SND_BUILDING, SFX_HEALTH_UP, SFX_MAZE_STEP, SFX_PAUSE,
  SFX_LOCK_ON, SFX_SPLITTER_HIT, SFX_PHASED_HIT, SFX_KEY_USED, PAL_TITLE_FLASH, PAL_LIT_SEWER,
  MODE_PLAY/MODE_ENTER_AREA/MODE_BOSS_FIGHT/MODE_ENDING, AREA_STREET, AREA_LIT_SEWER.
- Stale numeric aliases of existing constants replaced: SFX_ITEM_USED ($34, bulb use),
  ITEM_COUNT (boss item refill loop), SHOT_POWER_BURST (shot hit test), OBJ_SLOT_SIZE /
  OBJ_SLOTS_END in 14 bank-6 object loops (spawners, hit tests, boss setup copies),
  SHOT_SLOT_SIZE / SHOT_SLOTS_END in the fixed-bank shot slot search and shot record clear.
- Renamed for consistency with all uses: PAL_COPYRIGHT -> PAL_TITLE (also the title screen),
  PAL_TITLE_MENU -> PAL_MENU (also the status screen).
- Removed or rewrote comments that only restated operands (e.g. "SoundCommand = SNDCMD_RESUME",
  "GameModeRequest = keep playing", "sound/music id 6"), and corrected the area-entry comments to
  say the street tune is requested regardless of AreaType (AreaMusicTable is used only after the
  Lurch scene).
- 195 address-only cross references in block/end-of-line comments now name the routine or table
  (e.g. "BossSpawnShotFreeSlot ($92EF)"); window base addresses and table-arithmetic expressions
  were left numeric. Boss5Update header rewritten as prose; Boss5Update's damage/defeat path got
  the same block comments as the other house bosses.
- 453 bank-3 data units (sound headers, track streams, loop/subroutine targets, envelopes, DMC
  sample records, bank tails) had no inventory summary; each now has a format/role summary
  derived from the documented stream command set (inventory only; source text unchanged).

## Residual uncertainties
See commentary/uncertainties.md (Round 1, Round 2, Final acceptance). Main items: $8244 manual
fallback (L-013); ShotSlotIndex convention; duplicate boss tables; tentative object/boss/sound
names (sound names come from call sites, not listening); Boss1Unused* owner; Obj0A solid-tile
behaviour; L-007 per-byte data semantics. Single-use scene ids (intro tunes $1E/$1F/$20,
scene palette and CHR-set ids) stay numeric with explanatory comments.

Classification note: this audit covers source readability and inventory only. Whole-ROM
classification is complete at pass-004 only because of the manual fallback byte above.
