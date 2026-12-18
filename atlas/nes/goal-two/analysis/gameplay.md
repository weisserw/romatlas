# Gameplay research

## Identity (verified)

- Title: **Goal! Two** (US release of Tose's Goal! sequel; "Goal!! 2"/"Goal! 2" in Europe, "Goal!!" in Japan).
- Platform/catalog: NES, NES-GT-USA, mapper 118 (TLSROM/TxSROM), no battery.
- Developer Tose, publisher Jaleco. Genre: **Sports (soccer / association football)**.
- US NES release: **1992** (November 1992; GameSpot lists 1992-11-30, so only the month is treated as reliable).

Local evidence:
- Title screen shows "GOAL! TWO", "TM AND (C) 1992 JALECO", "LICENSED BY NINTENDO" and the team-select screen names America "USA".
- Internal cartridge header at CPU $FFE0 holds ASCII "GOAL TWO"; warm-boot signature at $FD4A is "GOAL2.JALECO.'92".
- CRC32 without header 90C773C1, PRG 7262843C, CHR 2DDAE847 (computed locally). These equal the values that the web
  search summary attributes to NES Cart Database profile 1232 (Goal! Two, USA). Direct fetch of that page returned 403,
  so the CRC match rests on the search extract.

Sources:
- https://nescartdb.com/profile/view/1232 (via search extract only: NES-GT-USA, Nov 1992, Jaleco/Tose, NES-TLSROM, mapper 118, CRCs)
- https://handwiki.org/wiki/Software:Goal!_Two (fetched: Tose, Jaleco, soccer, NA November 1992)
- https://en.wikipedia.org/wiki/Goal!_(1992_video_game) (fetched; mixes the SNES game and NES port; NES NA November)
- https://www.arcade-history.com/game/55180/ and https://www.gamespot.com/games/goal-two/ (search extracts: November 1992)
- tcrf.net/Goal!_Two was rejected as a source: the fetched page contained instructions aimed at AI agents instead of
  game details. None were followed. The sound-test code below is confirmed from the ROM, not from that page.

Discrepancies with the encyclopedia text, resolved from this ROM: the name table has 24 teams (sources say 25), and a tied
match does lead to a penalty shoot-out (sources say there is no shoot-out *mode*, i.e. it is not selectable).

## Controls and flow (locally confirmed unless noted)

- Title: Start, then Left/Right chooses PLAY or OPTIONS, Start confirms.
- Mode select: Up/Down, A or Start. SUPER CUP, 1P VS COM, 2P VS COM, 1P VS 2P. SUPER CUP asks CONTINUE (password) or NEW GAME.
- Team select (24 teams), formation (4-3-3, 4-4-2, SWEEPER, 3-5-2), lineup (15 players, END row confirms), matchup, coin toss, match.
- Match: A/B actions, Start pauses, Select toggles the zoomed-out overview.
- OPTIONS: goalie auto/manual, music, time, offside, foul, control orientation, exit.
- Super Cup: a three-match group (standings table), then a knockout bracket. After the first group win the game showed YOUR PASSWORD (24 characters).
  A won final leads to the trophy/"CONGRATULATIONS" ending. Captured password, one group win with Italy: BBVBCB VB5BDB QBB5JD TVBM5B (accepted on entry).
- Boot codes found in code at $DF12: controller 2 A+B held at reset selects menu state 8 (MUSIC TEST);
  controller 1 mask $F8 (A+B+Select+Start+Up) sets RAM $0617=$80, a flag read at four sites. Both codes were later run with buttons only (redirect r1-a).

## RAM contract for shortcuts

- $4F mode (1 match, 2 menus; bit 7 requests re-init), $50 sub-state. Writing $4F=$82,$50=n is the game's own transition.
  n: 0 title, 1 mode select, 2 teams, 3 formation/lineup, 4 matchup, 5 coin toss, 6 and 7 empty stubs (init handler is a lone RTS at $DE97 or $DCDB), 8 music test,
  9 opening/half-time sky, 10 goal celebration A, 11 win, 12 loss, 13 options, 14 penalty shoot-out, 15 next-round standings/formation,
  16 knockout bracket, 17 foul/card, 18 password display and entry, 19 trophy ending, 20 goal celebration B, 21 game over.
- $46/$47/$48 clock frames/seconds/minutes; $0526/$0527 team ids; $052C/$052D scores; $A4 half/side flags; $A3 ball-out/match event.
- $0531 restart type $80 kickoff, $81 throw-in, $82/$83 goal-line restarts (corner seen with $83), $84 penalty; $0532 progress.
- $05CB group matches played, $05C9 knockout-stage flag, $0601 knockout round (4 after a won final), $0602 loss flag, $0535 mode ($81 = Super Cup).
- $0600-$060F also holds the boot signature. Entering the knockout stage clears $0601, so before then $0601 is a signature byte, not a round; a reset after that takes the cold-boot path (confirmed in redirect r2-a with PC set to the reset routine).
- $A8-$BF 24 password values while state 18 is active, indexing the alphabet at bank 5 $BECB.
- $0612/$0613 control style, $0614 minutes, $0615/$0616 options.
