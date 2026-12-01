# Gameplay research

No online sources consulted in round 1 (local observation only). All items below are
locally observed on this ROM unless marked otherwise.

- Title: "CYBERBALL - Presented by Jaleco", (c)1991 Atari Games / Tengen (licensed NES, US).
- Main menu: PLAYERS 1 / 2-DUEL / 2-TEAM, LEVEL ROOKIE / ADVANCED, OPTIONS (cursor with
  up/down, value with left/right, START begins). Menu entry plays PCM speech with NMI
  masked for ~2 s; inputs are ignored meanwhile.
- Options: human player highlight (red/blue), sound on/off, music on/off; START exits.
- 2-DUEL: each port picks a team on a 4-corner screen by holding a diagonal and pressing a
  button: California Crush (up-left), Berlin Invasion (up-right), New York Thunder
  (down-left), Moscow Machine (down-right).
- Match: kickoff prompt dialogs ("PREPARE TO RECEIVE KICK-OFF"), play select screen with four
  corner plays chosen by diagonal + button, ball heat (COOL/WARM...), PERIOD, clock 3:00,
  YDLINE / DOWN, TEAM FUNDS.
- Controller: game reads both ports at $E810 into $F6 (P1) / $F7 (P2), bit7=A ... bit0=Right.
  A+B+Select+Start (all four high bits) triggers a soft-reset path ($E858).
- Demo/attract: when $6F != 0, input is replaced from a table at $8181 (bank pair 10/11).

Unresolved: clock/quarter RAM, team-funds/shop trigger, game end/championship ending
(see analysis/leads.json L1, analysis/scenarios.json).

## Round 1 redirect additions (local observation, analysis/redirect/r1-a)

No online sources consulted. Observed on this ROM (RAM-patched = artificial):
- Match structure: 6 periods (END OF PERIOD scoreboard has columns 1-6 + TOT), 3:00 clock
  each ($0669 min/$0670 sec). HALFTIME screen ("PREPARE FOR SECOND HALF") after period 3.
  In the last period the clock only ends play when the scores differ; then the crane
  carries off the losing side's robots, the scoreboard shows, and the game returns to the
  title menu (no separate ending screen in 2-DUEL). Patch recipe: scenarios.json.
- Ball heat: after 6 plays without defusing (BallHeat $06B4 = 6) the ball explodes and the
  crane removes the wreck.
- Quarterback condition $DC/$DD: at 0 a "RESERVE QUARTERBACK REPLACES DESTROYED ROBOT!"
  screen (material/speed) appears before the next play.
- Team funds: between plays, with >= $12D funds and quarterback condition < 3, an upgrade
  offer screen runs (OfferRobotUpgrade); buying not exercised yet.
- Attract demo: after ~720 idle frames on the title, the demo plays the 1P coach select
  ("SELECT YOUR OPPOSING COACH": Doc Davis/EASY, ...) from the demo input table.
- Menu input is ignored until about frame 1300 after power-on (speech playback);
  2-TEAM = right twice on the PLAYERS row, then START.
