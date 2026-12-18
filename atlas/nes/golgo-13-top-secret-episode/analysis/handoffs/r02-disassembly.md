# Round 2 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint: pass-002 (maps/pass-002.json, generated/pass-002). `analysis/state.json` and `maps/current.json` hold the same map.
- Verification: `python3 run.py checkpoint pass-002` returned ok true, byte_identical true (analysis/pass-002-verification.json, map SHA-256 99e3acaa...395979). Input SHA-256 unchanged.
- Map: 1,676 regions (was 1,674). 36 old regions became 38 new ones, covering 9,803 bytes. 10 bytes change kind, all Padding to Data or back. No Code region changed.
- Nothing was run in an emulator in this pass, and commentary/ was not edited.

## Outcomes
- 17 of the 19 proposals are applied as proposed, including the optional P-18 and P-19.
- P-05 is narrowed. The merge at 6:B200 is right, but the first 82 bytes are the pointer table that 7:C40A indexes, so they are now a separate region, as in banks 1 and 4.
- P-10 is changed. The split after eight bytes is right; the 27 bytes of Code are rejected. All 29 bytes are one Data region. They equal 6:9133-914F, so they do decode, but in bank 2 the first branch has lost its compare and the last JSR would take its high byte from the table at 2:9150. They are the same kind of bank 6 remnant as 2:9087 and 2:ACD8. No reader or entry was found; this is not a claim that they can never run.
- X-01 and X-02 are new (lead L-022): two more regions that held separate structures.

## Region changes
Ranges are file offset + length. Every region not listed here is identical to pass-001, including its id. New regions have new ids (1675 to 1712). All new regions are Static.

| ID | Start | Old | New | Bytes changing kind |
|---|---|---|---|---|
| P-01 | 1:8009 | 16409+4 Padding `bank1_head_fill`; 16413+3 Data `obj1_table_b1_800D` | 16409+3 Padding `bank1_head_fill`; 16412+4 Data `pause_picture_pointers` | 1 |
| P-02 | 7:DFBC | 122828+67 Data `fix_table_b7_DFBC`; 122895+13 Data `fix_table_b7_DFFF` | 122828+80 Data `fix_table_b7_DFBC` | 0 |
| P-03 | 1:9FCD | 24541+50 Data `obj1_table_b1_9FCD`; 24591+8 Data `obj1_table_b1_9FFF` | 24541+58 Data `obj1_table_b1_9FCD` | 0 |
| P-04 | 1:A7F2 | 26626+14 Data `obj1_table_b1_A7F2`; 26640+18 Data `obj1_table_b1_A800` | 26626+32 Data `obj1_table_b1_A7F2` | 0 |
| P-05 | 6:A800 | 108560+2560 Data `obj_table_b6_A800`; 111120+730 Data `obj_table_b6_B200` | 108560+82 Data `side_sprite_frame_pointers`; 108642+3208 Data `side_sprite_frames` | 0 |
| P-06 | 7:C90B | 117019+4 Data `fix_table_b7_C90B`; 117023+26 Data `fix_table_b7_C90F` | 117019+30 Data `fix_table_b7_C90B` | 0 |
| P-07 | 7:C347 | 115543+6 Data `fix_table_b7_C347`; 115549+8 Data `fix_table_b7_C34D` | 115543+14 Data `fix_table_b7_C347` | 0 |
| P-08 | 7:FE7C | 130700+14 Data `fix_table_b7_FE7C`; 130714+4 Data `fix_table_b7_FE8A`; 130718+25 Data `fix_table_b7_FE8E` | 130700+16 Data `hex_digit_tiles`; 130716+27 Data `level_select_pairs` | 0 |
| P-09 | 2:86AC | 34492+256 Data `fp_hud_records` | 34492+208 Data `fp_counter_records`; 34700+48 Data `fp_counter_panel_template` | 0 |
| P-10 | 2:912B | 37179+37 Data `fp_table_b2_912B` | 37179+8 Data `fp_counter_digit_addresses`; 37187+29 Data `stale_bank6_copy_b2_9133` | 0 |
| P-11 | 1:AE76 | 28294+49 Data `obj1_table_b1_AE76`; 28343+89 Padding `fill_before_AF00` | 28294+48 Data `fp_reward_pairs`; 28342+90 Padding `fill_before_AF00` | 1 |
| P-12 | 2:8B16 | 35622+1434 Data `fp_table_b2_8B16` | 35622+1393 Data `fp_placement_lists`; 37015+41 Data `stale_bank6_copy_b2_9087` | 0 |
| P-13 | 2:A748 | 42840+1624 Data `fp_columns_set2` | 42840+1424 Data `fp_columns_set2`; 44264+200 Data `stale_bank6_copy_b2_ACD8` | 0 |
| P-14 | 5:A424 | 91188+24 Data `sound_period_table`; 91212+8 Data `cut_table_b5_A43C` | 91188+32 Data `sound_period_table` | 0 |
| P-15 | 3:9626 | 54838+1220 Data `dialogue_lists` | 54838+1028 Data `dialogue_lists`; 55866+192 Data `dialogue_expressions` | 0 |
| P-16 | 4:BFE0 | 81904+28 Padding `bank4_tail_fill`; 81932+2 Data `bank4_reset_vector`; 81934+2 Padding `bank4_irq_slot` | 81904+26 Padding `bank4_tail_fill`; 81930+6 Data `bank4_vectors` | 4 |
| P-17 | 5:BFAD | 98237+79 Padding `bank5_tail_fill`; 98316+2 Data `bank5_reset_vector`; 98318+2 Padding `bank5_irq_slot` | 98237+77 Padding `bank5_tail_fill`; 98314+6 Data `bank5_vectors` | 4 |
| P-18 | 5:BD98 | 97704+97 Data `screen_vram_lists_a` | 97704+73 Data `vram_string_b5_BD98`; 97777+12 Data `vram_string_b5_BDE1`; 97789+12 Data `vram_string_b5_BDED` | 0 |
| P-19 | 7:E732 | 124738+300 Data `act_transition_records` | 124738+296 Data `act_transition_records`; 125034+4 Data `final_battle_restart_record` | 0 |
| X-01 | 4:9FE9 | 73721+14 Data `maze_table_b4_9FE9` | 73721+3 Data `maze_grenade_icon_columns`; 73724+11 Data `maze_grenade_icon_template` | 0 |
| X-02 | 4:9195 | 70053+982 Data `maze_layouts` | 70053+54 Data `maze_start_tables`; 70107+72 Data `maze_map_records`; 70179+856 Data `maze_maps` | 0 |

