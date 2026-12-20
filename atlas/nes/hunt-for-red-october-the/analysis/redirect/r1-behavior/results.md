# r1-behavior: results

Input: pass-001, 262160/262160 bytes classified. No classification change. Every run starts from an edited state, so nothing here shows natural reachability.
How to replay: `python3 d01_level_select.py`, then `d02_arenas.py <levels>`, then the other drivers. Snapshots go to analysis/scratch/r1 and are not kept; `sym.py` needs the debug build described in its header.

## L8: warship_is_destroyed
| Test | Part 0 | Part 1 |
|---|---|---|
| One requested hit, First Battle | HP 2 to 1 | HP stays 2; the routine returns "destroyed" |
| Player missiles from below, six presses each | 3 hits arrived, HP fell and the picture changed | at least 4 hits arrived, HP stays 2 |
| Repeated requested hits | last picture after 6 hits, then the counter falls 6 to 0 on hits 7-12; section ends | no change |

Tropic gives the same result, with 15 hits on part 0.

By the code, `warship_count_down` runs only after `warship_next_damage_stage` finds the last picture already shown. With the intended index, `warship_is_destroyed` would stop such hits first, so the counter could never fall. This second point is static; the ROM was not altered to test it.

## L3: final encounters
All five were defeated. Hit points were lowered for Ice, Crystal and Trench; on the warship only the hits were requested. The victory script, points, `section_done`, interlevel screens and the start of the next level ran without further help than Start.

The first version of the arenas moved only the restart pointer. That left the first section's map loaded, so all its results were discarded and repeated. The finals of the disassembly pass do have the right map bank.

## Sabotage
- First and last room: six bombs each defused by standing still, exits opened by walking into them. After the last one `section_done` became 1 by itself and the ending dialogue started.
- Edited: the man's position, fuse, health, the invulnerability bit, his standing frame between bombs in the last room. Rooms 2-4 were skipped.
- A defused bomb leaves the man in the defusing pose; the next bomb does not start until he has moved.

## Level select
At the branch 9:A0C1 the zero flag is set, as the code predicts. With the program counter moved to 9:A0D4 the menu works with A and Start, and each of the seven entries starts its level.

## L6: spawn_object
With all slots taken, a metatile object replaced slot 2; with the flag set on slots 2-4 it replaced slot 5, a live warship part. With the flag on all slots it replaced slot 8, a warship part whose own spawn action had just overwritten its flags. A type without flag bit 0 replaced nothing.

## L7: radar
- $03AC-$03B7 are written about once per 2.6 passes, also when slots 15-17 are free.
- The record of a hit waits in this area until the shot's script reads it one update later. If the radar runs in between, the value changes.
- With the radar counter forced, 2 of 12 missiles were affected: one asked for state 4 instead of 5, one hit was lost. With the counter left alone, 1 of 9 was lost as well (`radar-overwrite.json`, shot 2). Shot 9 there is also marked overwritten, but with the same value $01; that is probably a second contact record, not the radar. The natural rate should be near one in ten (one update in four, 7 slots of 18); that is an estimate, not a measurement.

## L2/L5: cheat bits
Bit 2: speed 256 drops to 0 within 4 frames, against about 28 frames. Bit 5: 15 points become 30.

## Smaller claims
- `enemy_man_state_5`: walks right, then left, then stays at x=224 and shoots until the end of the run (1400 frames).
- `dock_gate_state_0`: no enemy submarine in 400 frames with an intact gate. The script has no spawn command, which settles it.
- `build_metasprite`: confirmed. With two columns hidden at the left edge, column 2's tile is drawn in column 3's place.

## L4: remaining byte runs
E:935B-936F belongs to object type 15: two frame pointers and two sprite frames. Its pointer is in the frame table at F:F417, the record lengths fit exactly, and the sprite code reads it. F:E8D2, 2:DBBF and 9:B5A0 have no reader in the search. The 12 bytes at 9:B5A0 (`metasprite_steps_unref`) repeat constants that `build_metasprite` sets directly; lead L5 wrongly placed the warship spawn table there, which is at 9:B971.

## L1: unreferenced routines
`s01_refs.py` looked for address words, address-1 words, operands, immediate pairs and branches. The PRG has 12 indirect jumps, all fed from known tables, and no push-return jumps. No live reference was found. The word matches left are in map, graphics or foreign-bank data.

## Not tested
- Effect of the lost hits on the fortresses' weak spots.
- Natural play through any of these points.
- `irq_surface_split`, palette command $9F, `next_sfx`/`next_music`: static reading is enough or no useful experiment was found.
