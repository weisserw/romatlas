# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary pass (2026-12-07) — status: incomplete-phase

Method: source/game.asm is regenerated from the frozen before/game.asm by
tools/annotate.py using the annotation notes in tools/notes/*.txt (names,
routine/structure docs, RAM/hardware symbols, bank context for fixed-bank
operands, region and unknown-range notes). Output bytes are unchanged; only
labels, symbol operands, comments and assembler-only .org/.reloc markers are
added. tools/gen_b4.py generates the bank-4 event-handler labels and their
mechanical summaries; tools/gen_review.py fills review.json units/status.
Edit the notes and rerun `python3 tools/annotate.py` (then gen_review.py,
verify, read).

Covered (hand-written routine/structure explanations):
- Fixed bank 7: all routines (boot, NMI, main loop, frame task scheduler,
  bank switching, VRAM/text/CHR loaders, collision system, actor state
  machine and animation, daggers-vs-objects, thief event, items, level
  loading/flow, options/high-score/credit/ending screens, sound wrappers).
- Bank 3 sound driver (music channels, envelopes, commands, effects).
- Bank 5 code (meters, score display) and bank 6 code (intro, GOLD BONUS).
- Bank 4 core: event dispatch/scan, step scripts, spawn helpers, NMI hook,
  ThrowDagger/UpdateDaggers, level 0 event handler.
- ~150 RAM symbols, PPU/APU/joypad register names, 1507 labels.
- Data: bank/region notes, consumer-named tables; unknown ranges carry notes
  (7 individually inspected, the rest a default note).

Not complete (remaining):
- Bank 4 level-event handlers for levels 1, 2, 3, 5, 6, 7 and their helper
  routines have generated labels (LvlNEvent_XXXX) plus mechanical summaries
  only (triggers, spawned states, positions, calls, RAM writes); in-body
  branches are not explained. Ranges: bank 4 $83DD-$86F7, $87B0-$8F1A,
  $8F89-$9291, $934F-$9BD9, $9C85-$A3A8 (118 pending units).
- 76 unknown ranges have only the default note.
- Data semantics of banks 0-2 and most of 3/5/6 tables remain generic.

Verification: commentary verify byte_identical=true (game.asm sha256
f5b8062e...); reading-after.asm refreshed; workspace checkpoint
commentary-001 byte_identical=true (map unchanged from pass-001).

## Round 1 commentary part 2 (2026-12-07) — status: complete (current classified source)

Scope: the bank-4 level-event handlers of levels 1, 2, 3, 5, 6, 7 and their
helpers ($83DD-$86F7, $87B0-$8F1A, $8F89-$9291, $934F-$9BD9, $9C85-$A3A8)
now have hand-written docs (tools/notes/52_b4_handlers.txt), descriptive
helper/branch labels and inline comments at non-obvious branches; shared
handler conventions are in the bank-4 header. All 76 unknown ranges carry
notes: 11 hand-written (60_data_unknown.txt), 65 mechanical inspection notes
from tools/gen_unknown.py (61_unknown_auto.txt).

Names/interpretations changed: Byte0571 -> HubPlatformCount;
SpawnFromBgObject5/3 -> SpawnFromBgSlot3/2 (doc corrected: animation frame
id $9D of slot 3/2); SoundDriverCall_972A -> StopSfxPulse2Noise;
SpawnState_ADBB_AtTimer -> SpawnShotADBB_AtArgs. New RAM symbols:
HitFlashTimer, ColumnSrcA/B, ColumnVramA/B, NmiColumnLenB, ScrollFineAccum,
TileAnimState, Type1KillCount, BossDefeated, Tmp10. Tool changes: gen_b4.py
defers to hand notes; annotate.py re-flows over-long doc paragraphs.

Unresolved: game meanings noted as tentative in source (hub platforms,
level-1 strips, level-7 guardian/goal object, $B41B triple, START palette
effect); NMI bank context for level-1 strips. Redirect leads L-013..L-017.

Review: 840 scaffold entries reviewed (Code 650, Data 107, Unknown 83),
350 units reviewed, none pending; editorial audit reserved for final acceptance.

Verification: commentary verify ok, byte_identical=true (game.asm sha256
ab53be15ff21f7d4b6dc2ed69fd312cf45795939b78cebf085e864abfca102af);
reading-after.asm refreshed; workspace checkpoint commentary-002
byte_identical=true (map unchanged from pass-001).
