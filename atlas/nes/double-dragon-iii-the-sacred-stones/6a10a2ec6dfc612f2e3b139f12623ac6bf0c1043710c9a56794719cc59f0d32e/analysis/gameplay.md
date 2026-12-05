# Game familiarization — round01

Title observed locally: DOUBLE DRAGON; Technos producer/title screens. iNES mapper4, 128KiB PRG +128KiB CHR; exact region/revision not yet established.

Sources inspected 2026-12-04 (descriptions are hypotheses, not classification):
- https://strategywiki.org/wiki/Double_Dragon_%28NES%29/Gameplay — search result says Select opens title mode menu, Billy is player, bosses end missions. Direct page unavailable to browser.
- https://strategywiki.org/wiki/Double_Dragon_%28NES%29/Walkthrough — four missions, defeat enemies/bosses to progress.
- https://xrom.dev/games/double-dragon/hacks — USA version; mission2/3/4 start codes listed PEXVGYAA/PAVNLGAA/ZEXVGYAA/LEXVGYAA, infinite-energy/lives codes, jump A+B. No ROM patches authorized or used. Need derive RAM stage selector from local init consumer; GG correspondence/version not yet established.
- https://www.digitpress.com/library/manuals/nes/Double%20Dragon.pdf — manual indexed controls Select mode, directions.

Confirmed route: no input600 frames reaches animated title; Start1/release60 at frame600 still animation. A later settled title/menu must be tried. Four-mission progression, boss, and ending remain unvisited; practical RAM shortcuts will be tested once a supported init/stage variable is identified. Initial candidate RAM $19 appears in fixed PRG routine as increment/compare4; requires local disassembly and state test before treating it as stage.

Correction: settled title frame1261 reads DOUBLE DRAGON III / The Sacred Stones / 1990 Technos Japan. Initial partial animated title hid subtitle. Earlier Double Dragon I guide/RAM/GG hypotheses are version-mismatched and must not be used. $19 is scratch in many fixed-bank routines, rejected as stage selector. Local title capture evidence/title1261.png is decisive.

Correct-game sources:
- https://almarsguides.com/retro/walkthroughs/nes/games/DoubleDragonIIITheSacredStones/ActionReplay/ — USA hypotheses: RAM $00F6=1 automatically beat level; $00B5 stage-on-map, $00F3 location selector; $045D health P1. Test clean snapshot, actual accepted execution and frame output; never infer visit from write alone.
- https://gamegenie.53lu.com/cheats/nes/double-dragon-iii-the-sacred-stones/3.html — corresponding level/character cheats. Candidate levels USA/China/Japan/Italy/Egypt. Need local confirmation.
- https://www.digitpress.com/library/manuals/nes/Double%20Dragon%20III.pdf — manual search confirms Up/Down selects player mode, double tap directions runs; Select character/weapon menu. Primary gameplay source.
- https://cah4e3.shedevr.org.ru/cheatsbase_d.php — debug flag is immutable ROM $FFF6, so cannot enable via allowed RAM write; do not patch ROM. Logo A+B skip documented USA, already past logo.
