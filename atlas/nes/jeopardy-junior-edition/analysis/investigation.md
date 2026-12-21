# Investigation ledger

## Round 1, disassembly (pass-001)
Method: recursive static traversal (`analysis/tools/tracer.py`), then data extents derived from each consumer, then gameplay to cross-check.

| Area | Evidence | Outcome |
|---|---|---|
| Bank switching | FarCall $FF80 (A bank, X entry, Y return bank) and CallQuestionLoader $FFE0, same bytes in every bank | all constant call sites resolved; $FFE0 bank comes from the 32-entry table $FCF0 |
| Indirect jumps | $8000 ($0007), $A469 ($0007), $9381 ($0005), 3:$83B5 ($0040) | tables $886C/$888E (17 each), $A46C (16), 3:$83B8 (18) each end exactly at the next structure; frame handlers come from SetFrameHandler or immediate stores at $A662/$B8E7 |
| Question data | `qdecode.py` copies the loaders | 32 sets decode to 13 categories, 61 clues, 61 responses, 61 prefixes; streams are contiguous with no gap |
| Music | `music.py` uses the driver's command grammar | 11 songs and 17 effects cover $863F-$8D2B without gaps |
| Character tiles and poses | consumers $E111, $C946, $FE01 | lengths are whole tiles; 77 pose records parse contiguously |
| Strings | `DrawString` family grammar | each block parses to the next boundary |
| Coverage check | 2,174 opcodes natural, 1,185 in patched runs (sampled frames) | no fetched opcode lies outside the traced code |

## Weakly supported points (classification stands, role detail is limited)
- No caller found for: 0:$832C, $907C, $907D, $9281, $A4D4, $B0F1, $B932, 1:$8085, 3:$8368, and the Delay copies in banks 1-3. They are coherent fragments between verified code, confidence 0.9. Not called dead.
- The lone RTS at 0:$907C rests only on its position between two routines.
- Pose record $C24D is not referenced by any pointer; one pose pointer holds $C37A (the code after the records).
- Tile list 4 asks for three tiles beyond $9B7E, so it copies code bytes as tiles. The boundary comes from the code.
- 1:$FA84, the tenth byte of StripCenterOffsets, is never indexed.
- Screen names of tile blocks (ScreenTiles1/2, TitleTiles) describe the lists that load them, not inspected artwork.

## Open questions for commentary
- The exact meaning of $AE (which half of the set is used) and of $A4/$A6 in wagers is inferred from use.
- Some labels were chosen from a quick reading; check them against the code during commentary.

## Round 1, redirect (pass-001, map not changed)
Scripts and logs: `analysis/redirect/round-1/`. `minicpu.py` runs ROM routines that use only RAM, without hardware or NMI.

| Question | Method | Result |
|---|---|---|
| Conflicts between Code and Data | `static_audit.py`: every Code region decoded, every branch, jump and absolute operand checked | no jump into data or into the middle of an instruction; five apparent falls into data are branches that are always taken; nine operands point into code, eight are table bases used with an index that skips the code, the ninth is the pose table at 0:$A4F4; no operand points into padding |
| Second half of `CheckResponse` | all 1,952 responses in `minicpu`; two patched clues with opcode coverage | never passes $C455. Every alternative of every response is accepted alone (229 + 45 further alternatives, 1,952 first ones); empty text never is |
| RAM compares in the category titles | all 416 names in `minicpu`; two patched boards | $7E is $51 during play (copied by `NewGame` from `CharacterTileBases+3`), which is the letter Q, so Q is not counted. $3E is the high byte of the music pointer ($86, $8A seen) |
| Computer wager | every score $10-$30,000 in `minicpu`; one patched final | $1100 gives $580. Odd digits give wrong amounts, always readable and never above the score |
| Ticker bytes | natural title frames | $B6 is "!", $B7 is a P in a circle |
| Podium edge, `CharacterChanged` | natural setup frames | floor stripes left of the first podium; the flag lasts one frame and causes one redraw |
| Entries without a caller | `callerless.py`: operands, pointer words (address and address - 1), far-call offsets, all indirect jumps and stack pushes | no reference found for any of them; the word matches lie in question streams, pictures or instruction bytes |
| Character poses | reachable pose numbers per character from `AnimTable` | the slots that point to `ReturnWrong` (character 6, poses 9 and 10) are never selected by the reaction routines; records $BE15, $C1C3 and $C24D are never selected either |

## Round 2, disassembly (pass-002)
Each lead was checked again from the ROM bytes; the checks are assertions in `analysis/tools/apply_round2.py`.

