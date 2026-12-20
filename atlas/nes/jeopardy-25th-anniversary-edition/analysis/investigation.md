# Investigation ledger

Every byte now has a structural role. The questions below concern use and meaning, not boundaries. Reusable checks are in `analysis/tools/`.

## Methods and results (round 1)
| Area | Evidence | Result |
|---|---|---|
| Code (all banks) | `explore.py`: descent from vectors, far calls ($FF80), dispatch tables and frame handlers; `roots.py` records each extra root | No unresolved far call. All 3341 traced instruction starts fall on static instruction starts |
| Clue text | `clues.py` decodes the Huffman streams (tree at bank 1 $9D5A) | 29 topics (8, 11, 10 in banks 1-3), each with 13 category names, 61 clues, 61 responses, and consumed to the last byte. Four RAM snapshots from topics in banks 1 and 2 matched the static decode |
| Sound | `sound.py` parses the bank 3 streams | 17 effects and 12 four-channel songs end in a stop or loop |
| Screens, faces, tables | Reader instructions noted in each region comment; records parsed to their ends | Inventory in `data.py`; `fit.py` finds no gap or overlap with code |
| Padding | Byte inspection | $FF to bank tails, short $00 fills; no reader known |

`build_map.py --rebuild` regenerates the map but discards later edits. Do not use it after commentary starts.

## Open questions
- **Q1** `TextLessThanFive` (bank 0 $B24B): complete text records, no pointer found. Similar rule text at $A9B6 does have a pointer. Possibly left over; not proven unused.
- **Q2** `UnreadBytes_83A3` (9 bytes) and `UnreadByte_BC97` (1 byte): fallback Data at confidence 0.6, because no reader was found. They sit directly after tables with known readers.
- **Q3** Code with no caller found: bank 0 $837B, $90EB, $90EC, $928D, $A4E0, $B0F9, $B978, and the bank 1 jump-table entries $801B and $8039. They decode cleanly and join known code. Not claimed dead.
- **Q4** `FaceFrameUnlisted` (bank 0 $C22B) fits the frame format but is absent from the pointer lists. Character 6's later list entries point at $C358, which is code after the last record; whether those expressions can be selected is unknown.
- **Q5** Bank 2 instructions were never fetched under trace, and bank 3 topic unpacking was not compared with RAM. Both use the routine verified in bank 1.

## Failed attempts
- Computer contestants sometimes buzz first, which ended the human second-round script. Use the saved `r2cpu` snapshot instead.
- For a player 2 buzz, A on pad 2 does nothing; use a D-pad direction.

## Replay notes
Routes in `scenarios.json` are condensed: short trace windows and screenshots are folded into waits, so timing can differ by a few frames. S1 and S11 are exact. Token syntax is in the docstring of `analysis/tools/play.py`. Snapshots named in routes but not kept in `analysis/snapshots/` must be recreated from the preceding step.

## Outcomes of round 1 redirect
Details: [report](redirect/round-1/report.md). The original questions above are kept unchanged.
- **Q1** closed: the low-score wager screen prints $A9B6. No pointer or chained read reaches $B24B.
- **Q2** closed: $83A3 repeats the 3 x 3 colour rotation beside it. $BC97 is unexplained and is not the end of the tile range ($B7).
- **Q3** closed: all dispatch sites and tables were listed, and none selects these routines. They stay Code; unused is likely but not proven.
- **Q4** closed: $C22B is portrait 5's missing expression 2. Portrait 6 never uses expressions 9 or 10.
- **Q5** verified: bank 2 and bank 3 topics match RAM, in natural play (2 clues, 6 names) and with patched topics (21 of 21).
- **Final wager overrun** verified: $A4 and $A5 become $80 after player 3, with no effect.
- No misclassified byte was found. 433 label or comment proposals and 16 commentary corrections are in `redirect/round-1/proposals.json`.

## Round 2 disassembly
- L6 applied; [review record](round-2-label-review.json). No question reopened.
- Correction to the round 1 redirect note on `FormatScore`: every negative score reads past `BinaryToBcd`, not only scores of -10,000 or lower. The bytes read have a low digit of 0, so smaller negative scores still look right.
