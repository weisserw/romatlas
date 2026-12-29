# Commentary uncertainties

Statements come from reading the code. Where play has settled a point, the evidence is in [scenarios.json](../analysis/scenarios.json) and [gameplay.md](../analysis/gameplay.md).

## Meaning not established
Bytes with no reader found. Each lies between identified tables, so they are data, not missing code.

| Label | Bytes | Note |
|---|---|---|
| `digit_table_tail_unread` (E:CCD1) | 16 | follows the digit tiles |
| `menu_table_tail_unread` (5:B228) | 10 | follows the pinball cursor heights |
| `round_mask_unused` (B:A6F1) | 8 | a disc shape |
| `cpu_nudge_pair_unread` (F:FA34) | 2 | same values as the nudge buttons |
| `kicker_spent_tile_unread` (E:CE3D) | 1 | the code loads the same value as an immediate |
| last byte of `title_ball_sprite_counts` (5:BDB6) | 1 | there are only four pictures |

- `goalie_pose_widths`, `goalie_pose_heights`: they match the size of every goalie picture, but no reader was found.
- `skater_field_unread`, `striker_field_unread`, `bonus_flag_unread`, `pinball_flag_unread`: written, no reader found.
- `score_page_flag`: written by the pinball menus. Its only test branches to the next instruction, so it has no effect.
- `BALL_HELD`: the ball dispatcher handles it, but nothing stores this state.
- Title keyword 6 is accepted, but no code compares `keyword_index` with it.
- Fifth picture of each player in `hockey_skater_sprites`: never selected.

## Code with no caller found
- Ball and flippers: `plunger_fragment_unused`, `negative_shift_unused` (skipped by the branch above it), `enable_flipper_slide_unused`, `bend_slow_ball_unused`, `halve_velocity_unused` (skipped because both branches go around it), the debug mover entry in `update_ball`.
- Goalies: `return_to_stance_unused`, `infinite_loop_unused`, `hockey_ball_near_goalie_unused`, `soccer_ball_near_goalie_unused`.
- Attack: `attack_draw_gates_unused`, and the handlers of timers 2 and 3, which are never started.
- Menus: `call_score_registration_unused` with the registration screen, `pinball_submenu_unused`, `restore_banks_unused`.
- `stray_return`: a single RTS.

## Missing data
- The registration tones ask for sounds 38 to 3A, but the stream table ends at 37.
- Sounds 14, 15 and 28 have streams, but no code plays them.

## Limits of the description
- Sound streams are described as a format and by use, not note by note.
- Graphics banks are named by the screens that map them, not tile by tile.
- Coordinates, tile numbers, palette rows and most CHR bank numbers stay numeric.
