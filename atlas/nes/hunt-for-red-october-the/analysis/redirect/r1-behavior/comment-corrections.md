# Source comment corrections and confirmations

For a commentary follow-up. Labels are those of commentary/source. "Seen" means seen in the emulator, with the RAM edits recorded in the evidence file.
Nothing here needs a classification or byte change.

## Corrections

1. `warship_is_destroyed` (bank_9.asm)
   - Now: "Apparent bug ... As read from the code, this is never true for five parts, so a destroyed part can be hit and counted again. For part 1 ... ignores every hit."
   - Change: drop "apparent" and "as read from the code"; both effects are confirmed. Add what follows from them. `warship_count_down` is reached only by a hit on a part that already shows its last damage frame. With the intended index that hit would be ignored here, so the counter could never fall and the encounter could not end. The game can be finished only because of this mistake: any six hits on parts at their last frame end it, even all on one part.
   - Evidence: `evidence/warship-first_battle.json`, `warship-tropic.json` (requested hits), `warship-player-fire.json` (player missiles). The point about the intended index is static.
2. `warship_hit_script`, `warship_next_damage_stage`, `warship_parts_left` (bank_9.asm, ram.inc)
   - Now: "Parts not yet destroyed"; "Carry clear means that the last frame was already shown and the part is destroyed".
   - Change: the counter is the number of hits still needed on parts at their last frame, 6 at the start. Reaching the last frame does not lower it; every later hit does.
   - Evidence: `warship-first_battle.json`, part 0 hits 6 to 12.
3. `unref_list_ptrs`, `unref_byte_list_a`, `unref_byte_list_b` (bank_e.asm, E:935B-E:936F)
   - Now: "Two pointers to the lists that follow; no reader was found", "Twelve small values; purpose unknown", "Five small values; purpose unknown".
   - Change: this is the frame pointer table of object type 15 (`no_object`) and its two sprite frames. `object_frame_table_ptrs` entry 15 (F:F417) points to it. Frame 0 is `sprite_frame 20, 10, 4, 2` with tiles 00 0E / 00 0F / 0D 10 / 00 11; frame 1 is `sprite_frame 0, 0, 1, 1` with tile 00, which is empty. `build_metasprite` reads it. Suggested names: `no_object_frame_ptrs`, `no_object_frame_0`, `no_object_frame_1`.
   - Evidence: `evidence/no-object.json` (reads of E:935B-936A and the five sprites), `frames/noobject.png`.
4. `OBJ_NO_OBJECT` (constants.inc), `no_object_states`, `empty_script` (bank_e.asm)
   - Now: "Placeholder type: one hidden frame, no graphics"; "Show frame 0 (nothing) for ever".
   - Change: frame 0 is a visible picture of five tiles. In the test it looked like a small submarine, drawn with the tiles that happened to be loaded; the tile bank for this type was not checked.
   - Evidence: as item 3.
5. `level_select_screen` (bank_9.asm)
   - Now: the menu "cannot be reached"; "Never taken".
   - Keep, and add: the menu itself works. With the program counter moved past the branch, A steps through the seven entries and wraps, and Start begins the level shown, for all seven.
   - Evidence: `evidence/level-select.json`, `frames/menu2.png`.
6. `radar_plot_next_object` (bank_c.asm)
   - Now: icons "of slots 15-17 overwrite shimmer_phase and obj_contact_info of slots 0-8".
   - Change: add that the four bytes are written for free slots as well, so this happens all the time, about once per 2.6 passes. `sink_line` ($03AD) shares the area too, but is used only by the title sequence.
   - Evidence: `evidence/radar-overwrite.json`. See the handoff for what is known about the effect on hits.
7. `spawn_object` (bank_e.asm) and `object_keep_slot` (bank_f.asm)
   - Now: "A type whose flags have bit 0 set may evict an object whose obj_flags bit 0 is clear"; "The test may be inverted" (uncertainties.md).
   - Change: the rule is confirmed. The victim is the lowest slot from 2 up without the flag, whatever it holds; a live warship part was replaced in the test. Add that the flag can be lost: the spawn actions of the warship parts (`warship_spawn_jet` and its neighbours) store $50 over the whole of obj_flags of the calling part. Whether the test was meant the other way round stays open.
   - Evidence: `evidence/evict.json`.

## Confirmations

| Label | Claim | Evidence |
|---|---|---|
| `player_movement`, CHEAT_QUICK_STOP | With bit 2 the submarine stops at once when the d-pad is released | `cheat-bits.json`: speed 256 to 0 within 4 frames, against about 28 frames without |
| `op_add_score`, CHEAT_DOUBLE_SCORE | With bit 5 each award counts twice | `cheat-bits.json`: 15 points became 30 |
| `enemy_man_state_5` | After the first walk he stays at the left end and keeps shooting | `enemy-man-5.json`: x stays 224 for 1400 frames |
| `dock_gate_state_0` | Launches no submarine | `dock-gate.json`: no type 67 object in 400 frames. The script also has no spawn command |
| `build_metasprite` | Misplaces tiles when two or more columns are hidden at the left edge | `no-object.json`: at left edge -14 the tiles of column 2 appear in column 3 |
| `bomb_state_0` and following | Standing still at a bomb defuses it; all bombs defused opens the exit | `sabotage-first-room.json`, `sabotage-last-room.json` |
| `star_fortress_destroyed_script`, `crystal_fortress_state_5_destroyed`, `undersea_base_state_6_destroyed`, `warship_hit_continue` | Points and end of the section | `victory-*.json`, `warship-*.json` |
