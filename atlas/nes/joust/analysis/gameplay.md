# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Joust, HAL America 1988

US license/title on screen. [NES-JU-USA manual transcript](https://www.world-of-nintendo.com/manuals/nes/joust.shtml) is a likely match, exact revision unknown. Hypotheses for [scenarios](scenarios.json) include using B for quick ascent, attacking from higher up, collecting eggs before they hatch and testing the post-wave-two lava and pterodactyl threats. No external material used as map evidence.

Local flow at DF68 samples Select to return from demo and cycle four choices ($E7, difficulty bit 0 and two-player bit 1 at C059). Start enters C000. CEF6 samples both controllers, A or B for flap and B separately, left/right for direction. Wave increment C238 wraps table index 20 to 15 while HUD digits keep counting, C442 increases difficulty on entering that cycle up to 7. No terminal victory branch there. C4C0 zero slots at indices 4/9/14/19 select the egg setup. Test wave 5, wave 20 wrap and the game-over path as distinct milestones.

## Release and route check

[GameFAQs US release listing](https://gamefaqs.gamespot.com/nes/587373-joust/data) and [Arcade History NES-JU-USA](https://www.arcade-history.com/game/55251/joust-model-nes-ju-usa) identify Joust as a 1988 US NES release. The [recorded tests](scenarios.json) confirm flight and menu selection, plus egg wave setup, lava, rollover and game over using RAM shortcuts. The late cycle repeats. No separate ending was evident on that path.
