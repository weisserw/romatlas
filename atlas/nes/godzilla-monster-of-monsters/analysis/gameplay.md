# Gameplay research

## Identity
- Title: **Godzilla: Monster of Monsters!** (title frame: "TOHO CO.,LTD. PRESENTS / GODZILLA / MONSTER OF MONSTERS! / LICENSED BY NINTENDO OF AMERICA INC."; internal header text "GODZILLA"). US licensed cartridge.
- Developer Compile, publisher Toho. Genre: action. North American release: October 1989. Source: [Wikipedia](https://en.wikipedia.org/wiki/Godzilla:_Monster_of_Monsters!) (fetched 2026-12-16).
- StrategyWiki and CheatCC refused automated fetches (HTTP 403). A search summary mentioned planet-prefix passwords and DESTR0Y ALL MONSTERS; the ROM itself confirms these, below.

## Structure (Wikipedia; hypotheses until marked confirmed)
- Hex-board planet map, move Godzilla or Mothra, each crossed hex is a side-scrolling level; moving next to an enemy monster starts a timed duel. Clear the board to advance.
- Planets: Earth, Mars, Jupiter, Saturn, Uranus, Pluto, Neptune (per search summary), Planet X. ROM: planet index $0158 = 0-7 (confirmed 8 indices).
- Duel monsters: Gezora, Moguera, Varan, Hedorah, Baragon, Gigan, Mechagodzilla, King Ghidorah.

## Locally tested controls and route
- Title animation ~300 frames; Start skips, Start again opens NEW GAME / LAST GAME / PASS WORD GAME.
- Board: the input sequence A, right, right+down, A (timings in scenarios.json, boot-to-board and level-00-natural) moved Godzilla two hexes and started level $00. Holding a direction about 20 frames steps one hex. A without moving asks NOT GOING TO MOVE? YES/NO.
- Level/duel: A and B attack, Start, Down and Up also act. The exact action of each button was not isolated; treat any more specific description as unverified.

## Built-in passwords decoded from ROM 7:E88C (letter A=$13, 0=$02; compared at 7:E5BF)
`S0UND` (sound test, 7:E999), `DESTR0Y ALL M0NSTERS` (7:E977), `MAR`, `JUP`, `SAT`, `URA`, `PLU`, `NEP`, `X STAR` (planet 1-7, 7:E954), `START` (restart), `START T0 END` (runs service $26 = ending, 6:B96F), `M0NSTER 0` (7:E92A). All O's are the digit zero.

## RAM map used by experiments
$0158 planet; $0159.. queued levels ($FF ends; bit 7 = duel); $0126/$0129 current level; $0127 player monster (0 Godzilla, 1 Mothra); $0128 enemy monster; $0180+ monster levels; $018C+ monster life; $0198+ board cell; $017A turn state ($80 = load planet); $3B bit 0 = game over; $D9/$DA scroll; $00 pad 1.

## Runtime confirmation (2026-12-16; scenarios.json)
- Planet boards 0-7 all display. Duel selectors $80-$87 = King Ghidorah, Mechagodzilla, Hedorah, Gigan, Baragon, Moguera, Varan, Gezora.
- Password routine, entered with the text placed in $0660: S0UND opens the sound test, START T0 END runs the ending, JUP sets $0158=2. The other passwords' effects come from static reading only.
- Planet 6 is named Neptune from the search summary and the ROM password NEP.

## Progression rules confirmed in redirect r1-a
- A level ends when the player reaches the right edge after the end marker. Mothra can clear level $08 by flying right with A and B.
- Next planet: stand on the terrain-7 cell with no enemy beside it, press A, accept. Every living player monster must do this; enemies may remain elsewhere, so "clear the board" above is not required. On planet 7 the ending follows.
- Monster 2 is Rodan and 3 is Angilas by their name pointers; no located code selects them.
- DESTR0Y ALL M0NSTERS, M0NSTER 0 and JUP were typed with the pad and their boards seen.