| Lead | Decisive check | Outcome |
|---|---|---|
| R1-L01 | $A4EC masks the index to 0-3, $A4EF is the only reference to $A4F4, the four values are nonzero so $A4F2 always branches | Data |
| R1-L02 | `DrawGlobeArc` needs the $80 at $FA7B to end the last row; 148 bytes give 24 rows whose groups start at the offsets in $F9E2. $FAAA uses lengths 1-8 | boundary moved. This replaces the round 1 note on "the tenth byte of StripCenterOffsets" |
| R1-L03 to L05 | no operand reaches the first address, the instruction before it is unconditional, branches or jumps reach the second | three splits; Observed only for $9082 |
| R1-L06 | names unique, none contains an address, all starts match the source; palette, attribute and tile list boundaries follow from the consumers' offsets, strings from their end marks | 145 names, 42 inner splits, 8 names rejected |
| R1-L07 | $0A is written only at $C43F (zero) in this routine before the compare at $C453; no helper is called in between; no outside reference enters $C457-$C4B5 | note, stays Code |

Comments corrected from the code: `WaitSprite0Split` (no wait for vertical blanking), `DrawTickerBackdrop` (row 28, not attributes), `DrawStarBorder` and `BorderTiles` (no attributes or colours), `DrawName` (low font), `CheckResponse`, `JudgeResponse`, `BuzzInFrame`, `PickRandomCharacter`, the slow animations and the empty vector 1:$801B. Padding evidence now names the actual neighbours.

Limits: names of sounds, songs and screens come from the commentary phase. They were compared with request numbers and loading code, not heard or seen again.

## Round 2, redirect (pass-002, map not changed)
Scripts and logs: `analysis/redirect/round-2/`. All static scripts are read-only.

| Question | Method | Result |
|---|---|---|
| Map labels vs source | `label_diff.py` | five "Unused..." region names differ; ready lead R2-L01 (rename only) |
| `BoardFrame` computer row | `computer_row.py` from a 1-player board, RAM patches $83=1, $97=0, $98=v (artificial) | v=0 or 4: one remaining amount down (skips gone squares, wraps), then A; v=1-3: first remaining amount. Comment confirmed; "one time in four" assumes evenly spread low bits of `RandomB` (not measured) |
| Non-code bytes used as code | `audit2.py`: 1,553 branch/JSR/JMP targets, 12 hardware vectors, 51 far calls (bank from `lda #`, entry from `ldx #`), 12 frame-handler installs (10 local pairs, 2 by hand: $962E -> $9655, $98A6 -> bank 3 $8003/$8009/$800C), the stream `CommandTable`, all indirect jumps | no target in Data/Text/Image/Padding, none mid-instruction; no Code region straddles its end; no RTS dispatch; the six falls into data are the always-taken branches known from round 1. Flags "IMM PAIR"/"WORD INTO" are false positives (PPU address X=high/Y=low, adc/eor immediates, byte+word records) |
| Text slices | `incbin_text.py`: 117 quoted `.incbin` comments decoded with the game's codes | all match except that byte $66 (credits, "(c)(P)") is the P-in-circle sign, which the code list in `game.asm` omits; seen in `analysis/frames/15-credits.png` |
| `review.json` locations | `review_locs.py`: 2,184 locations and 750 unit names | every location lies in its own region's source block; every unit line leads to its own label |
| Provenance | evidence fetch counts | all 51 Observed regions fully fetched in ordinary play; four Static regions are fully fetched only with RAM-patched runs (`RevealNextSquare`, `AnimTogglePoses`, `AnimFlip`, `CyclePromptPalette`); kept Static, consistent with the rule used so far |
| Padding | bytes and neighbours | 13 regions, 8,378 bytes, all $FF; each follows an RTS or RTI; no operand or vector reaches them |

## Round 3, disassembly (pass-003)
| Lead | Decisive check | Outcome |
|---|---|---|
| R2-L01 | `apply_round3.py` asserted id, offset, length, kind and old label of regions 64, 170, 657, 287, 329 in pass-002 and that each new name is absent from the map; saved state compared with the intended map | verified and applied: `LoneReturn`, `JumpToShowClue`, `TxtMustWagerFromBoard`, `VecReturnOnly`, `ReturnOnly`. Structural evidence and reachability status unchanged (Static; no reference found, reachability unknown) |

Exported map differs from pass-002 only in these five labels; pass-003 verifies byte-identical.

## Round 3, redirect (pass-003, map not changed)
Script and log: `analysis/redirect/round-3/diff_check.py`, `diff_check.log` (read-only).

| Question | Method | Result |
|---|---|---|
| Map vs source labels | `label_diff.py` | 13 rows, all unlabeled padding (map None, no source label): agree |
| pass-003 vs pass-002 | region-by-region compare; `current.json` and `state.json` regions vs pass-003 | only labels of regions 64, 170, 287, 329, 657; current and state equal pass-003 |
| Commentary round 3 vs round 2 | diff of `source/`, `review.json` (line numbers masked) | `bank0.asm` `@ChooseAmount` wording, `game.asm` $66 note, five labels in `mapping.json`; `game.o` (build intermediate) differs in size, `image.nes` equals the ROM; review regions differ only in line numbers and the five phase1 labels |
| Round 2 rejection review | re-read each row against unchanged ROM bytes, kinds, bounds and evidence | premises unchanged; see the handoff for the one row reconsidered (`LoneReturn`) |
| Scenarios | `analysis/scenarios.json` statuses | 18 visited; none attempted or deferred |
