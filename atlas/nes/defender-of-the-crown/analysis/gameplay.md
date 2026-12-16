# Gameplay research

Game identified locally from the boot screen (round 1): "Defender of the Crown",
Ultra Games / Konami 1989 NES port, licensed from Cinemaware (1988). NTSC, MMC1.

## External sources (round 1)

- Attempted: https://gamefaqs.gamespot.com/nes/563386-defender-of-the-crown/faqs (HTTP 403),
  nintendo-ness.com (DNS failure), gamesdatabase.org manual list (no NES entry found).
- Found but not read: a manual PDF link on https://www.retrogames.cz/play_1554-NES.php
  (`download_NES_manual.php?id=1554`). Not fetched in round 1; candidate for redirect if
  menu/mini-game controls block progress.
- No external facts are relied on below; everything is local observation.

## Locally confirmed controls and flow (this ROM, round 1)

- Input API: NES `emulator.input` needs `{"buttons":[...],"port":1}` (see toolkit TI-001).
- Boot: Ultra/Konami/Cinemaware credits -> title "Defender of the Crown" -> long intro text
  (advances on its own after ~1000 frames) -> character select ("Choose a character",
  Wilfred of Ivanhoe first; A selects).
- After selection: Sherwood Forest story text, Robin Hood picture, status screen
  (October 1149, income, gold, ratings, army), each advanced with A.
- Main map menu (England map): Tournament, Conquest, Go Raiding, Buy Army, Read Map, Pass.
  Cursor starts on Go Raiding; Up/Down move, A selects.
- Map selection ("Select a castle to raid" / "Select a territory") uses a free pointer
  sprite (OAM buffer $0704 y / $0707 x, RAM $41-$43 / $C8-$C9 mirror) moved 2 px/frame by
  the D-pad; A confirms. Pointer starts at x=112,y=38. Holding Right 26 frames then Down 43
  frames reaches the castle at about (164,123) and A starts a raid (castle picture).
- Tournament: Up,Up,A from menu -> "Wilfred calls a tournament" text -> lord list ->
  trumpeter picture -> jousting field overview -> first-person joust view -> side-view
  joust. Losing returns to the map menu in November with "A long day" text.
- Buy Army: shows treasure, cost list (soldiers 1, knights 5, catapults 15, castles 20).
- Read Map / Conquest: show map submenus ("Read map / Move army / Transfer / Done";
  "Select a territory").
- Pass: advances to the next month status screen (November 1149).

## Open questions / routes for later rounds

- Winning a joust, raid sword-fight controls, siege (catapult) and field battle flow,
  rescue sequences and the ending are not yet reached. RAM contracts for month,
  gold, army and territory ownership are not yet identified (useful for shortcuts).
