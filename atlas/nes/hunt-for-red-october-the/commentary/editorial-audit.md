# Final editorial audit

Source: `commentary/source`, checkpoint pass-001. The same text is in `review.json` under `editorial_audit`.

## What was read

| Part | How |
|---|---|
| Code, banks 9-F | All 549 routines in full, code against comments |
| Data tables, banks 9 and A-F | All looked through; large ones by their first rows |
| Behavior scripts, bank 9 | The second half |
| Behavior scripts, banks A-F | About one script block in six |
| Banks 0-8 | Every family heading and format comment, about seven records per bank |
| CHR | Headings only |

An earlier pass of the commentary phase had read every script against its comment. That was not repeated.

## Corrections from the redirect round
1. `warship_is_destroyed`: the index mistake is stated as a fact. The encounter can be won only because of it; that part is read from the code.
2. `warship_parts_left` and its users: the counter holds the hits still needed on parts at their last damage frame, six at the start.
3. E:935B-936F: now `no_object_frame_ptrs`, `no_object_frame_0` and `_1`, written as sprite frames.
4. `OBJ_NO_OBJECT`, `empty_script`: frame 0 is a visible picture, not an empty one.
5. `level_select_screen`: the menu works once its branch is passed.
6. `radar_plot_next_object`: the overwrite happens for free slots too and can change hits on the player.
7. `spawn_object`, `object_keep_slot`: which slot is replaced, and how the keep flag gets lost.

`metasprite_steps_unref` and `warship_random_spawn_tables_unref` were already described correctly. `analysis/investigation.md` now says so as well.

## Other mistakes found and fixed
- The message lists between levels were named after the next level. The code uses the level just completed.
- `player_tilt_frame`: frames 1-7 point the nose up and 8-14 down, not the reverse.
- `ambassador_dialogue`: the byte written while A is held is the text delay, not a map variable.
- `object_near_player_random` also passes for objects 217 to 256 pixels to the left.
- `text_no_power` is copied by the radar code, not by the pause code.
- CHR bank $73 holds the radar icons besides the ice block.

## Readability
- Immediates shown by name or character: 384 before, 1217 of 2581 now. New constants cover object flags, states, status bar bits, PPU values, VRAM positions, palettes, banks, level chains and limits.
- The level order, section lists, object flag table and script flips and priorities use these names too.
- Notes were added in about 110 places. Uncommented stretches of 45 or more instructions fell from 54 to 16.

## Limits
- 1364 immediates stay plain. 711 of them are 0 or 1; the others are mostly coordinates, speeds, offsets and counts.
- 119 stretches of 30 or more instructions have no inner comment. Most are unrolled copies or the same limit code repeated per direction.
- Statements marked as seen in the emulator come from runs with edited RAM.
- The sound prose was left as it was, and no sound was listened to.
- Open questions: [uncertainties.md](uncertainties.md).

## Archive repair
After this audit, 186 text rows were respelled in hex and 39 message labels got a gist. The changed lines were reviewed and the audit was run again; nothing else was reread. Details: [archive-repair.md](archive-repair.md).
