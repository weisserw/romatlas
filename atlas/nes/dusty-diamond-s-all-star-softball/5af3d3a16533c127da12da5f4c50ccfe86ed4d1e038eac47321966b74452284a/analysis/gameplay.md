# Gameplay research

Game identified locally: title screen reads "DUSTY DIAMOND'S ALL-STAR SOFTBALL",
"(c) 1990 Broderbund, (c) 1989 Tokyo Shoseki, licensed by Nintendo of America";
PRG trailer at file 0x1FFF0 contains the ASCII "SOFTBJLL TENGOKU" (Japanese title
Softball Tengoku). Version: North American release (has Fast/Slow pitch menu).

## Sources (round 1, 2026-12-08)

- https://30-30.club/encyclopedia/index.php/Dusty_Diamond%27s_All-Star_Softball
  (modes, tournament structure, passwords, hidden-credits/camera cheats). Unconfirmed
  against this ROM unless marked below.
- https://strategywiki.org/wiki/Dusty_Diamond%27s_All-Star_Softball,
  https://almarsguides.com/retro/walkthroughs/nes/games/dustydiamondsallstarsoftball/
  (found by search, not fetched this round).
- tcrf.net page fetch returned only injected instructions aimed at automated agents
  (ignored); no usable content from it.

## Sourced facts (hypotheses until confirmed)

- Modes: 1-player tournament, 2-player exhibition; NA adds Fast pitch / Slow pitch.
- Tournament: draft 10 of 60 characters; beat five teams, one per park (Sandlot,
  Park, Cliff, School, Island), then face the Amazons in a sixth pro-style park.
- Mercy rule: game ends when a team leads by 10+ after a full inning; in 1P a tie
  after the 14th inning counts as a loss.
- Slow pitch: Up/Down shorter/longer pitch, A flatter, B higher. Switch hitting:
  Start then Left/Right.
- Passwords (sourced, not yet tested): play as Amazons
  `Lx340xq5w60xvmTRtztYKbmbJXTXN`; jump to final game vs Amazons
  `LgtwwRG7mtdHTR7R941vOv24y342J` (reportedly entered with Select held on P1).
- Camera cheat: P2 hold Up + A x6, hold Down + B x4, then P1 Select x2, Start; in play
  hold Start + D-pad. Hidden credits: after beating the Amazons, at V formation,
  P2 hold Up + A x3, hold Down + B x6, then P1 Select.

## Locally confirmed (this ROM, debugger)

- Boot: Broderbund logo, then title with START / PASSWORD (~frame 287-400).
- Start (P1) on title -> 1PLAYER/2PLAYERS menu; Start -> FAST PITCH/SLOW PITCH;
  A confirms -> "Which field" (5 parks) -> A -> park LOCAL RULES sign -> A -> draft
  screen (1P vs COM, alternating picks, D-pad + A) -> lineup screen (Change starting
  lineup / fielding positions / batting order / PLAY BALL) -> game.
- Joypad: fixed-bank routine $E7F8-$E831 reads $4016/$4017 into $2E (P1 held),
  $2F (P1 new presses), $30/$31 (P2).
- Toolkit note: NES emulator.input needs `{"buttons":[...],"port":1}` (TI-001).
- Field select (1P): cursor order Sandlot, Park, Cliff (Right x1/x2), School (Right x3),
  Island (Right x4); "Down" from Sandlot did not reach School (stayed Sandlot). In 2P
  mode the field select also offers PROFESSIONAL (6th park). Each park shows its own
  LOCAL RULES sign (confirmed for all five 1P parks).
- Lineup menu: A toggles a swap mode (RAM $BB nonzero); press A once more to leave it,
  then Down x3 + A = PLAY BALL (1P). In 2P slow-pitch the lineup has 10 players and a
  3-item menu (fielding positions / batting order / play ball).
- Password grid confirmed (48 symbols): row0 `BDGHJKLMNPQRTVWX`, row1
  `YZbdghjklmnpqrtv`, row2 `wxyz0123456789` then <- -> END. The sourced final-game
  password works when its "O" is typed as digit 0: `LgtwwRG7mtdHTR7R941vOv24y342J`
  -> "YOU'VE DONE WELL ... GOOD LUCK! THE AMAZONS" sign -> lineup vs AMAZON (pro park).
- Game end: winning by the 10-run mercy rule shows a SCORE sign with line score and a
  continuation password, then the next opponent's lineup (FLAKES after game 1).
- Beating the Amazons -> ending: team stands in a V formation (loops; Start ignored).
  The sourced hidden-credits input (P2 Up+A x3, Down+B x6, P1 Select) works and shows
  a staff picture "PRESENTED BY BRODERBUND" (static).
- RAM contract (from code at bank 1 $8636 and differential RAM dumps): $AD half-inning
  counter, $B0 outs, $032F visiting/player runs, $033F home runs. Writing $032F=12
  and $00B0=3 in the bottom half ends the game by mercy rule (artificial shortcut).
