# Handoff: round 1 redirect

- Input: round-1-disassembly map and round-1-commentary source. Both unchanged; this phase only wrote research records.
- Classification: 196,624 of 196,624 bytes, no unknown ranges. The leads below fix boundaries and labels, not coverage.
- Record: [redirect/r1-a/result.md](redirect/r1-a/result.md).

## Next: corrective disassembly pass
Apply L07-L12 from [proposed-regions.json](redirect/r1-a/proposed-regions.json) (exact offsets, lengths, labels, evidence and the regions each one replaces), then relabel L13 from [leads.json](leads.json). Keep provenance Static. A scratch candidate map with L07-L12 already validates and rebuilds byte-identical.

## Then: commentary corrections
Names refer to commentary/source/game.asm.

1. Join and drop the `_rest`/`_middle` labels: `flipper_sprites_rest`, `flipper_responses_rest`, `pinball_post_mask_rest`, `wanderer_sprites_rest`, `wheel_item_sprites_rest`, `goalie_leg_masks_middle`/`_rest`, `goalie_body_masks_middle`/`_rest`, `hockey_skater_sprites_rest`, `versus_screens_fill_rest`, `thunder_spinner_sprites_rest`, `pinball_launch_palettes`.
2. `hole_record_ptrs`: five words. Remove the three false words and the warning; `hole_records` starts at D8D4.
3. `thunder_thrower_sprites` is 80 bytes and the spinner pictures start at A6CC. The note that the last spinner frame shares its end with the targets is wrong.
4. `enemy_direction_x`/`_y` and `bonus_scripts`: twelve directions, 0-11. The last four are shallow diagonals (0.75 across, 0.1875 down or up), used by the wave with index 1. Remove "unused variant".
5. `recolour_side` and `item_recolour_table` hide the flippers by painting them in the table colour. Suggested names: `hide_side_flippers`, `item_hide_flippers`. Update their comments and uncertainties.md.
6. `goalie_draw_y` is 20 bytes. Add `goalie_pose_widths` and `goalie_pose_heights`, in pixels, no reader found.
7. `mode_name_ptrs`, `tilt_velocity_ptrs`: only the first 8 and 6 words are pointers. Later `.word` lines such as `bonus_room_melody_rest+157` and `cpu_right_nudge_boxes+1315` are tile or step bytes and need `.byte`.
8. `play_sprite_chr_bank`: confirmed in play for every mode except the bonus room, whose entry is unused. L04 is closed.
9. `title_ball_sprite_counts`: four pictures; the fifth byte is not used.
10. `kicker_spent_tile`: the code loads $93 as an immediate at E:CE02; no reader of this byte was found.
11. `keyword_index` 1 works in one-player matches: it turns the CPU off and pad 1 drives both sides.
12. Flipper sides: A is the right flipper, Left the left one.
13. Attack timers: 0 and 1 lock the standup targets; 2 and 3 are never started. `BALL_HELD` has no store at all.
14. `flipper_overlap_tail`: the map holds this instruction as one two-byte region.

## Rejection review
| Candidate | Evidence | What it rules out | Why it stops |
|---|---|---|---|
| L03, natural entry to the unused routines | Closure over all vectors, jump, dispatch and tile tables | Any static entry through a known table | No writer or selector to follow; running them by force proves nothing more |
| E:CCD1 (16), 5:B228 (10), F:FA34 (2), E:CE3D (1), 5:BDB6 (1), B:A6F1 (8) | Search of absolute operands and immediate pairs, index limits of nearby readers | A direct reader | Clearly data between identified neighbours; only the meaning is unknown |
| F:F4FA, F:F50E | Match all 40 goalie bounding boxes | Chance similarity | Role settled; only the missing reader stays open |
| Bank A byte after the tile masks, four spare angle rows in bank 8 | Tile and word tables do not reach them | Use by any tile | Leftover data, already inside the right regions |
| Dedicated ending | Natural and patched ends of every mode, search of screens and text | An ending screen in the ROM's screen records | None exists to visit |

Strongest competing reading for the L07-L10 splits was that the old boundaries came from real consumers. Each such consumer runs only with another bank, or is an unrelated immediate.

## Recommendation
Run one corrective disassembly and commentary pass. No further redirect round is useful after it: what remains is meaning of a few unread bytes and natural entry to unreferenced code, with no concrete lead.
