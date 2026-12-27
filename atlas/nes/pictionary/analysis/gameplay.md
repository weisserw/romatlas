# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Pictionary, NES (likely USA)

Title and credits match Pictionary, 1990 LJN. Coordinator identified USA NES-P5 via headerless CRC DC02F095 and https://nesdir.github.io/mapper1.html . No separate revision claim. The description at https://nesninja.com/game/nes/pictionary suggested a regular game with minigames, picture guessing and die movement, and a separate drawing mode. No external files used. Local checks in scenarios.json confirm Select cycles mode, Start accepts mode, team count and blank name (default The Emptyheads). Start on ready enters the challenge, Start in rescue jumps to picture guessing. D-pad, A/B inputs exercised. Alternative gives a timed canvas and winner selection. Practice offers a free canvas. No passwords tested.

The board is the progression mechanism. Board position $0354+team, turn result $0458+team, current team $7E and square selector array $0429 were inferred from $86FD vicinity and $9B4E. The ready snapshot round supports selector edits before challenge entry. Selector 0 here gave rescue, 1 flying shooter, 2 pillars, 4 street. Editing the first team's position to 30 and result to 1 during board fade led to congratulations. Start returned to title. Natural final roll not tested. No distinct boss seen. Reuse traces/early.snap for terminal route, traces/actual.snap for all mode choices. All are local same-build snapshots.

## US release and README check

The headerless CRC32 DC02F095 matches the US NES-P5-USA entry in the [NES Directory](https://nesdir.github.io/mapper1.html). [NesCartDB](https://nescartdb.com/profile/view/64/pictionary) catalogs this cartridge as Pictionary, published by LJN in July 1990. [Gameplay overview](https://en.wikipedia.org/wiki/Pictionary_(video_game)) describes the timed picture reveal, consistent with the regular challenge and guess sequence in [the scenario log](scenarios.json). The release year is catalog evidence, independent of the copyright screen.
