# Round 1 — commentary handoff

Status: **incomplete-phase** (routine-level coverage of all classified source;
branch-level commentary of the bank-4 level-event handler bodies remains).

## Scope and method
- Prepared commentary/ from pass-001 (`scripts/commentary.py prepare`; frozen
  before/, baseline.json, phase1-state.json, review.json scaffold of 840 entries).
- commentary/source/game.asm is produced from before/game.asm by
  commentary/tools/annotate.py + annotation notes commentary/tools/notes/*.txt
  (labels, routine/structure docs, RAM/hardware symbols, fixed-bank operand
  bank context, region/unknown notes). Bytes unchanged. To resume: edit notes,
  run `python3 commentary/tools/gen_b4.py` (bank-4 handler labels/summaries),
  `python3 commentary/tools/annotate.py`, `python3 commentary/tools/gen_review.py`,
  then commentary.py verify/read. Do not hand-edit source/game.asm (it is regenerated).
- Classification unchanged (96.63%, 4,414 bytes unknown); map not modified.

## Checkpoint and verification
- `python3 run.py checkpoint commentary-001`: maps/commentary-001.json,
  generated/commentary-001, analysis/commentary-001-verification.json —
  ok=true, byte_identical=true (map sha256 0b578226..., same map as pass-001).
- `commentary.py verify`: ok=true, byte_identical=true, source game.asm sha256
  f5b8062ef1583401bdff496c7611d8bea44eb52d961611cbc1376bc842ae142a
  (commentary/verification.json). Reading copy refreshed: commentary/reading-after.asm.

## Readability assessment
- Fixed bank 7 (14,963 code bytes): every routine named and explained, including
  NMI, main loop, 5-phase GameFrameTasks, bank switching (SetPrgBank/MapBank6),
  CHR-RAM loader (UploadVramBlock incl. RLE format), text/screen pieces, collision
  (DirkCollide, hit classes, BoxesOverlap), actor block layout + state machine
  (UpdateActor/StepAnimation/ComposeActorFrame), daggers, thief event, items,
  LoadLevel descriptor format, level flow (CheckLevelExit/LevelComplete),
  options/high-score/name-entry/credits/ending, sound wrappers. Major branch
  points labelled; minor in-routine branches keep address labels (L_xxxx).
- Bank 3 sound driver: fully explained (music channels, envelopes, commands
  $60-$63, effects, priorities); RAM $0781-$07FF named.
- Banks 5/6 code: fully explained. Bank 4 core (dispatch/scan, step scripts,
  spawn helpers, NmiBank4Hook, ThrowDagger/UpdateDaggers, level 0 handler): explained.
- Bank 4 event handlers (levels 1,2,3,5,6,7) and ~40 helpers: generated labels
  `LvlNEvent_<camera X>` with activation range and mechanical summaries (triggers,
  spawned actor states, placement, calls, RAM writes). **Remaining**: in-body
  branch explanations, bank 4 $83DD-$86F7, $87B0-$8F1A, $8F89-$9291,
  $934F-$9BD9, $9C85-$A3A8 (file 0x103ED-0x123B8 subset; 118 pending review units).
- review.json: Code 595 reviewed / 55 pending (all in those bank-4 ranges);
  Data 107 reviewed (region notes or generic note); Unknown 7 reviewed
  (individually inspected) / 76 pending (default note only). Units: 181 reviewed,
  118 pending. editorial_audit pending (reserved for final acceptance).
- Examples: `UploadVramBlock`, `DirkCollide_ClassifyHit`, `UpdateActor`,
  `LoadLevel`, `MusicChannelTick`, `SfxStart`, `ThiefEvent`, `CollectItem`.

## Findings
- $D8A2 always maps bank 6 (MapBank6): bank 6 is the default gameplay bank;
  fixed-bank tables were linked to bank 6 on that basis (stated assumption).
- Bank 5 $87AD/$880F are status-bar meter/score refresh routines run every frame,
  not level-4-specific code (corrects round-1 handoff wording).
- FrameTask0 calls bank 4 $A8DA = UpdateDaggers (projectiles), not player movement.
- Sub_F533 = PlaySfx (bank 3 $8003); several "score" interpretations corrected.
- Actor block (18 bytes) layout; Dirk at $0390, six actor slots at $03A2.
- Energy/meters: DirkEnergy $0332, SpecialCharges $0331 (max $27).
- Thief enemy steals gold into StolenGold $05F4-$05F6; returned on pickup.
- Restart point: $05EF/$05F0 = restart camera X (the "sublevel" is its high byte).

## New leads / questions for redirect (analysis/leads.json L-008..L-012)
- L-008 bank 3 $8472-$8491: sound command $64 handler (5-entry table bound) — code.
- L-009 bank 4 $A577-$A59F: NmiBank4Hook unrolled tile writer (split-table targets) — code.
- L-010 fixed $C156 (DisableNmi) and $D0DA (deactivate all actors): complete routines, no caller.
- L-011 bank 5 $8989-$8A68 contains BG-object frame table bases $898C/$8A2F.
- L-012 VramBlockTable ($FF62, 16 entries) gives CHR block addresses/RLE in banks 1-4;
  walking RLE streams could bound data and settle unknown windows in banks 1-3.
- Which levels set NmiBank4HookOn ($06B7), StartTogglesEffect ($0714), LevelGoalFlag ($0713)?

## Deferred work
- Finish bank-4 handler body commentary (ranges above), then refresh review units.
- Individually inspect the 76 default-note unknown ranges (or after redirect reclassification).
- Final editorial audit reserved for later.

## Toolkit
No toolkit issues found in this phase (analysis/toolkit-issues.md unchanged).

---

# Part 2 — commentary resumed (2026-12-07)

Status: **commentary phase complete for all currently classified source**
(editorial audit still reserved for final acceptance). Classification and map
unchanged (96.63% classified, 4,414 bytes unknown).

## What was done
- New hand-written notes `commentary/tools/notes/52_b4_handlers.txt` for every
  bank-4 level-event handler of levels 1, 2, 3, 5, 6, 7 and all their helpers
  ($83DD-$86F7, $87B0-$8F1A, $8F89-$9291, $934F-$9BD9, $9C85-$A3A8): per-handler
  setup/active behaviour, branch labels (`<Handler>_Active/_Done`, `Lvl3Boss_*`,
  `Lvl5Boss_*`, `Lvl6_*`, `Lvl7_*`, `Lvl1Final_*`), inline comments on the
  non-obvious branches, and descriptive helper names (e.g.
  `Lvl2_ScriptA_Enemy0038`, `Lvl1_StepStripA`, `Lvl3_ScriptB_ShotFrom0120`,
  `Lvl5_TrackType7Enemies`, `Lvl7_SetGuardState`) plus table names
  (`Lvl1WaveAX/AY/BX/BY`, `Lvl1StripFrames`, `Lvl5BossHookSteps`).
- Shared handler conventions (EventPhase-guarded one-time setup, retry when no
  actor slot is free, dismissal via +$0C = 4 or +$0D = 0) documented once in
  the bank-4 header note (50_b4_core.txt).
- gen_b4.py now emits only the activation-range line for hand-documented
  handlers; no "Mechanically:" summaries remain.
- New RAM symbols: HitFlashTimer $06AF, ColumnSrcA/B $5C/$60, ColumnVramA/B
  $5E/$62, NmiColumnLenB $06B1, ScrollFineAccum $06B9, TileAnimState $0711,
  Type1KillCount $0712, BossDefeated $0716, Tmp10; Byte0571 renamed
  HubPlatformCount (level-6 platform counter, bit 0 = side).
- Corrections to earlier material: SpawnFromBgObject5/3 -> SpawnFromBgSlot3/2
  (they test background-object slots 3/2 and the animation frame id $9D, not
  a nametable tile); SoundDriverCall_972A -> StopSfxPulse2Noise;
  SpawnState_ADBB_AtTimer -> SpawnShotADBB_AtArgs (documented).
- Unknown ranges: 11 bank-4/5/6 ranges got hand-written notes
  (60_data_unknown.txt); the remaining 65 got mechanical notes from
  `commentary/tools/gen_unknown.py` (neighbours, byte statistics, 6502 decode
  check, word-reference search, explicit "left unknown" reason). No default
  notes remain.
- annotate.py: over-long doc lines are re-flowed with their paragraph.
- review.json: Code 650 / Data 107 / Unknown 83 entries reviewed, 350 units
  reviewed, 0 pending (editorial_audit still pending by design).

Resume/regenerate: `python3 commentary/tools/gen_b4.py`,
`python3 commentary/tools/gen_unknown.py`, `python3 commentary/tools/annotate.py`,
`python3 commentary/tools/gen_review.py`, then
`python3 /root/romatlas/scripts/commentary.py verify .` and `read .`.

## Verification
- `commentary.py verify .`: ok, byte_identical=true, game.asm sha256
  ab53be15ff21f7d4b6dc2ed69fd312cf45795939b78cebf085e864abfca102af.
- `commentary.py read .`: reading copy refreshed (commentary/reading-after.asm).
- `python3 run.py checkpoint commentary-002`: ok, byte_identical=true
  (maps/commentary-002.json, generated/commentary-002; map sha256 0b578226...,
  unchanged from pass-001).

## Readability assessment
All classified source now carries routine-level docs and branch-level labels;
bank-4 handlers explain their setup, per-frame work, spawned states/positions
and flags. Remaining address labels are trivial (fixed-bank minor branches,
some data tables). Game meanings stay tentative where noted (level-6
"elevator" platforms, level-1 strips as doors/gates, level-7 guardian and goal
object, $B41B triple after bosses, START palette effect in level 2).

## Findings
- Level 2 ends when both type-1 actors ($B421/$B451) are destroyed
  (Type1KillCount = 2 -> LevelGoalFlag).
- Levels 3 and 5 bosses: goal + BossDefeated when the boss actor's active flag
  clears; both then spawn three $B41B actors in a column.
- Level 5 boss drives NmiBank4Hook through Lvl5BossHookSteps ($A317).
- Lvl2Event_067C compares EventPhase with $63 but never stores it (setup
  repeats every frame; harmless).
- Level-1 strip sources are read by the NMI without a bank switch (bank
  context at NMI time not traced).

## New leads for redirect (analysis/leads.json)
- L-013 bank 4 $815C-$8183: unreferenced ScriptStepD-like routine (code candidate).
- L-014 bank 4 step lists $83D8, $89A9/$89AE, $94B2, $9BDA, $A545/$A54B: bounded, consumer-anchored data.
- L-015 bank 4 $86F8-$871D: two unlisted level-2 handlers (code candidate).
- L-016 bank 5 $BFC9-$BFFF / bank 6 $BFE2-$BFFF: stale copies of fixed $D101-$D137.
- L-017 65 unknown windows in banks 1-6 that look like generic-data continuations.

## Toolkit
No toolkit issues found (analysis/toolkit-issues.md unchanged).
