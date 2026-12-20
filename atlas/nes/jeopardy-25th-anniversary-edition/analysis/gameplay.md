# Gameplay research

## Identity
- Title: **Jeopardy! 25th Anniversary Edition** (NES, mapper 7/AxROM, 128 KiB PRG, CHR RAM). Title and legal text are read from this ROM's own screens (GameTek; developed by Rare; on-screen copyright 1990; "Licensed by Nintendo of America").
- Region: US release. No sign of a prototype or import: the licence text is present and the game is complete through its ending. No revision marking was found.
- US NES release year: **1990**. Month is uncertain: June 1990 ([VGCollect](https://www.vgcollect.com/item/5847), [VGTimes](https://vgtimes.com/games/jeopardy-25th-anniversary-edition/release-dates/)), or July 1 1990 ([Gamescrobbler](https://gamescrobbler.com/games/jeopardy-25th-anniversary-edition)). No publisher source was found. Also: [MobyGames](https://mobygames.com/game/26114/jeopardy-25th-anniversary-edition/specs/nes).
- Manual: an Internet Archive copy exists but was not read; the rules below come from this ROM.

## Controls (from code and local play)
- Title: Start. Options: Left/Right to choose, A to accept (players 1-3, skill 1-3, versus the computer).
- Board: D-pad moves between cells, A selects.
- Buzz: player 1 = D-pad on pad 1; player 2 = D-pad on pad 2; player 3 (three humans only) = A or B on pad 1 (code at bank 0 $9764-$9794). All three buzzes were run locally. In setup, contestant 2 enters a name with pad 2.
- Answer and name keyboard: D-pad moves, A picks; the arrow key deletes and END submits. Select/Start advance some text screens.

## Progression
Legal screen, title, options, name and contestant setup, Jeopardy round (30 cells, $100-$500, one Daily Double), Double Jeopardy ($200-$1000, two Daily Doubles), Final Jeopardy (rules, category, wager, clue), results, "IS THE WINNER", then automatic return to the legal screen. There is no separate credits sequence and no password.

## Useful RAM shortcuts (artificial; snapshot first)
- $05D6-$05F3: cells remaining. Clearing all but one ends the round after that clue.
- $9F/$A0: Daily Double cells. $03D2: round (0, 1, 2 final, 3 over). $05B4: humans minus one.
- $0534: unpacked accepted response; $05F4: typed answer; $1E-$26: three scores (3 bytes, base 100, signed).

Coordinator check: marketplace and catalogue listings also agree on GameTek, NES, 1990 ([PriceCharting](https://www.pricecharting.com/ru/game/nes/jeopardy-25th-anniversary) gives June 1990). The MobyGames page refused automated access. No publisher or Nintendo document was found, so only the year is used in the public description.
