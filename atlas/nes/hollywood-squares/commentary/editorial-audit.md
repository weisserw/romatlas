# Final editorial audit

## Archive repair (after round 3)
- Reviewed: the 2014 changed text lines, the two new macros, the five quiz file headers and the signature line in game.asm. Every slice was compared with the text it replaced. No name, meaning or conclusion changed. Nothing else was reread.

## Round 3 (map checkpoint pass-004)

What was checked:
- Unchanged source: a diff against analysis/round-2/commentary/source/ showed one difference after the carry-over, the note at bank 7 $C24C. The edits below came later.
- The changed spot: region 1106, three bytes at $C24C-$C24E. They are data in the map only through the fallback the user authorized. The source and the review say that the meaning is unknown and that "jmp $5800" remains the likelier but unproven reading. The bytes have no label.
- Scans of all source files: no address-derived or generic names, no routine or data label without a comment, no statement left that the bytes are unclassified.

Read again against the instructions (a sample):
- Bank 5: the sound driver, its commands, the effect streams and the jump table ($B077-$B36C, $BEEC to the end).
- Bank 6: both screen builders ($8F5E-$911A).
- Bank 7, roughly half of the code: reset, name entry, button dispatch, square selection, question and answer flow, reveal, round and match results, key and car choice, computer player, NMI and frame chaining, the board and car frames, person and celebrity drawing, high score insertion and animation, text wrapping, name choice, question lookup, portrait upload, line counting, animation timers, score digits, random numbers and controllers.

Not read again: the rest of bank 7, graphics, maps and music data, and all quiz records. These rest on rounds 1 and 2.

Fixed in round 3 (no wrong comment was found; these were missing explanations and raw numbers):
- AnnounceCelebrity never marks its text for upload. The blink does it, three frames later because the frame counter is started at 101.
- DrawPersonSprites: the first sprite slot of each person.
- GameWon: why the tie-breaker has no line to flash.
- ClearGameState: why a continue clears only player 2's name.
- PrintAnswerCentred: why the last word adds one to the column.
- ChooseCelebrities: why names are compared in capitals. CarScrollStep and NameEntryInit: what A holds.
- Three raw numbers became expressions: the board clear size (twice) and a message position.

---

# Round 2 record (map checkpoint pass-003)

Kept as written. Its statement that $C24C is unclassified was true then and is replaced by the round 3 entry above.

Baseline: map checkpoint pass-003. Auditor: the round 2 commentary worker, who did not write the round 1 text.

## What was read
- In full: defs.inc, game.asm, bank5_sound_assets.asm, bank6_screens.asm, bank7_main.asm. Comments were checked against the instructions, tables and callers. Image data was not read as hex; the title "TM" tiles, the font's special tiles, the board's first sprite tiles and the key tiles were rendered from the ROM.
- Sampled: 39 of the 480 quiz records, from all five quiz banks: 000-008, 143-151, 217-223, 356-362 and 473-479. The notes matched the text. The other quiz records rest on the round 1 review.

## Defects found and fixed
- Wrong: the second byte of each HighScoreColourSteps pair is the palette of that row, not the next one.
- Wrong: SprSquareHighlight is a solid 16 by 16 block behind the X/O mark, not four corners.
- Wrong: the computer does not skip the centre one time in four; the centre only loses its priority.
- Wrong: GfxBoardSprites holds no cursor tiles. The cursor corners, solid block and sprite 0 marker are in the font.
- Wrong: score tiles are drawn on the contestants' desks, not a podium; sprite lists can share slots; the circling title reads normally only on the bottom edge; music starts on the next tempo step, not the next update.
- Wrong symbol: the lower score digits used the high byte of scoreTilesTop.
- Garbled: eleven phrase comments of song 1 read "Phrase of loop point of the same channel".
- Missing mechanism: A must be 0 for UploadTiles; blinkTimer 0 disables contestant animation; PrintAnswerCentred only accepts row 0 or 1; shared values (song number as flag); the key picture bytes are tile numbers plus 32; the slot byte of person sprite lists, including the blank sprite's $3F, is ignored.
- Newly explained: the last title map tile and the extra tile beside it form "TM"; the same letters follow SQUARES on the copyright screen. The redraw request after a pose change stores the wrong register.
- Raw numbers replaced by symbols: tie-breaker game, faces, car messages, flash modes, tick and tock effects, tile bases, sound bank writes, sprite page and others. One unused symbol removed. Four button tables now name their buttons.

## Accepted as is
- Bank 7 $C24C-$C24E stays unclassified with its note in the source (accepted review, R1-L1).
- Remaining plain numbers are mainly delays, screen positions, tile numbers, bit patterns and small counts.
- Attribute tables, palettes and short texts carry only a format or "Used by" comment.
- Open meanings are listed in uncertainties.md.
