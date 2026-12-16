# Gameplay research

Game identified on-screen (frame ~60 of power-on): "Day Dreamin' Davey", (c) 1990 HAL America, developed by Sculptured Software (USA release; mapper 1, 256K PRG / 128K CHR). Revision unknown.

## Sources (external, hypotheses until confirmed)
- Wikipedia: https://en.wikipedia.org/wiki/Day_Dreamin%27_Davey — top-down action; one school day; daydreams in Middle Ages, Ancient Greece, Wild West plus "outer worlds" (Winterland, quicksand, Cloud City). A = main weapon, B = secondary/shield, A+B = jump, Select = weapon/item menu. Passwords (5 letters).
- Almar's Guides passwords: https://almarsguides.com/retro/walkthroughs/NES/Games/DayDreaminDavey — Stage2 THTHV, 3 LJCVM, 4 TXNVL, 5 TMMFJ, 6 NRBVN, 7 LJPQZ, 8 HJTFD, 9 CLDSH, 10 NLVJN, Final MBTLN, Credits KFMXX.
- StrategyWiki (11 levels, passwords appendix) returned HTTP 403; not consulted.

## Local confirmation (round 1)
- Boot: copyright screen (~frames 0-600), HAL logo, title (~frame 900). Start on title -> menu "START A NEW GAME / CONTINUE A GAME / PASSWORD" (snapshot traces/snaps/menu.json, frame 1330).
- Menu: Down moves cursor; Start selects "Continue" -> password grid. A on "Start a new game" begins stage 1.
- Password grid (confirmed): letters BCDFGHJKLMNPQRSTVWXYZ as a linear cursor (9 per row); cursor starts on END; Left from END -> Z; Right from Z -> END; A enters a letter / activates END. tools/pw.py builds the input sequence.
- ALL listed passwords accepted on this ROM: each leads to story cutscenes (A advances) then gameplay. Observed themes: stage1 medieval forest (knight enemy), stage2 Wild West town, stage3 Greek temple, stage4 forest/river, stage5 Greek ruins, stage6 forest, stage7 Wild West (Blacksmith), stage8/9 Greek/cloud platforms, stage10 forest, final = Wild West (Dentist building) after teacher cutscene, credits password -> credits sequence ("and HAL Rushton, Sculptured Software" over school image).
- Controller input must be sent as the full held set (`emulator.input {buttons:[...], port:1}`), see toolkit-issues TK-001.
