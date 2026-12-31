# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 • Swamp Thing

The frame at d1/intro.png identifies a 1992 English THQ NES game developed by Imagineering. NTSC testing and US manual match. Revision uncertain. [Manual, especially control and item pages](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Swamp-Thing-Game-Manual.pdf) suggested Start for movies and pause, A for dialogue or jump, B for punching or moss, Up for transformations with energy cost and Select to emerge. It describes a bayou-to-mansion route, formula collectibles and Un-Men including a cobra and flyer. No password relied on.

[Scenarios](scenarios.json) and [replay](d1/route.json) confirm Start can skip dialogue to the swamp, pause shows remaining lives, A advances text, and movement with A/B reaches the water and dock. No natural transformation from a brief Up trial in forest. Forcing state 81 in mode 1 leaves just eyes and Select restores normal appearance. The state script supports the natural opening, then swamp, underground, forest and lab modes with their own intro scripts. Later locations, boss rooms, continue and ending were tested via RAM edits. Exact intended natural route past enemies, all forms, whether separate bonus stages exist and post-victory credits remain unconfirmed. Scripts and exact shortcuts are in [pass notes](d1/notes.md).

Both chip CRC32s (42520393 PRG and 31F8D18B CHR) match [NesCartDB NES-SW-USA](https://nescartdb.com/profile/view/1291/swamp-thing), which dates the US release to December 1992.