The same list is in analysis/evidence/r02-region-changes.json, with ids and CPU addresses.

## For commentary
- Merged (P-02, P-03, P-04, P-06, P-07, P-14): keep the name and comment of the first old region, and drop the second label and any remark about an accidental split.
- Split (P-05, P-09, P-10, P-12, P-13, P-15, P-18, P-19, X-01, X-02): the old comment covered several structures, so each new region needs its own.
- Moved boundary (P-01, P-08, P-11, P-16, P-17): rewrite. These operands now name a region start, where they used to be label plus an offset: $800C (P-01), $FE8C (P-08), $877C (P-09), $91CB (X-02) and $9FEC (X-01).
- Operands that used a label removed here need another form. The MMC1 writes to $9FFF and $DFFF must not become a data label plus offset. 7:FEB6 (`lda $FE8E,X`) and 7:FED4 (`lda $FE8A,X`) now point at `level_select_pairs` plus and minus two. 4:846E reads pair 3 of the table at 7:C347.
- P-08: 7:FE8A-FE8B are the tiles for digits E and F.
- X-02: mazes $85 and $86 share one map, and so do $81 and $88.
- The comment corrections in analysis/handoffs/r01-redirect.md still apply; none was carried out here.

## Search for more errors of the same kinds
- All boundaries between two non-code regions were listed with the instructions that justify them. The only splits caused by mapper writes or other-bank reads were the known four (7:DFFF, 1:9FFF, 1:A800, 6:B200).
- Every operand that points inside a region was listed. Those far inside a region were the known cases plus X-01 and X-02; the rest are fields of one record or parallel arrays.
- Six operands point into code. Four are table bases that start before their table (4:9102, 5:89D2, 7:DBDE, 7:FE5C), one is the routine at 4:9074 that is copied to RAM, and one is a BIT used to skip two bytes (4:AE91). None needs a change.
- Same-address copies between banks: the three bank 2 remnants are the only ones of 12 bytes or more, apart from the shared reset stubs and fill.
- Column sets: in banks 0 and 2 each set ends at its highest used id, except set 7 of bank 0.

## Remaining doubts
- Bank 0 set 7 (0:BE75): scenes use ids up to 22 of 39. The last 16 records look like normal columns, so they stay in the set.
- 2:9087, 2:9133 and 2:ACD8: the origin as a copy of bank 6 rests on byte equality at the same addresses.
- L-004 (4:80A3, 4:B1AE) stays unexplained. L-021 is narrowed but open: placement and the warship's own step code give only actions 0 to 2; other writers were not traced.
- No new play was done. No natural playthrough exists, and execution coverage is unchanged.

Toolkit findings: no new issue. TK-001 (missing feature, slow NES execution) and TK-002 (documentation mismatch) stand; neither blocks. See analysis/toolkit-issues.md.
