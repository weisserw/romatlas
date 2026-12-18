# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — Heavy Shreddin’ (NES)

Local license and [title](d1/cheat1.png) identify the Parker Brothers North American game. A [US manual transcription](https://www.world-of-nintendo.com/manuals/nes/heavy_shreddin.shtml) marked NES-WX-USA describes six trails with 18 runs overall, five event types, four lives and a World Cup trophy. Revision match uncertain. Start begins or pauses, Select requests a new game, right tucks, left stands, up and down turn, A jumps or kicks and B ducks. Select and complete natural progression remain untested. [Ethereal Games](https://etherealgames.com/nes/h/heavy-shreddin/cheats-secrets-tips-tricks/) suggested Left+A+B+Start at title then Right+A on map. [Local map](d1/cheat5.png) and RAM confirm 99 lives and the final trail. $83C2 compares $26 to $D2 and $846C only needs A while enabled, sampled every 16 frames.

[Scenarios](scenarios.json) document tested inputs, patched branches and frame budgets. WIDOWRUN downhill seen via standard Start, HARIKARI halfpipe reached through native selector, other representative events via patched map state. [Slalom](d1/ride135.png), [halfpipe](d1/ride155.png), [moguls](d1/ride165.png), [backwood fence](d1/ride173.png), [downhill](d1/start8.png) and [trophy](d1/cup1.png). Trophy came from direct entry into the successful transition. No claim of beating every trial.

## Release identification

The 262,144-byte payload after the 16-byte iNES header has SHA-1 3195b7813c7822a020c688cad6587a22b3835ceb, matching the [US entry in OpenRetro](https://openretro.org/nes/heavy-shreddin/edit). The published title Heavy Shreddin' and 1990 US NES release agree with [GameFAQs](https://gamefaqs.gamespot.com/nes/587332-heavy-shreddin/data) and [NesCartDB](https://nescartdb.com/profile/view/193/heavy-shreddin). The [event overview](https://www.mobygames.com/game/33774/heavy-shreddin/) and manual above support the snowboarding description. The title, downhill timer and half-pipe are also visible in local trials.
