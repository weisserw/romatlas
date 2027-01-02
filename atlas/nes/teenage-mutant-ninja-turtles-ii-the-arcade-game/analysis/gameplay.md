# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## R1 NES findings

The Ultra Games title screen, Konami 1990, English dialogue and NTSC behavior identify Teenage Mutant Ninja Turtles II: The Arcade Game, likely USA. Revision unconfirmed. MAST900801 appears before vectors. Input and milestone recipes are in [scenarios.json](scenarios.json).

- [RetroMaggedon NES codes](https://retromaggedon.com/index.php/teenage-mutant-ninja-turtles-ii-the-arcade-game-cheats-nes/) supplied B A B A Up Down B A Left Right B A Start at title. Confirmed at F271 with two-frame holds separated by two releases. Title checker CB38 compares sequences, sets $25 to $81. A skips the delay and accepts a turtle. Select at title toggles player count. Port 2 must choose its own turtle. Stage Select cycles horizontally, Left from 1 wraps to the last choice. A confirms and can advance scene cards.
- [Nintendo guide, p.118](https://db.hfsplay.fr/files/2020/07/03/Nintendo_Players_Guide_-_Top_Secret_Passwords_1992-compress%C3%A9_HHyRub4.pdf#page=118) distinguishes seven scenes from ten menu entries. It suggested targeting the highway skateboard, Technodrome and Krang/Shredder. Tested menu wraps after ten changes, internal index $42 differs from display and reaches $0B via patch. Scene 7 card and highway skateboard confirmed. Unvisited individual miniboss and stage variations have lower value after static actor analysis.
- [GameFAQs codes](https://gamefaqs.gamespot.com/nes/587690-teenage-mutant-ninja-turtles-ii-the-arcade-game/cheats) also describes five Down, seven Right, B A Start for stage selection alone. Sequence present at CB12. Untested as the combined code worked. [NES run description](https://www.youtube.com/watch?v=GuDW9zOuU-o) suggested jump kicks and Shredder. D-pad movement, A jump, B attack, combined attacks, two-player mode and Start pause/resume exercised locally. No external assets used.
- RPC input for NES is a replacement buttons array plus port. Early attempts with single-button fields had no effect and were attract playback. Both ROM fetch evidence and stored traces from this playback remain valid. Use snapshot.import by local path and explicitly reassert both ports. The actual snapshots include ROM backing and stay local.

## Public game description checks

[GameFAQs US release listing](https://gamefaqs.gamespot.com/nes/587690-teenage-mutant-ninja-turtles-ii-the-arcade-game/data) identifies the Ultra NES release in December 1990. [Nintendo Life](https://www.nintendolife.com/games/nes/teenage_mutant_ninja_turtles_ii_the_arcade_game) identifies the English title and the two NES additions, snowy Central Park and the dojo. [Co-Optimus](https://www.co-optimus.com/game/9949/classics-nes/teenage-mutant-ninja-turtles-ii-the-arcade-game.html) describes cooperative play. Local title and co-op results agree. The park description comes from release coverage. These sources do not identify a specific dump revision.
