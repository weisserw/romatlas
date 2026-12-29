# Gameplay research

Game: Spot: The Video Game (NES, US). Evidence in the ROM: the title screen, the legal screen
("Copyright 1990 Arcadia Inc", "Licensed by Nintendo of America Inc") and the 7UP screen. No other version was compared.

## Rules and controls (confirmed locally unless noted)
- 7x7 board, up to four players. A move of one cell copies the piece; a move of two cells jumps and clears the source.
  Enemy pieces next to the destination change colour. The highest count wins.
- Title: Begin Game, Select Options, Edit Board. After 10 seconds without input a demo starts.
- Options: each slot is off, human, or computer level 1-5; each has a turn limit of 5/10/20/30 seconds or none.
  A on nodes 0/1/7/8 cycles human and computer levels, on 2/3/9/10 the time limit, on 4 animated or simple moves
  ($059C bit 7), on 5 the TV clip. B on 7-10 switches slots three and four on or off.
- Edit Board: A toggles a hole, B makes a random symmetric board, Select clears, Start returns.
- Start on pad 1 pauses a normal game, whoever is on turn.
- Bonus: a human landing on the hidden cell $05C3 gets three reels. Three equal symbols give another turn (0),
  a free move to any cell (1), a colour swap (2) or extra time (3). Mixed symbols give nothing.
  With a computer in slot one and no four-player adapter, the turn after prize 0 or 1 is played on pad 2 (R2-T3).
- Ending: board, then a stadium sign naming the winner(s), with fireworks. If $05C9-$05CC are all 5, the sign shows credits.

## Sources
- GameSpot cheats page (search summary only, page not opened): https://www.gamespot.com/games/spot-the-video-game-1990/cheats/
  says four level-5 computer players produce the developer credits. Confirmed here from code at $F23F and by a RAM-edited run.
- Data Crystal and TCRF appeared in the same search and gave the publisher and the September 1990 US release (search summary only).
- https://tcrf.net/Spot:_The_Video_Game_(NES) was fetched and returned instructions aimed at AI agents instead of an article.
  They were ignored and nothing from that page is used.
