# Round 2 disassembly handoff

- Input `pass-001`, output `pass-002` (`maps/pass-002.json`, `generated/pass-002`). Map validates; rebuild is byte-identical.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

## What changed
- L6 is done: 433 proposals applied (425 as proposed, 8 with amended comments, 0 rejected). 211 labels and 242 comments differ from `pass-001`. Details: [review record](round-2-label-review.json).
- 21 code regions moved from Static to Observed. In 793, 951, 963, 1186, 1189 and 1200 the instructions were fetched only with patched RAM; the other 15 were fetched in normal play. 1373 and 1537 were fetched as the end of the NMI handler, not through the IRQ vector.
- Code regions: 114 Observed, 192 Static. Instructions fetched: 4352 of 8073, 3943 in normal play.
- Per-bank byte counts are the same as in [round 1](round-1-disassembly-handoff.md).

## For commentary (L7)
- **Region IDs, offsets, lengths, kinds and order are all unchanged** (774 regions, IDs 772-1545). Existing commentary can be carried across by ID or offset.
- `commentary/` was not touched. Its manifest and `phase1-state.json` still refer to the `pass-001` map.
- Map labels equal the source names except for three, which the source should adopt:

| Region | Source name | Map name |
|---|---|---|
| 784, bank 0 $837B | `DrawBorderAttributeRow` | `DrawBorderBottomRow` |
| 1022, bank 0 $BC97 | `UnreadTileBase` | `UnreadByteAfterTileBases` |
| 1087, bank 0 $C22B | `FaceLayoutUnlisted` | `Portrait5_Expression2Unlisted` |

- Region 1015 keeps `QuestionPrefixText` in the map; the source names its 16 records.
- Two source comments need correcting beyond the `source_corrections` list:
  - `FormatScore` ($B4E4): every negative score reads past `BinaryToBcd`. The digit read is 0, so the error shows only from -10,000 down.
  - `LoadBoardFont` (bank 1 $803F): it continues into `LoadSetupFont` (52 glyphs), not the normal text font.
- The source headers of the 21 regions above still say Static.

## Open
No ready disassembly lead remains. L7 is the only ready lead. No new toolkit issue.
