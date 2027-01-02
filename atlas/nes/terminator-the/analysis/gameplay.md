# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## D1 • The Terminator, English NES

Mindscape title and Bethesda license screen, ordinary NTSC debugger, revision unconfirmed. [GameFAQs](https://gamefaqs.gamespot.com/nes/587692-the-terminator/cheats) suggests B B Up Left A on controller two and Start on controller one. Tested in gameplay with 5 frames down and 5 released for each edge. $538 toggled to 1 and Start advanced $537 from zero to one. Source also describes infinite lives. The decrement bypass at $801F supports that mechanism. Code entry during an interrupted life or intro did not reliably latch. No SNES code used.

[GamesRadar](https://www.gamesradar.com/terminator-through-time/2/) suggested the sewer opening and steel press finish. Both confirmed here. Start advances presentation, direction and A/B combinations exercise movement and attacks. [Scenario log](scenarios.json) covers platforming, side vehicle, overhead chase, police station, factory, boss and congratulations. No distinct mode or credits established. $9F05 waits for input or timeout before resetting. A returned to licensing. Unvisited intermediate screens are variants within those systems and remain untested. All later visits used debugger states. The cheat wraps $10 to zero through $803C and cannot itself demonstrate victory.

## Release identification

[GameFAQs NES release details](https://gamefaqs.gamespot.com/nes/587692-the-terminator/data) lists the Mindscape US release of The Terminator in December 1992. [MobyGames](https://www.mobygames.com/game/29836/the-terminator/) describes Kyle Reese's side-scrolling action and driving sequences. The title and vehicle modes agree with the local observations. No revision inferred from the release date.
