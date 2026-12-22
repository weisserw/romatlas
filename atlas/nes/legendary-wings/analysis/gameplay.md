# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 • Legendary Wings

Title and copyright screen indicate 1988 Capcom USA, NES. Exact revision unconfirmed. The [US manual](https://www.world-of-nintendo.com/manuals/nes/legendary_wings.shtml) suggests Start, Select for mode, A for missiles in vertical flight and B for gunfire, five stages, dangerous and bonus horizontal diversions via whirlpools. [GameHacking](https://gamehacking.org/?game=30106) suggests RAM $11 stage selection. Tested locally via analysis/scenarios.json. Start and combined fire worked, gameplay Select trial only showed one player. Confirmed $11 with stage initialization and $D385 selector. No natural boss victory or ending asserted. Artificial stage 5, dragon, Danger, Lucky and victory routes saved.

## Pass 002 correction

The saved dangerb and luckyb snapshots both show scene type 0 and route 5, so their names alone cannot verify distinct diversions. See [scenarios](scenarios.json) for confirmed artificial type 2 ($41 stage byte) and type 1 ($81 stage byte) through $CB1A. Type 2 skips exit dimming. No natural route or reward inferred.

## Public description and late progression

Legendary Wings was released for the US NES in 1988. [NesCartDB](https://nescartdb.com/profile/view/44/legendary-wings) identifies the US cartridge and [MobyGames](https://www.mobygames.com/game/27102/legendary-wings/releases/) also dates the release. The [NES review](https://classic-games.net/nes/legendary-wings/) and [version comparison](https://www.mobygames.com/game/27102/legendary-wings/) distinguish overhead combat from side-scrolling flight. The [staff trial](redirect/r2-choice/review.md) reached the credits artificially. Full playback and an unaided playthrough remain unverified.
