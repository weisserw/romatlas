# Round 3 commentary handoff

Status: **complete** for current-source readability on checkpoint pass-003. The editorial audit was not run;
it is reserved for final acceptance. Classification is a separate matter: the ROM is still incomplete
(1 unknown byte, bank 2 $8E6E).

## Scope and method
- maps/current.json and analysis/state.json (pass-003, sha256 236e9f85...9fba) differed from the frozen
  round-2 baseline (pass-002). The change is provenance only: 74 code regions went Static->Observed, with no
  kind or boundary change.
- Because the frozen baseline differed, the entire round-2 commentary was preserved intact at
  `analysis/round-2/commentary/` (moved, 9.8 MB). A fresh baseline was prepared with `commentary.py prepare`
  (1349-entry scaffold, the same offsets, lengths and kinds as round 2).
- Names and comments were carried by physical range. The overlay (commentary/annotations/*.txt, keyed by
  PRG bank + CPU address) was copied. The first rebuild differed from the round-2 source only in the
  regenerated provenance headers.
- Review credit was carried by identical (offset, length, kind) from the round-2 review.json:
  - 1187 entries keep round 1.
  - 59 entries keep round 2.
  - 103 entries whose annotation records changed are marked round 3.
  - Total: 1349/1349 reviewed, 855 units.
- All classified source was covered: all 16 PRG banks, the header, the vectors and CHR.

## What changed
**L-RD2-002, all 7 items applied:**
1. **SoundReadStream / SoundCommandTable.** Any byte $C0-$FF is a command, indexed by its low nibble. The
   data uses $F0-$FA and $FF; $xB-$xE are unused.
2. **SndCmd_Halt.** Its RTS leaves SoundUpdate (the rest of that frame's update is skipped). The channel
   stays parked until the note timer wraps after 256 frames.
3. **ScanNewColumn.** Records match at exactly map column +16. Records are sorted, and the skip/stop rules
   are documented. The pointer advances before the row test, so a record whose row fails is consumed. The
   row window is [MapRow, MapRow+ColLen).
4. **Bosses F and G.** In state 1 they wait for Layer0_MapCol >= $100 (FixedScreenMode 5/6).
5. **Boss G.** BossPartsAlive is not updated. The body (kind $28, 130 HP) dies through the slot<21 path of
   BossG_PartDestroyed.
6. **GameFlags bit0.** It lets the player survive a hurt landing at energy 0 ($89DC). Updated in
   PlayerState_Hurt, CheckPlayerOutOfEnergy, the title cheat note, the round-select note and the RAM comment.
7. **Brake trigger at $94A0.** Needs round index 3, X $80-$FF, scroll-right refused and FixedScreenMode 0.
   AutoScroll_Decelerate ($95AF) then runs to EnterFadeToArea (boss E).

**Round-end exit.** The ProgressFlags ($05CB) gate is documented at AtRightScreenEdge and
GameLoop_CheckExit. Every boss battle end sets it to 1 except boss C's.

**Boss life cycle (a concrete defect carried since round 1).**
- DispatchByObjType indexes by Obj_Type-1. The init routines set Obj_Type 2, so table entry 1 runs first.
  The rounds 1-2 "wreck"/"sink" states are therefore the battle start: wait for the arena, draw the body
  into the nametable, start the battle, then the battle movement.
- State 0, previously called the "controller script", is the defeat explosion script that the
  part-destroyed code starts.
- Renamed in all seven bosses. Examples:
  - `BossState_Controller` -> `BossState_Defeat`
  - `BossState_Wreck` -> `BossState_DrawBody`
  - `BossState_Wreck_Sink` -> `BossState_StartBattle`
  - `BossState_Sink` -> `BossState_Battle`
  - `BossF_Wreck` -> `BossF_WaitArena`
  - `BossF_State3/4` -> `BossF_EndBattle/DrawBody`
  - `BossB_PartA/B/C` -> `BossB_Enter/Patrol/Chase`
  - `*_MuzzleFlash` -> `*_PartDeathFlash`
- All state tables now document index, Obj_Type and state.
- The template comments were rewritten. Several were attached to the wrong routine, for example
  "State 15 gun part" on BossPartDestroyed_Gun.
- The "Flash colours etc." blocks are now identified as backdrop flash colours followed by the explosion
  script.

Full list: commentary/progress.md.

## Verification and reading copy
- Fresh `commentary.py verify`: byte_identical=true, source sha256
  a41de548308831ff61818d93abc94b75d2d9ffae0bf4b7dd84f7907062b792d9 (commentary/verification.json).
- Reading copy refreshed: commentary/reading-after.asm.
- input/game.nes, maps/ and the toolkit were not modified.

## Unresolved meanings (commentary/uncertainties.md)
- The game meaning of each boss's movement scripts is inferred.
- Boss C does not open the exit. This is probably because boss D follows it in the same round (not tested).
- The unused StateTable entry-17 words.
- SndCmd_Halt's intended purpose (no stream uses it).
- Static-only routines without known callers (L-C2-001).
- RAM $D0.
- PaletteFlashTables+48.
- The owning records of small generic data pieces.
- Natural-play reachability of the brake and the round-3 end (L-R2-002).

## Remaining gaps
- None in current-source readability.
- Classification: bank 2 CPU $8E6E (physical 20094, 1 byte) is unknown and explained in source. It is the
  accepted residual (L-R2-001).

## Questions for redirect
1. (Low) Bounded check: does boss C's battle end leave ProgressFlags at 0 while boss D's end opens the exit
   in round index 1? Method: the partkill.py recipe on boss C, then on D, watching $05CB.
2. (Low, existing L-R2-002) Natural reachability of the round-index-3 brake and the round-3 end. This is
   reachability only; it has no byte impact.
3. Otherwise: final editorial audit / archive acceptance is the next step. L-RD2-002 is consumed.

Toolkit: no new issues (analysis/toolkit-issues.md unchanged).
