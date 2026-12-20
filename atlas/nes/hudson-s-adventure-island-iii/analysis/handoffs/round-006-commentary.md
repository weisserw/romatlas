# Round 6 commentary and final acceptance handoff (checkpoint pass-006)

- **Status:** current-source readability is complete and the final editorial audit passed, again after the accuracy pass below.
- **Classification:** 262158/262160 bytes evidence-backed, 2 bytes user-authorized Manual fallback (not proof), 0 unknown.
  See analysis/residual-fallback.md.
- **Audit:** `commentary.py verify` and `audit` both returned ok=true, byte_identical=true; 1194/1194 entries reviewed, 1136 units.
  - game.asm sha256 f66010d1d742e053b970246c0092898878e3bd3c9a12071ffd52b10a9a4f13d1 (before the accuracy pass: 28aedf24...185d)
  - ROM sha256 3685ced5c01174fc6f8ad8a7e399307e6891f84b6a16daf570bf43cc6c1209f6 (unchanged)
- **Preserved:** the round-5 commentary is at analysis/round-5/commentary/, with copies of cmt.py, review.py and cgaps.py beside it.
- **Review credit:** 994 of 1194 entries match round 5 exactly, 200 differ, 0 were dropped. After the first worker it was 1168/2/24;
  the accuracy pass changed 179 entries. analysis/tools/carrycheck.py (new) makes this comparison and checks every line reference.
- **Source diff vs round 5:** comments and symbol names only. Instructions, operand values and data are identical (20865 non-comment
  lines compared; 52 global symbols and a few branch labels were renamed).

## Spot review
Random sample of 40 code regions (banks 10-15) and 52 non-code regions (header, banks 0-15, CHR), longest listings read in part,
plus a search of comments for raw RAM addresses. Corrections:
- ScoreBcd is least significant byte first (the note said the opposite); the HUD's last digit is always 0.
- Sound command $F8: sets a detune flag (was "sweep"); a parameter other than $FF or $FE loops forever at 15:$EB46.
- PrizeFruit (11:$BC6A) overwrites its list pointer's low byte, so it reads the energy amount from $BD01,Y.
- AreaExtraParamTable (15:$F9C4): frame masks and alternate CHR banks for R0/R1 (was "role unresolved").
- AccelerateLeft form 1, ObjectStateNone (states 12-13), attribute 6-7 wording, the boss-flash threshold, ScriptPushAwayIfFlagged
  speed, SavedScriptTimer slot 0 and the spare byte after PlayerHitBoxByForm.
- Comments that gave raw RAM addresses now use the symbols.

## Accuracy pass (second worker)
All 926 code regions of banks 10-15 were read in full against their headers, inline comments and symbol names, plus the RAM notes.
None of these banks is unfinished. Not read in full: data tables inside banks 10-15 (only as far as the code uses them), data banks
0-9, object scripts, sound data and CHR. About 225 notes changed. Main kinds of error:
- Direction or sign: PlayerFacing (was PlayerFormFlags), ScrollDirectionX, knockback, slope directions, credits and logo scroll,
  ScriptPushAwayIfFlagged (was "toward"), ScriptChargeDuringAttack (was "flee").
- Wrong condition: HighJump end step (longer rise, not shorter), columns-only areas (was "stop column drawing"), sound priority
  (lower ids win), ScriptWaitPlayerNear, ScriptSinkUntilOnScreen, ScriptFallToGround, GoalBonus, IslandBossArea.
- Wrong quantity or bit: score x10/x100, prize lives and ten fruit, ObjFlags and ObjDefFlags bits, terrain probe offsets, IRQ order.
- Symbols renamed: 52 globals; the old names survive only in historical records (for example TitleMenuText in round-004-redirect.md).

## Remaining
- The two fallback bytes: stray RTS vs data is unresolved.
- The code of banks 10-15 had one full read by one reader. Isolated errors may remain, and the data, script and sound notes were
  only sampled.
- archive-options.json was left to the coordinator. It does not yet list the round-6 handoffs, analysis/residual-fallback.md or the
  analysis/round-5/commentary/*.md snapshots.
- No toolkit issues found.
