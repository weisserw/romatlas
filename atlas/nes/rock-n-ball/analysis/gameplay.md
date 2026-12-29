# Gameplay research

Game: Rock 'n' Ball (US, VAP/NTVIC, title screen (c) 1989). The JP counterpart is reported as Family Pinball (Namco); it was not compared.

## Sources
Search-result level only; used as hypotheses:
- https://en.wikipedia.org/wiki/Rock_'n_Ball
- https://www.mobygames.com/game/7729/ (4 modes, 7 tables, 6 characters)
- https://gamecola.net/2013/12/rock-n-ball-nes , https://questicle.net/?p=260

Not usable: strategywiki.org returned HTTP 403. The fetched tcrf.net page contained no game information, only instructions aimed at AI agents (transfer money, create files); they were ignored and the page is not used as a source.
Everything below was confirmed locally unless marked "static".

## Controls and menu
- Title: Start or A. Menu: Left/Right selects 1P/2P/3P/4P or 1P/2P/WATCH and moves on to the neighbouring panel; Up/Down changes row; Start or A confirms; B backs out of submenus.
- Panels ($04A1): 0 pinball, 1 battle (Bomber, Thunder, Attack), 2 nine ball, 3 sports (Soccer, Ice Hockey).
- Six characters: Tom, Billy, John, Paul, Lisa, Diana.
- Plunger: hold Down, then release. Flippers: Left raises the left one, A the right one. In 2P versus pad 2 does the same for the top side.

## Modes
| $00 | Mode | A000 bank |
|---|---|---|
| 0 | Bomber | 0A |
| 1 | Soccer | 07 |
| 2 | Attack | 09 |
| 3 | Pinball | 0D |
| 4 | Pinball bonus room | 0C |
| 5 | Nine ball | 0B |
| 6 | Ice hockey | 06 |
| 7 | Thunder | 08 |

- Pinball: 3 balls; game over shows a top-10 "Rock'n'Ball Times" score page, then Continued/End.
- Nine ball: choose a target range (six levels), press a button to stop the odds, bet with the D-pad, confirm with A. After 5 sets a final score inside the range wins and prints a controller-2 keyword sequence.
- Battle/sports: 3 points win a set; matches of 3, 5 or 7 sets. Beating a character marks it on the newspaper page.

- One player: a won match goes to the newspaper page. 2P and WATCH skip it. The set result page waits for a button in 1P and leaves by itself after 255 frames otherwise.
- Pinball with 2-4 players: players change after every ball.
- Two items hide flippers by painting them in the table's own colour: Bomber's fourth window picture (80 timer counts) and pinball's twelfth wheel item (900 frames). Play itself is unchanged.
- Bonus room: the first hit on an enemy pays 1,000, the second 3,000.

## Title keywords (controller 2, on PUSH START BUTTON)
Sequences 0-6 are stored at 5:BDDF; $0675 holds the matched index.

| Index | Sequence | Effect | Status |
|---|---|---|---|
| 0 | B Left Right A Up Down | 10 balls in nine ball | observed |
| 1 | Up A Right B Down Left | SPECIAL 1P: in a one-player match the CPU is off and controller 1 drives both sides | observed |
| 2 | Left Right A Down B Up | 5 balls in pinball | accepted, 5 balls observed |
| 3 | Down B Left Right Up A | MAX FLIPPER: fixed flipper strength | strike speed 121 instead of 101 with $0675 patched |
| 4 | Right Up B Left A Down | PAIR A: controller 1 has the lower flipper pair, controller 2 the upper pair (pinball) | observed |
| 5 | A Down Up Right Left B | PAIR B: any button on controller 1 raises the right flippers, on controller 2 the left ones (pinball) | observed |
| 6 | B A Down Up Left Right | none: no code compares $0675 with 6, and the nine-ball range list only offers 0-5 | accepted; apparently unused |

## Ending
No credits sequence was found. The furthest terminal pages reached are the newspaper page with all five opponents crossed off, the nine-ball win and loss pages, and the top-10 page. All lead to the Continued/End screen.

## Release
Published in the US by NTVIC in January 1990, according to Wikipedia, Giant Bomb and a ppe.pl entry seen in search results; the title screen carries a 1989 copyright. Sources punctuate the title differently (Rock 'n Ball, Rock'n' Ball); this archive uses Rock 'n' Ball. Developer per Wikipedia: KID.
- https://en.wikipedia.org/wiki/Rock_%27n_Ball , https://giantbomb.com/rock-n-ball/3030-1790/releases/
