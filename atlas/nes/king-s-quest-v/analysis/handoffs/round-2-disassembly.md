# Round 2 disassembly handoff

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Checkpoint: pass-003, byte-identical. Region list with labels: `analysis/disassembly/r2/applied-regions.json` ([physical offset, length, label]); reasons are in each region's evidence field in `maps/current.json`.

## Changed physical ranges (end exclusive)
| Range | Now |
|---|---|
| 0x08E00-0x09F4F | save signature, item, opcode, response, score, window, password and actor tables |
| 0x09F4F-0x122B3 | 93 rooms: headers, cells, responses, handlers, scripts, actors, tiles, tables |
| 0x12310-0x1AF6E | MessageTree, Messages |
| 0x1B010-0x1B5D1 | pack 0 and PictureTree |
| 0x2199A-0x22793 | two packs, split at 0x222F1 |
| 0x2E010-0x37854 | 14 sprite sets, 4 overrun copies |
| 0x3800C, 0x3C00C, 0x3FFCC (4 each) | the 12 former unknown bytes |
| 0x386CB-0x3B315 | 32 songs, song tables, unused bytes |
| 0x3C9F2-0x3CA6E | StartupPalette, SpriteSetTable, unresolved tail |

Evidence text only: VmBytecode, the other GfxPack_* regions, DeltaWaveform_FD71. No code span changed. 41 code regions in banks 28-30 went from Static to Observed, so their source headers need updating.

## Commentary corrections
- Song $19: the count of 9 is harmless, because the song loops in row 7. Do not describe it as an active bug.
- 0x386CB: these two bytes are song 0's long rest, not unknown.
- Actor definitions: byte 1 may differ from FF, and bytes 2-3 are then a bytecode address. Some end with a direction table.
- The corrections in round-1-redirect.md still apply, except the song $19 point and "Trailers are segment headers": the third one is only partly supported.

## Keep these labels cautious
UnresolvedBytes_1226C, UnresolvedBytes_3B098, UnresolvedRecords_3CA1E, UnresolvedFF_3CA4E, UnusedMusicBytes_*, SegmentHeaderForm_3FFBC, ScriptForm_0F9ED, Actor_0E811, Actor_0FAB4, DeltaWaveform_FD71.

Label numbers are PRG offsets; add 0x10 for physical.
