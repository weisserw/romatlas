# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 local observations

The ROLLERGAMES trailer and Ultra Games 1990 North American title screen identify the NES game. English text and the Nintendo of America license suggest USA. Exact revision unverified. No external lookup needed for the routes. All milestones below derive from this image and the configured NTSC emulator.

[Replay checklist](scenarios.json) references [P1 actions and snapshots](pass1/actions.jsonl). Early Start presses during mode $0B do not skip the splash sequence. Start at frame 808 accepts the game, then Start and A advance the stadium and dialogue. Down and A at the three-team menu lead to Hot Flash. Press Start from the introduction at frame 1213 for stage initialization. Right skates, A jumps, B attacks and Start toggles pause. Use the pre snapshot to try a stage index in $30 before Start. In particular 2 starts the speed track, 4 the water area, 7 the falls and 11 the final factory. $18 and $19 track mode and step. The factory game-over screen reports stage 6-4.

[Encounter and ending tests](pass1/record.md) use artificial RAM changes. Setting $75 to 2 after stage setup activated an enemy wave in the factory. A final clear through mode 9 leads to the ending. The parade needs step 15 initialization before step 16. Reaching the ending naturally or completing every encounter is unverified. No passwords tested.

## Publication and gameplay references

The [US instruction manual transcript](https://www.world-of-nintendo.com/manuals/nes/rollergames.shtml) uses RollerGames and describes three teams and both free and forced scrolling. The [US cartridge listing](https://nescartdb.com/profile/view/441/rollergames) places the US release in 1990. These sources support the README description. The local title, team menu and speed track corroborate the identification and gameplay independently. No external route is assumed to prove reachability.

## Round 1 redirect

[Final reveal and ending exit](redirect/r01/review.md) confirmed the additional artificial milestones in the local NTSC run. The camera flag alone did not start the fight. Freeing wave slots after arena setup and shortening the reveal intervals activated type $0C in slot six. Start at the final parade step returned to the title state. Full boss defeat and every staff or parade packet remain unverified.

## Round 2 publication check

The [US cartridge history](https://www.arcade-history.com/game/55514/) identifies NES-U5-USA and a 1990 US release. [GameFAQs](https://gamefaqs.gamespot.com/nes/587588-rollergames) agrees on the year. The [US manual transcript](https://www.world-of-nintendo.com/manuals/nes/rollergames.shtml) uses RollerGames in its text and describes the skating and scrolling mechanics. Retained the existing public description.
