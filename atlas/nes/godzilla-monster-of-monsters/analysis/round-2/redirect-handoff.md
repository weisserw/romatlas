# Round 2 redirect handoff

Input and output checkpoint: pass-002 (map, commentary and ROM unchanged; 262160/262160 classified, 0 unknown). Attempt directory: analysis/redirect/r2-a (scripts, logs, captures). Rejection review: analysis/round-2/rejection-review.md.

## 1. Runtime checks
"Patched" means RAM or registers were written; each script's docstring lists the writes.

| Claim | Evidence | Result |
|---|---|---|
| Object $34 and its bombs hurt enemies, not the player | natural (level $08) and patched | Partly wrong, see corrections 1 and 2 |
| A volley has up to eight shots, one per frame | patched duel start, then untouched play of the computer | Confirmed for Gigan, Mechagodzilla, Moguera, Baragon. Hedorah: one ball per request, confirmed |
| $9E jumps only if the sound replaced itself while playing | patched request of sound $3F | Confirmed. Taken at 48 and 52 frames after the first request; not from silence or at 60. At 4 frames the restart is refused |
| Level bonus before a duel is a code byte | patched scene queue | Confirmed: index 16, 32 points. Other cases 6, 12, 24 |
| Enemy step onto a special stage costs a code byte | patched board | Confirmed: cost index 255, moves 5 to 0 |
| Only Select closes the password screen | natural | Confirmed: A, B, Start and Up do nothing |
| Level tally | patched duel | Confirmed as a level-up display: ten steps of eight frames, 1000 points each. It does not count defeated enemies |

Two odd values in the logs come from the test setup: holding life at 255 overflows with the bonus of 32, which kills the player and takes the level back. With a legal life value the level stays.

## 2. 3:BBFD-BC04
A split is supported: lead R2-L1. FF 85 A5 repeats live bank 2 at the same address (2:BBFC LDA #$FF, 2:BBFE STA $A5). It stops at $BC00, a 128-byte boundary, just as 5:A472-A47F stops at $A480. The five $0A at BC00-BC04 stay Data; they may be the end of an older, longer life table, which is not proven.

## 3. Data gaps with direct references
251 gaps, 69739 bytes, all listed with their labelled blocks (datalist.py).

| Part | Blocks | Bytes | Check |
|---|---|---|---|
| Walked with the consumer's rules (extents.py) | 310 | 37943 | all but 64 bytes reached; every stream ends where the next block begins |
| Envelopes, duel lists, staff roll, retreat names (extents2.py) | 5 | 1197 | all but 20 bytes reached |
| Sound records | 1 | 12542 | round 1 walk |
| Stale tails | 86 | 8129 | round 1 alignment |
| Residue, padding, vectors | 21 | 1138 | see rejection review |
| Reset stubs (3 or 8 bytes) and 5:A472, shown as code in the source | 6 | 48 | mapped separately |
| Other index tables and texts | 542 | 8742 | sizes and neighbours read in the list; consumer bounds not re-derived one by one |

No embedded code and no unaccounted tail was found except 3:BBFD. The unreached bytes: 34 in sprite definitions, 16 repeated entries in RockCoreStageAttributesOrder, 7 in BoardScrollLimits (only its first byte is touched, by two message numbers), 5 zeros at 6:AC09, 2 zeros at the end of the epilogue, 18 bytes of sound 0 behind the envelopes, 2 zeros at 7:EDE4.

## 4. Progression
- Planets 1, 2, 4 and 5 lead to the next planet (patched start, pad input). With round 1 all eight are covered.
- The ending was run to its last screen: epilogue, CAST with the monster pages, closing text, THE END, then a permanent wait at 6:B9A7 (patched entry).
- The 34 level indices without a run so far all start, draw and scroll (patched start). With round 1 all 40 have been shown; only level $08 was played to its end.
- The other built-in passwords were typed with the pad (natural): MAR, SAT, URA, PLU, NEP and X STAR open planets 1, 3, 4, 5, 6 and 7; START returns to the title; START T0 END runs the ending; S0UND opens the sound test.

## Corrections for commentary
1. bank1 9C60. Replace "It is removed on contact. The player is never in the target list, so it cannot hurt him." Say: it never strikes the player directly, but shot-like targets charge the player one life point whoever hits them. Shape $06 (bullets, droppers, sweepers, carriers, gunships) and shape $09 (straight shots, beam charge) do this; $09 also pushes him back. Shapes $09 and $0C do not remove the bomb. Seen: a bomb on a dropper far from the player cost him one point. The note on items is right: a bomb collected a life item for the player.
2. bank1 9867 and 98BA. "Drops five bombs and a life item at fixed columns" holds only while the screen stands still. The column test accepts two neighbouring columns; while the level scrolls the object moves one pixel per frame, so most columns give two objects. In level $08: pairs at columns 31, 53 (two life items), 79 and 127.
3. bank3 BB3D, after R2-L1: the table is exactly 192 bytes. Describe BBFD-BBFF as a stale piece of bank 2, BC00-BC04 as five bytes of unproven origin.
4. bank3 B0F7: messages 34 and 35 have no text; their pointers name 3:B47B, the first byte of BoardScrollLimits, which ends a message at once. No located code requests them by these numbers.
5. bank3 8019: sprite numbers $E7-$EF point at 3:918F, inside an attribute list. They are not usable definitions; no located code stores one of these numbers as a constant.
6. commentary/uncertainties.md: type $34 was watched in a natural run; the volley was counted; 3:BBFD is explained except for the five $0A. The first two entries can leave the list after corrections 1 and 2.

## Why a further round, and why to stop after it
One short disassembly and commentary pass is justified: R2-L1 (two bytes change kind, one table gets its true end) and six comment changes, two of them wrong statements. No ready lead is left after that. The remaining questions (origin of the residue and of the five $0A, intent of unreachable branches) cannot be answered from this ROM.

Not checked: a whole planet or the ending from power-on by play only; natural occurrence of the patched cases above, apart from the helper and the password screen; behaviour comments outside the seven claims.

Toolkit: no new issues. analysis/scratch was left as it is (about 59 MB, disposable; cleanup not authorized).
