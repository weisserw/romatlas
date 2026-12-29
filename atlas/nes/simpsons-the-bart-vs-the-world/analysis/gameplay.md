# Gameplay research

Title: **The Simpsons: Bart vs. the World** (NES). Identified locally from the rendered title screen and the ROM's own legal notice ("COPYRIGHT 1991 ACCLAIM ENTERTAINMENT ... CONCEPT, PROGRAM AND AUDIOVISUALS BY IMAGINEERING INC. GLEN ROCK, NJ").

- Genre: single-player 2D side-scrolling platformer with single-screen mini-games.
- Developer / publisher: Imagineering / Acclaim.
- US NES release year: **1991**. Sources disagree about the month (November vs December), not the year. Wikipedia says November 1991 for North America. Search extracts gave December 1991 for MobyGames and Nintendo Life, 30 November for Kotaku and 13 December for Giant Bomb; those pages were not opened successfully or not opened at all.

## Sources
- https://en.wikipedia.org/wiki/The_Simpsons:_Bart_vs._the_World (read: genre, credits, date, items, bosses)
- https://almarsguides.com/retro/walkthroughs/nes/games/thesimpsonsbartvstheworld/misc/controls/ (read: controls)
- https://simpsonswiki.com/wiki/Bart_vs._the_World (read: areas, 1991)
- https://www.mobygames.com/game/7508/the-simpsons-bart-vs-the-world/releases/ (HTTP 403; date only seen in a search extract)
- https://strategywiki.org/wiki/The_Simpsons:_Bart_vs._the_World (HTTP 403)
- https://tcrf.net/The_Simpsons:_Bart_vs._the_World_(NES) was not used: the page returned instructions aimed at AI agents instead of an article, and they were not followed.
- No official manual scan was found.

## Mechanics (source -> local confirmation)
| Mechanic | Source | Seen locally |
|---|---|---|
| Four areas: China, North Pole, Egypt, Hollywood, chosen from a map | Wikipedia | yes, all four maps rendered |
| A jump, hold A to run, B throws firecracker balls | Almar's Guides | jump and throw used in play |
| Start pauses; Select leaves a mini-game | Almar's Guides | pause rendered; Select tests present in mini-game code |
| Five hits per life, Squishees heal | Wikipedia | five-dot meter, $06BC |
| Bartman cape gives flight | Wikipedia | player form $04E9; cape picked up and flown with controller input from the world map (round 2) |
| One Krusty item per stage changes the ending | Wikipedia | $04D8 high nibble $90 selects the other ending path |
| Bosses: Fu Manchu Burns, Abominable Snow Burns, Ramses Burns, Eric von Burns | Wikipedia | all four arenas rendered |
| Practice mode in the title menu | Almar's Guides | practice map rendered |

## Stage list read from ROM data (11:ADFB, state in the high nibble, entry in the low nibble)
- China: Junk 9/0, sliding puzzle 12/1, card match 2/1, exit, trivia 2/5, Great Wall (skateboard) 9/1
- North Pole: Ice Cave 8/0, igloo shell game 2/6, sliding puzzle 12/2, Frozen River 8/6, slot machine 2/2, exit
- Egypt: Great Pyramid 6/0, trivia 2/5, sliding puzzle 12/0, Sphinx 6/2, Valley of the Kings 6/1, exit
- Hollywood: Soundstage 1 7/0, Find the Bats 2/0, exit, Soundstage 2 7/5, Moe's 2/3, Soundstage 3 10/0

The Sphinx / Valley assignment follows map order and backgrounds and is an inference.
