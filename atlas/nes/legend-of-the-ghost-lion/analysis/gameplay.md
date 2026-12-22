# Gameplay research

The US retail title is Ghost Lion. The longer title appears in-game.

## Round 1
English Legend of the Ghost Lion (title confirmed), likely NES US on MMC1. Coordinator matched payload CRC 04766130 to https://nescartdb.com/profile/view/585/legend-of-the-ghost-lion . Revision uncertain. WLau's NES walkthrough https://gamefaqs.gamespot.com/nes/562945-ghost-lion/faqs/7740 suggests intro cave, Giants, Bread, Goblin cave, healing/save and summonable spirits, later Wolf King and Dragon. Specific geography and intermediate bosses remain unverified. https://matrixpicks.com/games/nes/ghost-lion/cheats/ suggests $04A0 Hope and $04A1 HP. Local tests confirm both and high byte $04A2. See scenarios.json for replay. Start after title, A chooses new file, advances text and opens commands, B backs out of menu. Directional movement. Speak/Goods/Look/Vigor. Hope 1, Courage 15 and Dream 20 at start. Artificial map loader, final White Lion, defeat and victory reached. No password shortcut established.

## US edition identification

The local PRG and CHR together have CRC32 04766130, matching NES-LL-USA in the cartridge record above. [MobyGames](https://www.mobygames.com/game/13541/ghost-lion/releases/) and [US package record](https://vgcollect.com/item/5927) agree on Ghost Lion, US NES, 1992. The package describes a role-playing game. A [playthrough account](https://www.youtube.com/watch?v=JyT5WzWPVC0) describes spending Dream points to summon temporary allies from carried objects. This is gameplay context, independent of ROM classification.

## Redirect 1
Area 27 exit pointer resolves to 135FD, only (2C,02) -> (41,0A,04,03). StepTransition also requires $0424 in 03..07 and clear bit 0 of $0508. Coordinates alone don't demonstrate activation. Actual transition to town already recorded on another route. [Continuation](redirect/r1/play.log) confirmed artificial Dragon and Hydra setup (names inferred from high-bit strings and IDs) and full epilogue to the repeating palette loop. No separate credits observed. [Scenarios](scenarios.json) contains routes. More encounters use the same loader, and tracing every event trigger offers little prospect for embedded fragments.
