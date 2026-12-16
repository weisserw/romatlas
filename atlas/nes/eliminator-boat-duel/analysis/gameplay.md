# Gameplay research

## Identification (confirmed locally, round 1)

- Title screen (frame ~120 after power-on): "ELIMINATOR BOAT DUEL (c) 1991 Sculptured Software Inc. &
  Radioactive Software Inc., licensed by Electro Brain". NES, mapper 1 (MMC1), 128 KiB PRG / 128 KiB CHR.
  Version/revision: only this image; region assumed USA (licensed-by-Nintendo-of-America screen).

## External sources (hypotheses until confirmed against this ROM)

- Wikipedia / MobyGames summary (search result snippets, 2026-12-09): three difficulty levels
  (Easy, Normal, Expert); completing a level advances to the next; 24 race courses; settings include
  open water, bayou, industrial waterways.
  https://en.wikipedia.org/wiki/Eliminator_Boat_Duel , https://www.mobygames.com/game/27364
- Almar's Guides Action Replay list (fetched 2026-12-09):
  https://almarsguides.com/retro/walkthroughs/nes/games/EliminatorBoatDuel/ActionReplay/
  RAM claims: $040C-$0415 per-boat upgrade levels (player even, opponent odd: repair $040C/$040D,
  engine $040E/$040F, turbo $0410/$0411, hull $0412/$0413, steering $0414/$0415; max 5),
  money P1/P2 $0456/$0457, nitros P1/P2 $045A/$045B, time digits $0400-$0402, losses $040A,
  wins $040B. Not yet individually confirmed; $0400-$0403 do behave as a running race timer
  (observed counting during race 1).
- speedrun.com guide (403 to automated fetch) and tcrf.net (DNS failure) were unavailable.

## Locally confirmed controls / flow (round 1)

- Controller input must be sent with `emulator.input {"port":1,"buttons":[...]}` (held set).
  The documented `{"button","pressed"}` form returns ok but has no effect (toolkit issue TI-001).
- Title (mode $0474=6): Select cycles "ONE PLAYER NORMAL/EASY/..."; Start begins.
- Opponent intro portrait/dialog (mode 14, bank 3), e.g. "AQUARIUS REX". A/Start advance.
- Course map "TIME TO BEAT 0:50", W/L counters (mode 16, bank 3). Start advances to the race.
- Race start (mode 8, bank 6): flag girl; pressing A before the flag drops gives "FALSE START".
  Waiting ~135 frames after entering the race then holding A accelerates; B = nitro (hypothesis).
- Race continues into a top-down segment (mode 12: fixed-bank code $D985 with PRG bank 5 data).
- Text in ROM is plain ASCII (dialog in PRG bank 3; "SUPER SLO MO" string in bank 6 at $93EB,
  possible cheat/debug feature - unconfirmed, see lead L-004).

## Game mode dispatcher (static + observed)

$0474 selects a mode; NMI ($C003) copies it to $07, selects the PRG bank from table $C09F and the
per-mode handler from the word table $C07D (jmp ($0008)). Mode -> 16K PRG bank / handler:
0:-/$C0B0(rts) 1,2: bank2 $8000/$8003 (behind-view race) 3,4: bank1 (DRYDOCK shop)
5,6: bank0 (title) 7,8: bank6 (race start / side-view race) 9,10: fixed $CD44/$CBBA (race result
"TIME / $1K / BEAT" screen) 11,12: fixed $D982/$D985 with bank5 (top-down segments)
13-16: bank3 $8000-$8009 (intro portrait / course map). Writing $0474 from the title idle state
produces each screen (artificial; see analysis/scenarios.json).

## Race flow and progression findings (round 1, locally observed)

- Natural race sequence: mode 8 (start line) -> 12 (top-down segment) -> 2 (behind-view segment)
  -> 8 (finish line) -> 10 (result: TIME vs BEAT, money) -> 4 (DRYDOCK) -> 14 (opponent intro).
  A race with naive input (A held) takes ~3300 frames and loses (1:00 vs 0:50).
- Win shortcut (artificial): at the second entry to mode 8 write $0400-$0403 = 00 00 01 00 (timer 0:01.00)
  -> result screen shows the player with the trophy; W/L becomes 1 0; next course "TIME TO BEAT 1:05".
- $040B = wins shown on the course map (confirmed by patch). $0470 selects the intro dialog/stage
  (23 -> "THIS NEXT RACE IS FOR THE CHAMPIONSHIP!") but is reused during races; patching it did not
  change the opponent (always Aquarius Rex in round 1) and no ending was reached.
- DRYDOCK: cursor over upgrade icons (buy with A: repair, engine, turbo, hull, steering; prices
  $2,000-$60,000), checkered flag = START NEXT RACE.

## Round 1 redirect findings (r001-a, locally observed)

- Cheat: hold B+Up while Start is processed on the title -> CheatFlag043A=$FF. On the opponent intro,
  Left+Select cycles the opponent (1..7, 0; portraits e.g. WEIRD WILLY at 4), Right+Select skips a race
  (result screen with trophy). Opponent order is fixed by OppScriptStart (script indices 0,23,47,67,92,115,138,168).
- Ending route (artificial shortcut): from a player-win result screen set CourseNumber $36=$17; DRYDOCK init
  increments it to $18 (24 courses) -> intro StageParam $30.. chain ("SO NOW YOU'RE WORLD CHAMPION!" -
  Disaster Don, Surfer Bob ...) -> ResultParam $0F ending cutscene: couple on a sailboat at sunset, loops until
  Start -> title. Natural route = win all 24 courses (3 per opponent x 8).
- Title menu order via Select from ONE PLAYER NORMAL: 2 presses = TWO PLAYER, 3 = ONE PLAYER EASY.
  Two-player: no opponent intro; course map starts at course 6.
