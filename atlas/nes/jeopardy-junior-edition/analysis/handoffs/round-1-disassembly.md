# Handoff: round 1 disassembly

- Scope: whole ROM. Checkpoint pass-001, byte-identical, map valid. 131088 / 131088 bytes classified.
- Tools in `analysis/tools/`: `rpc.py`, `play.py` (gameplay), `cdis.py BANK START END` (code listing), `tracer.py`, `routines.py`, `qdecode.py dump`, `music.py`, `extents.py`, `annotate.py`. Do not run `annotate.py commit` after editing the map; it replaces every region.
- NES input needs `buttons: [...]` (TK-001). Tracing is slow; trace short windows.

## Structure
- Bank 0: main program, text, character art. Bank 1: title and board graphics, fonts, question sets 1-9. Bank 2: sets 10-23. Bank 3: sound driver and music, sets 24-32.
- The NMI (0:$92B2) uploads sprites and palette and jumps through $0005 to the current frame handler. SetFrameHandler $924E installs X/Y. EndFrame $9384 plays sound and idles.
- Frame handlers: $80BE credits, $8189 title, $8808 setup, $9BBF board, $9655 clue, $A374 buzz-in, $A5C1 judgement, $A66D after the winner, $AABE final text, $AEDD wager, $B18B no winnings, $B429 get ready, $B900 reveal response.

## RAM
| Address | Use |
|---|---|
| $01 | frame counter |
| $02/$03 | random bytes |
| $05/$06 | frame handler pointer |
| $07/$08 | far-call target, also PPU address scratch |
| $0B/$0C | string or data pointer |
| $0F-$12 | scratch; $0F is the question set pointer offset for loaders |
| $19-$1C | pads: held 1, new 1, held 2, new 2 |
| $1E-$26 | scores: 3 bytes x 3 contestants, base 100, high byte first |
| $2A-$3B | formatted scores |
| $3C / $3F | song / sound-effect number for the bank 3 vectors |
| $44-$63 | palette shadow |
| $68/$69, $6A/$6B, $6C/$6D | sprite object type, X, Y |
| $6E | setup phase, also start-delay flag |
| $70 | contestant being set up |
| $76 / $77 | typed length / answering contestant |
| $79 / $7A | seconds left / frames in the second |
| $83 | contestant choosing |
| $84 | screen exit counter |
| $85-$88 | judgement result ($85), contestant already tried |
| $8F/$90 | computer buzz delays |
| $93 | computer answers wrongly |
| $9A / $9B | computer is acting / skill x 4 |
| $9E | Final Jeopardy stage |
| $9F/$A0 | Daily Double squares (row x 6 + column) |
| $AA | PPUCTRL shadow |
| $AD | survives the RAM clear; startup mode |
| $AE | round selector for clue tables |
| $AF-$B1 | contestant slots 1-3 that are out or absent (inferred) |
| $0470 / $0506 | decoded clue / response |
| $0556 | WHO IS / WHAT IS number |
| $0587 | names, 6 x 3 |
| $0586 | human players - 1 |
| $05A2-$05A4 / $05A5 | characters / poses |
| $05A8-$05C5 | 30 board squares left |
| $05C6 | typed text |
| $05FF | wager digits |
| $0609 / $060E | warm-start signature / used question sets |
| $0672 | Huffman trees |
| $03C1 | question set 1-32 |
| $03C2 | round: 0, 1, 2 final, 3 over |
| $03C3 / $03C4 | category / row |
| $03C5 | load clue (1) or categories (0) |
| $03C6 | decoded categories |

## Unresolved or deferred
- Fragments without callers, and other weak points: see `analysis/investigation.md`.
- Two and three human players were not played.
- Labels have not had an editorial check.
