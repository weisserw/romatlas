# Round 3 redirect handoff (attempt r03-a)

- Input: checkpoint **pass-004** (maps/current.json == maps/pass-004.json, sha256 50f3236a...,
  100.00% classified, 262160/262160, 0 unknown) and commentary round 3 (audit passed).
  At the end of this pass, `romatlas verify input/game.nes --generated commentary/source` returned
  `{"byte_identical":true,"ok":true}`.
- Records changed by this pass:
  - analysis/redirect/r03-a/: scene_end.py, scene_end_s5.json and .png, plus before-copies of leads.json
    and scenarios.json.
  - analysis/leads.json: L-020 and a pass record added.
  - analysis/scenarios.json: one note added to S-007.
- Nothing else was touched: ROM, map, state, commentary and the binary are unchanged. Proposed bytes: 0.
  Accepted class changes: 0.
- Unknown complement: empty (0 bytes), so no ledger groups are needed.

## Findings

1. **"5481" vs 5431: a glyph misreading, not an error.**
   - Method: the round-2/3 post-defeat route was replayed from `r02-a/snap/boss_defeated_5_snap.json`
     with unchanged inputs and patches (r03-a/scene_end.py). The script then read the PPU nametable.
   - Row 15 holds tiles `6,5,4,2`. DrawPasswordText writes each digit as tile digit+1, so the digits
     are 5,4,3,1. That is PasswordTable entry 1, which DrawPasswordText selects for SceneIndex 6
     (r03-a/scene_end_s5.json).
   - At screenshot scale, tile 4 renders with a closed left side, so it reads as "8" (pixel dump
     below).
   - Commentary, the table and the password list are correct. S-007 note added.

   ```
   ....######.....###...#####.....##...
   ....##........#.##..##...##..####...
   ....######..##..##.....###.....##...      (third glyph = tile 4, digit 3)
   ....######......##...#####...######.
   ```

2. **The scene-end chain after a boss defeat is traced.** This answers the round-3 commentary
   uncertainty and confirms the static reading. Sources:
   - artificial scene-5 run: r03-a/scene_end_s5.json
   - existing round-3 replay of the scene-29 route: traces/round03-cover-s29.json

   What the trace shows:
   - **Leaving the boss rooms.** The room-0 warp record with bit 7 set:
     - goes through CheckWarpZones $E6F8;
     - calls `jsr StageIntroEnd` at $E6FC, which shows the bank-3 picture screen;
     - decrements SceneIndex (5 -> 4; PrevSceneIndex 5 -> 4).

     StageIntroEnd therefore has a second caller outside SceneEndHandlers, and its fall-through into
     SceneEndNone (`jmp SceneEndReturn`, an RTS) returns to the warp code. The commentary does not
     mention this caller.
   - **The dino-scene exit with BossDefeated set.**
     - CheckExitZone uses ExitZones entry (SceneIndex>>2)+$1C (entries $1D-$23, one per stage).
     - It runs `inc SceneIndex` at $E8E8.
     - CheckSceneExit then increments SceneIndex again, so the total advance is 2 (4 -> 6, 28 -> 30).
     - PrevSceneIndex was latched before CheckExitZone, so dispatch uses the dino scene's entry,
       BossSceneEnd.
   - **Fetch results.**
     - Scene 5 run: $E5B6 (code 2), $E611, $E9F8, $EA7D, $EA86 (`jsr StageClearScreen`) and $EABC
       were fetched. $E5B4, $E604, $E9ED and $EA83 were not.
     - Scene 29 run: $E5B4 (code 3) and $EA83 were fetched. $E5B6, $EA86 and $EABC were not.
   - **When the tests are true.** The $E5A8 test (`SceneIndex == $1D` and BossDefeated) sees the
     first-incremented value. BossSceneEnd's `SceneIndex == $1E` test is true only on the scene-28
     final exit: the ending follows and StageClearScreen is skipped. After stages 1-6 the test is
     false and StageClearScreen shows the next stage's password.
   - **Static only.** CheckExitZone returns carry clear at entry for scenes 5, 9, ..., 29. So
     CheckSceneExit never dispatches SceneEndHandlers entries 4, 8, ..., 28. Of the StageIntroEnd
     entries, only entry 0 (scene 1) is selectable this way. The only readers of SceneEndHandlers are
     $E616/$E61B. This is a static note; it does not prove the entries are dead.

   None of this changes a class, bound, label or provenance. The commentary is incomplete here,
   not wrong. The CheckExitZone comment omits the BossDefeated rectangle and the extra increment.
   -> **L-020** (commentary-only).

