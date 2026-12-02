# Round 4 disassembly handoff

- Input pass-004 -> output checkpoint **pass-005** (byte-identical, map sha256 aac23449...). map.validate ok; maps/current.json = maps/pass-005.json.
- ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
- Leads: L026 verified, L027 verified (leads.json, investigation.md "Round 4 disassembly"). No open leads.

## Changed regions (commentary targets)
| id | phys | CPU (bank) | kind | label | note |
|---|---|---|---|---|---|
| 1514 | $374E7-$3755A (116 B) | $B4D7-$B54A (27) | Data | ShopTables | trimmed from 320 B; ShopFirstItem $B4D7, ShopItemList $B4DD, ItemPrice $B500, ItemHandlerTable $B519 (25 words) |
| 1569 | $3755B-$37626 (204 B) | $B54B-$B616 (27) | Code Static 0.9 | ShopItemHandlers | NEW; 18 item-purchase handlers (entries listed in evidence); $B5E7 dead RTS; AddMoneyCapped-like $B605; counters $0433/$0435/$0436 cap 99, flags $042F-$0432, $041E, $67; artificial-only execution |
| 1539 | $3B98D-$3BA0C (128 B) | $B97D-$B9FC (29) | Data | SpritePictureTable | trimmed from 261 B; 8x8 (tile,attr) pairs, 48 non-empty |
| 1570 | $3BA0D-$3BA91 (133 B) | $B9FD-$BA81 (29) | Code Static 0.8 | DrawSpritePicture | NEW; draws table as OAM sprites at $63/$64-$18 via $04B2; no caller known |

Labels are provisional (map label field); commentary should add per-handler labels inside 1569 and refine 1514 sub-table labels.
Gameplay: none run. Toolkit: no new toolkit issues found. Scratch: nothing new written (scratch/ 1.2 MB unchanged).
