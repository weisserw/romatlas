# Gameplay research

## Identity (confirmed locally, round 1)
- Title screens in this image: "Acclaim presents Ferrari Grand Prix Challenge, (c) 1992 System 3
  Software, licensed to Acclaim Entertainment Inc, licensed by Nintendo" (frame ~120 after power-on),
  then the "FERRARI GRAND PRIX CHALLENGE / PRESS START" title. NES, NTSC, MMC1, 128 KiB PRG +
  128 KiB CHR, SHA-256 0f10d13b... (workspace.json). Region/revision not otherwise established.

## External sources (hypotheses until confirmed)
- Almar's Guides passwords page:
  https://almarsguides.com/retro/walkthroughs/nes/games/ferrarigrandprixchallenge/
  Lists per-race passwords (16 rounds, 1991 F1 calendar; "R. 2 Brazilian" ... "R. 16 Australian")
  and a "Final race" code `CZV8LN4FSLJBFRFSFBFBB` (also listed by supercheats/cheathappens).
  Examples: Monaco (R.4) `HKVMPJNQFKBWBWBSBPBPB`, Australian (R.16) `CZVJ8KHFZSJBF5FVFSFJB`.
  Status: NOT yet tested in this ROM (round 1 could not reach the password screen, see below).
- Search results (MobyGames/GameStop listings): practice and qualifying/season modes, options,
  standings and password screens. Not independently confirmed beyond what is listed below.
- tcrf.net page for the NES version returned no usable content (page body contained
  instructions aimed at automated agents, which were ignored); treat as unavailable.

## Locally confirmed controls and screens (round 1, debugger inputs)
- Joypad read routine at $E94C (fixed bank 15, file 0x1E95C): $17 = held P1 buttons,
  $18 = held P2 buttons; A returns newly pressed P1 buttons.
- Main state variable: zero-page $1C. Observed values: 6 (title), $10 (options),
  $0A (name entry), 2 (track intro), 3 (qualifying-round card), 0 (race in progress).
  Main loop dispatches through a word table at $C163 (fixed bank 14, file 0x1C173) when $1C != 0.
- Title: START -> mode screen "PRESS SELECT TO PRACTICE OR QUALIFY THEN PRESS START"
  (SELECT toggles PRACTICE/QUALIFY).
- Options: "MUSIC DURING GAMEPLAY YES/NO", "RESTORE SAVED GAME YES/NO". UP/DOWN pick the row
  ($0519 = 0/4), SELECT toggles the active row (music flag $0739, restore flag $0518); code at
  $96E4-$9750 (16K bank 3). Confirmed: DOWN, SELECT, START with restore=YES leads through name entry
  to "PLEASE ENTER RESTART CODE" (same letter grid). Early attempts failed only because a stale held
  A button was still asserted.
- Transmission type screen: AUTOMATIC / 3 SPEED (manual variants not yet explored).
- Name/country entry grid: A types, B erases, START continues.
- Track intro "AMERICAN GRAND PRIX, ROUND 1" with lap record 1:15.7 / qualifying time 1:21.0.
- Qualifying round card, then the race view (A accelerates; speed/revs/gear/lap/position HUD,
  track map). Holding A for 300 frames reached gear 2 at ~183 km/h.

- Mode screen SELECT -> PRACTICE: next screen "SELECT NUMBER OF LAPS TO PRACTICE 1-6"; START did
  not advance it in round 1 (accept button unknown).
- RAM $0358 = 0-based round index (confirmed: $0358=5 -> "MEXICAN GRAND PRIX ROUND 6", lap record
  1:05.5; $0358=3 -> Monaco round 4 race visited; $0358=$0F -> a later-round intro and race were run, but the half-scale capture does not let me verify the track name or round digits). Write it at
  the name-entry screen before START.
- Main-loop contract: per screen, rendering off -> handler from $C163 table -> rendering on ->
  wait for $2F set by NMI-time logic; per-frame logic runs in NMI ($C19D, JMP ($000E) at $C20C).

## Open / next experiments
- Race finish/results/standings/ending: lap/finish RAM not yet identified (leads L-002).
- Test the passwords above once the restore-game option is reachable.
- Practice mode, manual transmissions, race result/standings screens, ending.

## Round 1 redirect (r1-a) confirmations (tested on this ROM, RAM-patched starts)
- Race end: PlayerLap $06C8=5 plus distance $52/$53 = $40,$59 (just before the line) with A held ->
  crossing the line -> state 14 (race result) -> A taps -> 5 (podium) -> 9 (drivers' championship
  table) -> 17 (constructors' championship) -> 19/20 -> 2 (next round intro).
- Season ending: additionally RoundIndex $0358=$0F (final round) -> 14 -> 5 -> 9 -> 17 -> 18 (ending
  screen) -> 15 -> 6 (title) -> 11 (attract demo race).
- Retire: $06CD=0 (EliminationPos) and RacePosition $06C0=5 -> 22 ("RACE TERMINATED") -> 14.
- Not qualified: slow last lap time ($0609.. = 02,05,00,00) at the end of qualifying -> 24 -> 14.
- Qualifying end -> 4 (qualifying result) -> race. Practice 1 lap -> 13 ("PRACTICE LAP TIMES") ->
  START -> title. Pit stop screen: state 7 entered artificially ($1D=7), alternate A/B taps finish it.
- Route script: analysis/redirect/r1-a/tools/route_traced.sh; snapshots analysis/redirect/r1-a/snapshots/.
- Not yet tried: restart-code entry with external codes (L-003), manual transmissions.

## Round 2 redirect (r2-a) confirmations (ordinary joypad input, no RAM edits)
- **Restart-code grid.** The grid has 2 rows of 13 letters, cursor index 1-26 at $0508. It is drawn as
  `4BCD7FGH8JKLMN` / `9PQRST6VWX5Z` with N first on row 2: the vowels A, E, I, O, U and Y appear as 4, 7, 8, 9, 6 and 5.
  This is how the external codes' digits map onto the grid.
- **Controls.** Directions are sampled every 8 frames, so hold one for 8 frames per step. A types and B erases. START
  checks the code: it needs 21 characters, and State21_Decode then runs.
- **Codes tested.** The external codes work on this ROM:
  - Monaco `HKVMPJNQFKBWBWBSBPBPB` goes to "MONACO GRAND PRIX, ROUND 4".
  - Final race `CZV8LN4FSLJBFRFSFBFBB` goes to "AUSTRALIAN GRAND PRIX, ROUND 16".
  - In both cases the screens run 21 -> 5 -> 9 -> 17 -> 19 -> 2, with RoundIndex $0358 = 3 or $0F and ChampionshipMode $70 = 8.
- **Route and snapshots.** The route is analysis/scenarios.json R2A-PASSWORD. Snapshots:
  analysis/redirect/r2-a/snapshots/r2a-code-entry.json and r2a-final-round-intro.json.
- **Still not tried.** Manual-transmission driving.