## Leads produced
| Lead | Priority | Bytes | Change |
|---|---|---|---|
| L-020 | low | 0 | Commentary only, in fixed bank 8K 15 (CheckExitZone $E8B5-$E8EB, CheckSceneExit, CheckWarpZones $E6FC, SceneEndHandlers, BossSceneEnd $EA7D). Documents the double SceneIndex increment, when the $1D/$1E tests are true, the second StageIntroEnd caller and the scene-5/9/... handler entries this dispatch cannot select. Closes the uncertainties.md round-3 item. Recipe and evidence are in analysis/leads.json. |

## Rejection review (every remaining residual)
Sound prior reviews are reused where the premises are unchanged. The decisive artifacts were
re-checked as listed.

| Residual | Decisive evidence | Why further work is or isn't productive |
|---|---|---|
| Stage-clear password 5481 vs 5431 | r03-a/scene_end_s5.json (nametable) | Resolved: glyph misreading. Stop. |
| Boss-room hand-off, BossSceneEnd $1E test | r03-a/scene_end_s5.json, traces/round03-cover-s29.json | Resolved -> L-020 (commentary). Stop. |
| Lone RTS/JMP code claims (8K banks 6, 8, fixed), SaveObjTemps/RestoreObjTemps, unreferenced fragments (DivideBy10, ShiftLeft6, ObjBlink*, ObjKind13_*, ObjMoveDown1) | r02-a/xref_low.json; r01-a xref; round-02-redirect.md review | Since round 2 there has been no new reference, no new consumer, and no map change in these ranges. The code reading matches recurring source idioms, and the data reading has no consumer. Reachability via an unknown indirect path is the only question left, and it has no classification bearing. No new constraint exists, so stop. |
| Unreferenced sound streams: which track they belonged to (UnrefSndSub1-3 $8FCA-$9027, UnrefSndStream $A590-$A5B2) | r02-a/sndgaps.json | They parse as complete streams, and no header, $FA or $FC points at them. No artifact in the ROM ties them to a track, so the original owner cannot be recovered. The Data class is settled. Stop. |
| Enemy identities per kind, boss part kinds $19-$1D | uncertainties.md; S-007/S-014 boss runs | These are meaning-level questions, and the handlers are already commented mechanically. The SpriteViewer (password 7777) could pair kinds with sprites, but that is naming, with no structural gain. Deferred as optional editorial work. |
| Cut-scene, intro and ending picture content (Bank3_StageIntroScreen/SectionScreen, ending) | r02-a boss_exit_s5_scene4.png, boss_exit_s29_end.png; r03-a/scene_end_s5.png | The screens were visited. What the artwork depicts is not a ROM-structure fact. Stop. |
| HitboxLists box fields, weapon-icon record internals, HudMeterTable, FireTables, UnusedF665, ShotSpriteData layout, BannerTiles text | consumer framing in commentary | The classes and bounds come from the consumers. Field meanings would need a dedicated semantic study, and no classification depends on them. Deferred (no structural gain). |
| Kind $0F blink states / kind-6 landing timer unreachable as written | static control flow | Code is classified; designer intent is not recoverable. Stop. |
| L-006 65C02 PHX/PLX at $E56D/$E57D | byte directives in source | Already documented. No action. |
| DemoScripts 0-2 not traced; DebugMode other readers | uncertainties.md | Script 3 is the only one the code arms, and no reader or setter of other values was found. Tracing them would need artificial selection, which proves nothing about intent. Stop. |
| Natural unpatched playthrough (S-007/S-014) | scenarios.json | Every milestone up to the ending has been visited through the game's own transitions (artificial). A natural run would add only reachability evidence. Deferred. |
| DinoSectionEnd ($E9ED), StageClearScreen final RTS ($EB4A), DemoScript-3 arm ($E604): Static | scene_end_s5.json fetch marks | These are paths the bounded runs did not take: an ordinary (not boss-defeated) scene-4 exit, a Start press or timeout on PASS WORD, and a natural arrival at scene 5. Observing them would change provenance only, and the structure is already supported by control flow. Optional; not worth a round. |

## Recommendation
**(a), light: commentary only.** L-020 is the only ready lead. It is a commentary addition with
0 byte changes; the disassembly step is a no-op and pass-004 stays byte-identical. Apply it in a
commentary/editorial pass. If the coordinator judges that a pure commentary note does not justify a
round, take **(c) terminal**: no structural residual has a credible next step (see the review above).

## Blockers / toolkit
None. TK-001..TK-004 are unchanged. The bridge tools/rpcd.py was started for this pass. Running
scene_end.py against one snapshot takes about 8 minutes.
