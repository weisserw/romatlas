# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1
Frame 300 identifies NES Open Tournament Golf ©1991 Nintendo. English menus and US, Japan, UK courses match this [English manual](https://manuals.plus/m/fd0d0f7e3b470ad740eb0c868c722e0a5883e75981bea510ab1d23ff4dd0dc6f). NTSC debugger, likely US, exact revision unresolved. Manual suggests D-pad then A, Training course and hole selection via horizontal and vertical respectively, and Select for options with Give Up in Match. Confirmed all except Match concession. Start interrupts on the tournament tee. A advances intro scenes and starts the timed swing, follow with A for power and impact. See scenarios.json for one shot and three courses. Club House → Training bypasses progression. Down wraps hole 1 to 18. Tournament has a scorecard, awards scene and title return confirmed after artificial round completion. No boss analogue identified.

## Redirect 001

Confirmed Match via one Down on mode menu. Select, then Down five times and A opens Give Up. Accepting Yes gave Luigi the hole. Tournament player coordinates near target produced putting via 13:827F and 877A. The staff sequence uses 12:A7D3 and 11:BC7D. Only the latter two visits required artificial state. See [scenario routes](scenarios.json) and [staff evidence](redirect/r1/report.md). The debugger memory.write parameter is address. The preliminary put attempt with offset silently targeted zero, verified by reading RAM, then restored.

## Public title and release

[MobyGames US NES release record](https://www.mobygames.com/game/8590/nes-open-tournament-golf/releases/nes/) confirms the 1991 US release of NES Open Tournament Golf. [Nintendo Life's game description](https://www.nintendolife.com/games/nes/nes_open_tournament_golf) describes overhead planning and timed swings. The release year describes the published game and does not identify this cartridge revision.
