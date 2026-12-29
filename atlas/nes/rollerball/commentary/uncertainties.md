# Commentary uncertainties

## Data by authorized fallback, not proven
6:A931 ($CA), its copy 5:A931, and 7:F0BD ($60). The map calls them Data because the user allowed that for these three bytes only. No evidence shows that they are data, and their meaning is unknown. A stray DEX and RTS, left over from older code, is the more likely reading, but no caller, branch, pointer or reader was found. The source shows them as plain bytes with a comment and no label. A caller, a reader or build information would reopen the question.

## Routines without a known caller
0:8944, 2:84BA, 4:8D20, 6:A54A, 6:A56A, 6:A7BF, 7:C36D, 7:C379, 7:D6E1, 7:DE83, 7:E55A. They are named by what they do. No caller was found, but that does not prove they are dead.

## Data without a known reader
- 0:8E0B, 0:8E20, 0:8E25, 4:806F, 6:A85E, 6:B256, 7:E7D5.
- Sound headers 6:8168, 817A, 8192 and 8198 have no entry in the effect table. Effects $0D, $13, $19, $1A, $1F, $20, $22 and $26 are not requested by any classified code. $19 and $1A share their headers with used effects, so only the other six have sound data that never plays.
- Several song streams have commands after a jump that nothing reaches. Some look like older versions of a song start or of a melody (named Unused... in bank 6).
- The number byte in the mascot animation list (4:8EC4) is not read. Two credit texts carry an unused copy of a heading.
- PRG bank 5 is a copy of bank 6. Every bank switch in the classified code was checked and none selects it. Its reset stub could run only on a board that powers on with the bank at $C000. Why it exists is unknown.
- Messages $0F-$12 (score lines with zeros) are in the message table, but no code found shows them.

## Variables
- $057F (default sound length) is never written. No effect or song uses duration $1F, so it has no effect. $0580/$0581, $06A9 and $9A are written but never read. $074F/$0750 are only cleared.

## Behavior that looks unintended
The comments describe what the code does. That it was a mistake is my reading.
- 4:8235: the right meter loads a low byte where the left one adds it, so the right bar can be slightly short.
- 4:924D clears the left repair timer twice and never the right one. The first second of the next left repair then lasts 256 frames, and the right one starts from its old value.
- 0:87BE, 1:8735, 2:8507, 3:851C and 4:871B: the two limits for the random sideways push are swapped, so a sum above 255 becomes -255 and a sum below -256 becomes 255. A second flaw matters more: a push of size 0 with a minus sign is -256. A ball with a positive sideways speed then turns around at any speed, and one with a negative speed gets 255. By the random bits this is 1 hit in 8 in bank 0 and 1 in 16 in the others. A sum of exactly -256 has a low byte of 0 and later counts as no speed. Measured at run time on all five tables with a set-up ball, and also seen in ordinary Match Play (analysis/redirect/r2).
- 4:A6B3 and 4:AA93, row 3, columns 4-7 and 24-27: digit tiles read as conditional tiles with a record number that does not exist. A ball there crashes the game. That was seen only with a patched ball position. The center must reach Y 35 or less at X 28-67 or 188-227. The highest free position is Y 40, and the test runs got to Y 37. A backward search with speeds found no path from a free position. That is strong evidence that normal play cannot reach it, not a proof.
- 7:E3E2: effects $14, $15 and $1E use notes outside the period table and take their periods from code bytes at 7:E462-E4DD.
- 1:836D and 1:8376: the second column limit is below the first, so that entry never matches.
- 3:8146: one lane band is empty, so the left bottom lanes only count in row $9D.
- 3:85BC: the right slingshot lacks the 10-point award of the left. The shared kick adds 1000 points to both.
- 1:8768 damps the sideways speed only when the kick saturates.
- 3:83E4 arms the kickback after a visit without a kick. The purpose is unclear.
- 3:862F: the third drop target always writes the 1800-frame timer, so it also ends a saver post that was up for the whole ball.
- 7:C44B: the level test of the ball collision compares zero with nonzero, but the slot screen stores $FF, $40 or $41. Balls on the ramp and below it therefore still collide. This follows from the code. It was not watched in play.
- 7:E97B: a pitch bend for a missing voice leaves its value byte to be read as the next command. No sound was checked for this case.
- 7:E52B leaves the effect channel mask at $FF until the next UpdateSound.
- 4:800C: the fade-out entry of the header points at itself.

## Names that rest on limited evidence
- Sound phrases, sections, tones and drum patterns are numbered by structure. They were read as notes but never listened to, so names such as Lead or Fade are structural.
- Mascot moods come from the drawn sprites and the score ratios that select them.
- The menu screen picture holds a second, scrambled copyright line in the rows below the score board. It may be leftover text or tiles meant for another font bank.
