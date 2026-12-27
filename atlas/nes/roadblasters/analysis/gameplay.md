# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · NES RoadBlasters

Confirmed by title and the physical build credit at $FFAA (June 16, 1989). English, NTSC debugger, exact retail region and revision unconfirmed. The [NES manual](https://www.gamingalexandria.com/highquality/NES/Roadblasters/Roadblasters%20-%20Manual%20%28Searchable%29.pdf#page=6) and [transcription](https://www.world-of-nintendo.com/manuals/nes/road_blasters.shtml) describe the single-player route selector, acceleration with Up, braking with Down, A gunfire and pausing with Start. Cross-platform cheat lists include a Lynx shortcut and do not justify applying it here.

Local [routes](scenarios.json) confirm Start from the title and the center choice (4 of 1, 4, 11), pause, Up with A in traffic, a B special weapon via a RAM grant, and both scoring outcomes. Driving without Up initially left the car at zero. Later rally initialization uses $74 for the center choice. No password or independent boss route was established. The timed finish sequence leads to stats or a distinct animated ending at rally 50. Start after Congratulations advances to the score table. No continuous natural completion claimed.

### Cartridge identification
The combined PRG and CHR CRC32 8ADA3497, CHR D19B16FC and board configuration match the [US NES-VE-USA cartridge](https://nescartdb.com/profile/view/419/roadblasters). [MobyGames](https://www.mobygames.com/game/8003/roadblasters/releases/nes/) also lists the 1990 NES release. The program build date predates retail release.
