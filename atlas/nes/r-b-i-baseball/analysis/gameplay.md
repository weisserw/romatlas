# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · R.B.I. Baseball (NES)

Title reads R.B.I. Baseball with 1987 Namco and Atari Games lines, licensed by Nintendo. Exact revision not independently established. Local observations and program logic sufficed for this pass. No external guide used. See [routes](scenarios.json) and [title](pass1/restart.png).

1P, 2P and Watch are displayed. Start enters selection in 1P, A confirms teams and starting pitcher. Start during play calls time, then A opens the hitter list. A timed at +119 from the [saved plate appearance](pass1/batter.snap) produces a foul and a return to the plate. After the side-change shortcut, Down+A starts a pitch. The $A895 side-change routine calls the end test at $B55C before toggling $0115/$017D. $0114 counts innings and $0118/$0119 hold team totals. $B60B increments $EC on a win. $FBC0 tests $E2 against nine in one-player mode. Patching the final setup before the side change produced [final sports news](pass1/series.png) then Start returned to the title. Per-inning lines and stats were left intact, so the artificial scoreboard is internally inconsistent. No natural season completion claimed. Levels and boss fights do not correspond to this baseball progression.

### Coordinator release check

The headerless PRG+CHR SHA-1 024859f211bd854ac9d4eccc20c63bc8738ed133 and CRC32 3C5C81D4 match the [licensed US board](https://nesdir.github.io/3C5C81D4_USA.html). [MobyGames](https://www.mobygames.com/game/10371/rbi-baseball/releases/) and [Pixelated Arcade](https://pixelatedarcade.com/games/r-b-i-baseball/releases) place the US NES cartridge in 1988. The title copyright year and arcade dates do not establish the NES release date. The [game description](https://gamefaqs.gamespot.com/nes/587559-rbi-baseball/data) describes real players, a nine-game season and a two-player series. Local final-season behavior supports the nine-game format. The multiplayer series length was not tested.
