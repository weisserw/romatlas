# Commentary uncertainties

Final state after round 1. The source states each of these next to the code. Names in backticks are source labels.

"Seen" means seen in the emulator in runs set up by editing RAM (or, for the level menu, the program counter). Evidence is in `analysis/redirect/r1-behavior/evidence/`. None of these results comes from unedited play.

## Names chosen from pictures or behavior
- Object type names (constants.inc) are descriptions, not official names.
- Sound effect names follow from the code that requests them; nothing was listened to.
- `no_object` frame 0 looked like a small submarine with the tiles loaded in the test. Which CHR bank it was drawn for was not checked.
- `lysenko_portrait` state 4: the gesture was not identified.
- `irq_surface_split`: no visible effect found, so its purpose is open.

## Oddities seen in the emulator
- `warship_is_destroyed` indexes a six-entry table with the raw object type. Part 1 ignores every hit, and parts at their last damage frame can be hit and counted again. Any six such hits end the encounter, even all on one part.
- `spawn_object` replaces the lowest slot from 2 up without the keep flag, whatever it holds, even a live warship part.
- `radar_plot_next_object` overwrites `shimmer_phase` and the contact results of slots 0-8, for free slots as well. Some hits on the player were changed or lost. One of nine was lost with the radar counter left alone; how often it happens in normal play was not measured.
- `enemy_man_state_5` jumps back to its leftward walk, so the man stays at the left end and keeps shooting.
- `dock_gate_state_0` tests for a live submarine but launches none.
- `build_metasprite` misplaces tiles when two or more columns are hidden at the left edge.
- `level_select_screen`: the branch that opens the menu is never taken. The menu itself works.

## Read from code only
- With the intended index in `warship_is_destroyed`, the encounter could not be won.
- `reset_handler` writes the same PPU address 17 times; the EOR in that loop is zero.
- Script op $9F (palette) points to an empty routine, so the palette command of `ice_block` does nothing.

## Intent that the ROM cannot settle
- Whether the keep-flag test in `spawn_object` was meant the other way round. Only bubbles and large explosions set the flag.
- Whether the last jump in `enemy_man_state_5` and the missing launch in `dock_gate_state_0` are mistakes.

## Unused as far as static reading shows
- About 25 routines marked `_unref`; `cycle_backdrop_colors` is in the far-call table but has no caller. A wider search found no reference. That does not prove they are dead.
- `next_sfx` and `next_music` are read but never written.
- Data without a known reader: `data_before_column_table_unref`, `bytes_before_cruise_size_unref`, `metasprite_steps_unref`, the last two columns of `warship_random_spawn_tables_unref`, and the speed limit tables of the player.
- One bank byte in each section header is stored but never read.
