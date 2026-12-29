# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Rollerblade Racer

Title screen after the Hi Tech and Radiance/Designer Software logos and Kirk's dialogue identify the English NES version. NTSC debugger, iNES mapper 4, no specific revision inferred. [NES manual, controls and events](https://www.digitpress.com/library/manuals/nes/Rollerblade%20Racer.pdf#page=5) suggests Up for speed, Down braking, lateral steering, A jumps, B steps/curbs, Select reverse, A+B helicopter, Start pause, half-pipe A/B stunts and 5000 points to qualify. Treat named moves as hypotheses. [Local routes](scenarios.json) show street movement, jumping, pause and practice choice, barrels, city, cones, beach, half-pipe, park and final barrels. Results screen confirms qualification arithmetic. No boss or separate credits route established.

The release after a title press matters. D21C waits for press then release. Start advances through Kirk to a yes/no choice defaulting to NO. The pause handler D1E8 tests a sequence while Select is down, comparing masks $40,$80,$80,$80 and setting $03E2. No need to rely on an untested cheat. Stage skip via $75=1 follows CB30, and setting $49 before DDB6 initializes a selected course. Both debugger edits produce artificial evidence. Exact inputs, frames, selected captures and execution windows in scenarios.json.

## Release identification

The headerless PRG and CHR CRC32 2370C0A9 matches the [US NES-R6-USA cartridge listing](https://www.vgpreise.de/gameslist/game/948/Rollerblade-Racer). [NesCartDB](https://nescartdb.com/profile/view/948/rollerblade-racer) and [MobyGames NES releases](https://www.mobygames.com/game/12596/rollerblade-racer/releases/nes/) date Rollerblade Racer to 1993 in the US. The [manual](https://www.digitpress.com/library/manuals/nes/Rollerblade%20Racer.pdf) describes timed skating and qualification for the Super Rollerblade Challenge. The title, score and trophy observations above support that identification.
