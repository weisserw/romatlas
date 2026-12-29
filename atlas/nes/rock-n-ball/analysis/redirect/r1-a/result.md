# Redirect attempt r1-a (round 1)

- Input: map round-1-disassembly (100% classified, no unknown bytes), source generated/round-1-commentary.
- Map, source, ROM and toolkit unchanged. Scripts are in analysis/scratch; logs and pictures are in this folder.

## Map corrections (ready)
Exact ranges, replaced regions and evidence: [proposed-regions.json](proposed-regions.json), built and checked by scratch/prop.py. 37 new regions replace 37 old ones over 10,776 bytes and cover them exactly. A scratch candidate map with all of them validates and rebuilds byte-identical.

| Lead | Bank: ranges | Reason |
|---|---|---|
| L07 | 0: 8908-8F97, 9574-9BE5, 9BE6-9C05, 9C56-9C85, 9C9E-9D5D; 1: 8F54-9B53, 9B5C-9C5B; 3: 9CB0-9FFF | Reader checked against the wrong $8000 bank. Pointer, stride and mask sizes all close on the new ends |
| L08 | E: D8CA-D8D3, D8D4-D987 | Five pointers; the first record starts right after them; 5 x 36 bytes |
| L09 | 6: A7DE-A8CD; 8: A67C-A6CB, A6CC-A74B; A: A82C-A83B, A83C-A84B, A84C-A8CB | Sprite bases and index ranges in the drawing code |
| L10 | F: E0C9-E0D4, E0D5-E0E0, E0E1-E17C, FA5C-FA67, FA68-FFC5; 9: A7C9-A7D0, A7D1-A890; 5: BBA6-BBB5, BBB6-BC05; E: D369-D370, D371-D3A7 | Pointers apart from what they point to; all lists parse to their terminators with no gaps |
| L11 | F: F4E6-F4F9, F4FA-F50D, F50E-F521, FA32-FA33, FA34-FA35; E: CCC6-CCD0, CCD1-CCE0; 5: B226-B227, B228-B231 | Used part apart from the unread tail |
| L12 | E: D988-DA33 | 43 palette rows; the split came from ADC #$18 |
| L13 | labels only | See leads.json |

F4FA and F50E hold the width and height of each goalie pose: they equal the bounding boxes of all 40 pictures (scratch/r5.py). No reader was found.

The instruction across E:DFFF is already one region of two bytes (offset 122895). No change.

## Questions answered
1. **L04:** confirmed. In natural Bomber and Attack play, PPU $0800-$0FFF holds CHR 0E/0F. Thunder, Soccer and Hockey have 3A, pinball 16, nine ball 2C, as in the table at E:D637. The entry for the bonus room (00) is never used: that mode does not call the launcher code and keeps 3A.
2. **Recolour items:** they hide the flippers. The new palette row uses only the table's background colour ($38 in Bomber, $26 in pinball). With the random state held equal, 240 frames of Bomber differed only in palette, timer, flash and random bytes. Without that control the runs diverge, because the frame-wait loop feeds the random state.
3. **Bonus room:** 1,000 then 3,000, seen for three enemies.
4. **cpu_control:** 0, 1 and 2 are 1P, 2P and WATCH, as read from the source.
5. **Enemy flight:** the scripts use directions 0-11, not 0-7. The wave with index 1 (script at C:AAB9) uses 8-11 in steps 31, 33, 34 and 36. Measured velocities for 8-10 match the last words of the two tables; step 36 was not reached.
6. **Attack timers:** 0 and 1 are 30-count locks on the standup targets. Timers 2 and 3 cannot start: their only writers belong to item surfaces FE and F9, which Attack's tile table does not contain.
7. **Ball state 3 (BALL_HELD):** every store to $B8 was listed; none writes 3 and nothing increments it.
8. **Unreferenced code (L03):** following all vectors, jump tables, dispatch tables and tile handlers reaches everything except the routines already labelled unused, the RTS at B:A00C and one-byte NOPs before some tile handlers. Natural entry remains unproven, not excluded.

No data region was found to be code, and no code region to be data.

## Gameplay
G18-G25 in [scenarios.json](../../scenarios.json): natural 1P Bomber win, 5-set 2P match, 7-set 2P hockey (two sets), 2P and 4P pinball, WATCH, and the keyword effects.

## Limits
- The bonus-room, hidden-flipper and MAX FLIPPER tests patched RAM.
- The 7-set match was stopped by its frame limit, so a win at four sets is a static reading.
- The first 1P match attempt stopped at one set each because the script pressed no button on the set result page.
