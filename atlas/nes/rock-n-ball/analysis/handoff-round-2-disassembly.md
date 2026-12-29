# Handoff: round 2 disassembly

- Corrective pass on round-1-disassembly. Leads L07-L13 were checked against the code and applied; none rejected.
- Checkpoint: round-2-disassembly (maps/round-2-disassembly.json, generated/round-2-disassembly). Byte-identical, [report](round-2-disassembly-verification.json).
- ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).
- 1,382 regions before and after. All code regions are unchanged. New regions have new ids; their evidence is in the map.
- Lengths below are in bytes, in brackets.

## Boundary changes (37 old, 37 new)

| Lead | Old regions | New regions |
|---|---|---|
| L07 | 0:8908 `flipper_metasprites_00` (1572)<br>0:8F2C `table_00_8F2C` (108) | 0:8908 `flipper_sprites` (1680) |
| L07 | 0:9574 `flipper_response_rows_00` (1504)<br>0:9B54 `table_00_9B54` (146) | 0:9574 `flipper_responses` (1650) |
| L07 | 0:9BE6 `target_mask_a_00` (28)<br>0:9C02 `metasprite_00_9C02` (4) | 0:9BE6 `pinball_post_mask` (32) |
| L07 | 0:9C56 `pinball_metasprites_00` (6)<br>0:9C5C `table_00_9C5C` (42) | 0:9C56 `wanderer_sprites` (48) |
| L07 | 0:9C9E `metasprite_00_9C9E` (14)<br>0:9CAC `table_00_9CAC` (178) | 0:9C9E `wheel_item_sprites` (192) |
| L07 | 1:8F54 `goalie_masks_01` (68)<br>1:8F98 `table_01_8F98` (1480)<br>1:9560 `table_01_9560` (1524) | 1:8F54 `goalie_leg_masks` (3072) |
| L07 | 1:9B5C `paddle_masks_01` (138)<br>1:9BE6 `collision_mask_01_9BE6` (32)<br>1:9C06 `collision_mask_01_9C06` (86) | 1:9B5C `goalie_body_masks` (256) |
| L07 | 3:9CB0 `fill_03` (48)<br>3:9CE0 `table_03_9CE0` (800) | 3:9CB0 `bank_3_fill` (848) |
| L11 | 5:B226 `table_05_B226` (12) | 5:B226 `pinball_cursor_y` (2)<br>5:B228 `menu_table_tail_unread` (10) |
| L10 | 5:BBA6 `table_05_BBA6` (96) | 5:BBA6 `mode_name_ptrs` (16)<br>5:BBB6 `mode_name_tiles` (80) |
| L09 | 6:A7DE `metasprite_06_A7DE` (34)<br>6:A800 `metasprite_06_A800` (206) | 6:A7DE `hockey_skater_sprites` (240) |
| L09 | 8:A67C `metasprite_08_A67C` (132)<br>8:A700 `metasprite_08_A700` (76) | 8:A67C `thunder_thrower_sprites` (80)<br>8:A6CC `thunder_spinner_sprites` (128) |
| L10 | 9:A7C9 `table_09_A7C9` (200) | 9:A7C9 `attack_blocker_mask_ptrs` (8)<br>9:A7D1 `attack_blocker_masks` (192) |
| L09 | A:A82C `metasprite_0A_A82C` (160) | A:A82C `bomber_gate_lit_sprites` (16)<br>A:A83C `bomber_arrow_sprites` (16)<br>A:A84C `bomber_item_sprites` (128) |
| L11 | E:CCC6 `table_0E_CCC6` (27) | E:CCC6 `digit_tiles_bottom` (11)<br>E:CCD1 `digit_table_tail_unread` (16) |
| L10 | E:D369 `table_0E_D369` (63) | E:D369 `dot_digit_ptrs` (8)<br>E:D371 `dot_digit_shapes` (55) |
| L08 | E:D8CA `hole_record_ptrs` (16)<br>E:D8DA `hole_records` (174) | E:D8CA `hole_record_ptrs` (10)<br>E:D8D4 `hole_records` (180) |
| L12 | E:D988 `pinball_palettes` (144)<br>E:DA18 `attributes_0E_DA18` (28) | E:D988 `pinball_palettes` (172) |
| L10 | F:E0C9 `table_0F_E0C9` (12) | F:E0C9 `tilt_scroll_ptrs` (12) |
| L10 | F:E0D5 `table_0F_E0D5` (168) | F:E0D5 `tilt_velocity_ptrs` (12)<br>F:E0E1 `tilt_step_lists` (156) |
| L11 | F:F4E6 `table_0F_F4E6` (60) | F:F4E6 `goalie_draw_y` (20)<br>F:F4FA `goalie_pose_widths` (20)<br>F:F50E `goalie_pose_heights` (20) |
| L11 | F:FA32 `table_0F_FA32` (4) | F:FA32 `cpu_back_button` (2)<br>F:FA34 `cpu_nudge_pair_unread` (2) |
| L10 | F:FA5C `table_0F_FA5C` (1386) | F:FA5C `cpu_right_nudge_boxes` (12)<br>F:FA68 `cpu_box_lists` (1374) |

## Label changes (same bounds)

| Range | Old label | New label |
|---|---|---|
| 2:9CE0 (192) | `high_score_names` | unchanged, evidence rewritten |
| B:A23C (42) | `nineball_result_order` | `keyword_button_order` |
| B:A266 (30) | `nineball_result_glyphs` | `keyword_button_names` |
| B:A2C5 (56) | `nineball_score_windows` | `nineball_range_minimum` |
| B:A2FD (56) | `screen_record_0B_A2FD` | `nineball_range_maximum` |
| C:AD41 (24) | `table_0C_AD41` | `enemy_direction_x` |
| C:AD59 (24) | `table_0C_AD59` | `enemy_direction_y` |

## Wording that differs from the redirect
- `hole_record_ptrs`: the five words are not in address order; modes 0-4 use D8F8, D91C, D940, D8D4, D964.
- `hockey_skater_sprites`: five pictures per player, but the selector only gives 0-3. Pictures 4 and 9 are not selected.
- `thunder_spinner_sprites`: the code at 8:A520 adds $40 to the base in mode 3. Bank 8 does not run in mode 3, so the table stays at eight pictures.
- `tilt_*`: each scroll list has a velocity list of equal length.

## For commentary
- The numbered corrections in [handoff-round-1-redirect.md](handoff-round-1-redirect.md) still apply.
- A 7-set match ends at four sets (G26 in [scenarios.json](scenarios.json), patched score). This replaces the static reading.
- Other address-derived map labels were left as they are.

## Open
- Natural entry to unreferenced routines (L03), and the meaning of a few unread bytes. No concrete lead for either.
