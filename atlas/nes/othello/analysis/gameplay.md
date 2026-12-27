# Gameplay research

The notes below separate guide claims from observations on the local cartridge.

## D1 · Acclaim NES Othello

Internal Acclaim, Tsukuda and HAL text, title and English UI identify the edition. Revision uncertain. Local NTSC debugger. The [manual](https://www.digitpress.com/library/manuals/nes/Othello.pdf#page=5) describes arrow selection, Start and limits, confirmed here. [Console Database](https://www.consoledatabase.com/cheats/nes/othelloacclaim/) suggests Select+A for slot and B+Select for Expert. The slot trigger here is at Game End in manual mode ($8A34, $8B67), tested artificially. Expert shortcut unconfirmed. No password needed.

Use buttons arrays on the NES API. Choose Black, White or 2 Players, level and limit where applicable. A adds a name character. Start moves to the finish cell, A confirms. Move to D3 from the initial lower right cursor with four Left and six Up, A places. B can report CANNOT CANCEL. Two successive passes or score checks lead to Game End. Start tallies. Level 4 victory with $0101 nonzero leads to Masters' level 5, then a champion sequence. See scenarios.json for actual routes and shortcuts. This is a board game with AI levels and special endings, no separate boss route identified.

The US NES edition of Othello was released in 1988 per [NesCartDB](https://nescartdb.com/profile/view/496/othello) and [Arcade History](https://www.arcade-history.com/game/55415/othello-model-nes-oh-usa). This identifies the release for the public description, without asserting a particular cartridge revision.
