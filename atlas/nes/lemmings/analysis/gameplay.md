# Gameplay research

## Sources and version
- https://www.nintendolife.com/games/nes/lemmings - 1992, Sunsoft, developed by Ocean.
- https://www.vgchartz.com/game/34811/lemmings - lists a Sunsoft release (11/01/92) and an Ocean-credited one (05/19/93).
- https://www.pixelatedarcade.com/games/lemmings/releases - US 1992; Sweden 19 May 1993.
- https://www.almarsguides.com/retro/walkthroughs/nes/games/lemmings/misc/controls/ - controls for the USA version (seen only as a search summary).
- strategywiki's access-code page returned HTTP 403; the tcrf.net page returned text addressed to AI agents instead of game information and was not used.

ROM text credits Sunsoft (presented), Nintendo (licensed), Ocean (developed, 1991). The level timer counts 63 NMIs per second, which fits 60 Hz. Most likely the 1992 North American release; see "Region and release" below.

## Controls (confirmed locally)
| Context | Input | Effect |
|---|---|---|
| Title | Start | main menu; works once the picture has finished scrolling |
| Menu | Left/Right | move between START, NEW LEVEL, rating and music/sound |
| Menu, rating | Up / Down | next / previous rating, without wrapping |
| Menu | Start | begins the level from any of the four choices |
| Menu | A, B or Select | act on the choice: begin the level, open the password screen, switch music/sound. No effect on the rating |
| Briefing | A, B, Select or Start | start the level |
| Password | Up/Down, Left/Right, Start | change letter (hold), move between letters, submit |
| Level | D-pad | move cursor, scroll at the edges |
| Level | hold B + Left/Right | select skill panel slot (0-9), repeats every 9 frames |
| Level | A | assign skill, or activate slot 8 (pause) / 9 (nuke) |
| Level | Start | pause toggle |
| Result | A / B | next level or retry / menu |

The menu rows were checked in the code (RunMainMenu) and by pressing A, B, Select, Start, Up and Down on each of the four choices with controller input only.

## Structure
100 levels: Fun, Tricky, Taxing, Mayhem, 25 each. Six-letter passwords are stored next to the level names (analysis/scripts/levels.py lists all 100). JSQRBS (Fun 9) was typed in and accepted. Panel order: climber, floater, bomber, blocker, builder, basher, miner, digger, pause, nuke.

## Useful routes
- Fun 1: one digger on a walker leads to the exit; 1 saved, 1 needed; natural completion shows code TYRNVD.
- Fun 2: floaters; 8 saved without editing the saved count.
- Any level: at the menu set $A0 = level index, $A1 = rating (0-3), press Start.
- Ending: select Mayhem 25, set $DC/$DD = 1/4 and $BD-$BF = 0, press A on the result screen.

Milestones and which steps were patched: analysis/scenarios.json.


## Region and release (round 1 redirect)
| Source | Statement |
|---|---|
| https://www.pixelatedarcade.com/games/lemmings/releases | US 1992, Sun Corporation of America, NES-LG-USA; UK 1992, Sun Electronics; Sweden 19 May 1993, Ocean Europe, NES-LG-SCN |
| https://archive.org/stream/lemmings-the-ports-2018-revision/ (text file) | US 1 Nov 1992, Sunsoft; EU 19 May 1993, Ocean |
| https://takeontheneslibrary.com/tag/fx/ | PAL credits name Special FX Software, NTSC credits do not; otherwise the reviewer found the versions the same |

This ROM: the ending text closes with "PRESENTED BY SUNSOFT" and contains no "Special FX", and the clock fits 60 Hz. That agrees with the
US release and disagrees with the one description of the PAL version. A European version exists. How far its code differs is unknown: the
credits statement comes from one reviewer, and no second dump was compared.

## Levels played to the end (round 1 redirect)
Level chosen by RAM, cursor placed by RAM, nothing else edited. Taxing 11 and Mayhem 18 also used snapshots to discard bad tries.
- Tricky 11: a digger at the left slope (x 112), a second at x 169 once the first hole is through. 6 of 10 saved. The drop below the right part of the ledge kills.
- Taxing 11: one bomber per floor, holes at tile columns 29, 28, 30, 29. All ten others reach the exit.
- Mayhem 18: a blocker at x 205 and a diagonal chain of diggers works in principle; only 3 were saved in the best try.
- Fun 16 and Mayhem 23: the floor near the trap collapses for good after the first lemming comes close.
