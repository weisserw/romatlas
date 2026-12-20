# Gameplay research

Title: **The Hunt for Red October** (NES, Beam Software / Hi Tech Expressions; the ROM's own title text says "1990 BEAM SOFTWARE").

## Sources
- Manual scan (Internet Archive, USA): https://archive.org/download/NESManuals/Hunt%20for%20Red%20October%2C%20The%20%28USA%29_text.pdf (OCR text, some noise)
- Controls page: https://almarsguides.com/retro/walkthroughs/nes/games/thehuntforredoctober/misc/controls/
- Overview: https://en.wikipedia.org/wiki/The_Hunt_for_Red_October_(console_game)
- Not used: https://tcrf.net/The_Hunt_for_Red_October_(NES). The fetched text was instructions aimed at AI agents, not game information.
- Published button codes found by search are for the SNES/Game Boy versions and do not apply here. The NES codes below come from the ROM.

## Controls (from the manual; every input was exercised locally, individual effects were not all checked)
- D-pad steer; A torpedoes (horizontal); B missiles (vertical); A+B ECM, destroys nearby enemy weapons; Select caterpillar drive (uses Power); Start pause.
- Two upgrades per weapon (long range, then homing); a weapon drops one level when its ammunition reaches zero (manual, not checked).
- Pickups: ammunition, UP, armor, power, caterpillar.

## Progression (ROM tables F:F1CE, F:F1EC; local runs)
Dock (chain 9) -> Ice (8) -> First Battle (4) -> Trench (3) -> Crystal (11) -> Tropic (10) -> Sabotage (12, side-scrolling, defuse bombs) -> ending. Names come from the level-select text at 9:A18D. Each submarine level joins two map sections.

## Codes typed on the pause screen (table C:BCC8; A,B,S=Select,U,D,L,R)
All eight were entered with controller input only (scenario `pause-cheats`) and changed RAM as listed.

| Code | Effect observed |
|---|---|
| ABSABSABSABSABSABBA | full weapons ($053B/$053C=99), power and counters; $0565 bit 4 |
| ABSRLLRSBABBA | ends the level ($AC); $0565 bit 3 |
| UDLR x4, AAABBBSSSRRRUUUDDDLLLABBA | $0565 bit 7, damage skipped at A:AB49 |
| UDLRUDLRUDLRABBA | $0565 bit 0, alternate frame pacing |
| UUDDLLRR | $0565 bit 1, alternate scroll speed table |
| UDLRS | $0565 bit 2: the submarine stops at once when the d-pad is released (compared runs) |
| ABBARDULL | $0565 bit 5: every award counts twice (compared runs) |
| S | $0565 bit 6, music toggle |

## RAM shortcuts
- Jump to position k of the level order: write $0550=k-1 and $AC=1 during play; hold Start through the dialogue.
- Reload at a checkpoint: write a spawn record address to $0547/$0548, then $071C=$FF with $B1>0.
- Ending: $AC=1 in Sabotage with lives left. Game over: no lives left in Sabotage.
- Hull $070A=0 alone does not destroy the submarine.
- Any level from the hidden menu: see analysis/redirect/r1-behavior/d01_level_select.py. Two program counter edits; the menu then works with A and Start.
- Last section of a level: write $39/$3A = last map column of the first section and $96/$97 = end of its spawn list. The game then loads the last section itself.
- A restart pointer ($0547/$0548) into another section does not load that section's map. It only works inside the loaded section.

## Final encounters (pass r1-behavior, after RAM edits)
| Level | Object | Won by | Points |
|---|---|---|---|
| Ice | star fortress, type 79 | 30 hit points in each of 4 pictures; weak spot takes 5 | 10,000 |
| First Battle, Tropic | warship, types 84-89 | six hits on parts that already show their last picture; part 1 ignores every hit | 15,000 / 30,000 |
| Trench | undersea base, type 69 | 90 hit points | 20,000 |
| Crystal | crystal fortress, type 44 | 150 hit points; weak spot takes 15 | 25,000 |

Destroyed warship parts still count, so one part is enough: 12 hits on part 0 in First Battle, 15 in Tropic.

## Sabotage
- Five rooms with six bombs each. Stand still at a bomb to defuse it (about 350 frames). The man must walk a step before the next one.
- With all bombs of a room gone, walk into the exit to unlock the scroll. After the last room the section ends and the ending starts.

## Release
US NES release January 1991, publisher Hi Tech Expressions, developer Beam Software. Based on web search summaries of release listings checked 2026-12-20, such as https://en.wikipedia.org/wiki/The_Hunt_for_Red_October_(console_game). One listing (VGChartz) gives "05/01/91"; all agree on 1991, so the archive text gives only the year. The ROM's own "1990" is its copyright date.
