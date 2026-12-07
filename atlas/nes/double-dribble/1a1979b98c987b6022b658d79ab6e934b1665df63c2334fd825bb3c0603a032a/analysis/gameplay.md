# Gameplay research

Game identified locally from the ROM trailer text at $FFE2 ("DOUBLE DRIBBLE") and the
title screen ("(C) KONAMI 1987", "Licensed by Nintendo of America"): Double Dribble,
NES/NTSC (US), mapper 2 (UxROM), 128 KiB PRG, CHR-RAM.

No web research was performed in round 1 (not needed for the easy-gain pass). Everything
below is local observation on this ROM unless marked otherwise.

## Controls / flow (locally confirmed, round 1)

- Toolkit note: NES `emulator.input` needs `{"buttons":[...],"port":N}` (see
  analysis/toolkit-issues.md TK-001).
- Title: Select toggles 1P / VERSUS, Start begins. Idle title alternates with a
  slam-dunk picture interlude (attract loop).
- After Start: non-skippable intro (blimp, stadium, crowd walking in, balloons, flag),
  ~1800 frames, then the options menu.
- 1P menu: TIME (5/10/20/30 min, left/right), TEAM, LEVEL 1/2/3, END. Up/Down moves
  the cursor; with the cursor on END press A (Start did not start the game).
- VERSUS menu: TIME, TEAM 1P, TEAM 2P, END.
- In game: tip-off, then 5-on-5 play; A/B used for shoot/pass (random inputs exercised
  both; exact mapping not confirmed). "GOAL IN", "5s VIOLATION" messages observed.

## RAM shortcuts (locally confirmed by patch + observed screen)

| Address | Meaning (inferred) | Use |
|---|---|---|
| $18 | main game mode (index into dispatcher table at $C199; 5 = in-game) | read only |
| $34 | period number (1-based); writing 4 then expiring the clock gives GAME SET | ending shortcut |
| $57/$58 | game clock seconds (BCD) / minutes | write $58=0,$57=3 to end the current period in ~3 s |
| $07F4/$07F5 | 1P score (low/high, BCD-like) | write $07F4=$90 to win |
| $07F8/$07F9 | CPU/2P score | write high to lose |
| $F5/$F7 | new-press / held controller bits (from reader $C314) | read only |

Observed results: period end -> "END OF 1ST PERIOD" -> period 2 start; end of period 2
-> HALF TIME SHOW (cheerleaders); GAME SET loss -> jump-shot picture -> title; GAME SET
win (level 1 and level 3 runs) -> victory picture (player holding ball, cheerleaders) ->
"LEVEL n / You are a winner." screen -> title.
