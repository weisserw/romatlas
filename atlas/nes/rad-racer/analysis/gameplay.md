# Gameplay research

[Final handoff](final.md) · Pass 003 · 131086 evidence-backed bytes and two Manual exceptions. [Prior decision](terminal.md).

## Rad Racer, NES • pass 001

1987 Square title and English course names on the [title](pass1/title.png), [car menu](pass1/cars.png) and [first map](pass1/normalCard.png) support this identification. NTSC debugger, exact territory and revision unverified.

[Console Database](https://www.consoledatabase.com/cheats/nes/radracer/) suggests pressing B once per course advance in demo mode, Up+Right+Start to select, Select for 3D, Down for music, A+Start to continue. [Ethereal Games](https://etherealgames.com/nes/r/rad-racer/cheats-secrets-tips-tricks/) also suggests holding A with the selector. [GameMite](https://www.gamemite.com/games/rad-racer/cheats/) suggests 64 B presses to view the ending. These are route hypotheses only.

Locally, Start advances title, Select changes to F1, Start confirms, release to reach demo. Four B edges (4 frames down, 4 released each) then Up+Right+Start without A selects Course 5. Code at CF9D increments $34 on B edges, CED2 compares against $3C, mapping lower values via AND #7 and higher values to the ending. Patched counts 7 and 60 produced Course 8 and the ending. No 64-edge run claimed. A leaves a course map, A+Up accelerated to 180 km/h, steering into scenery rolled the car, Select toggled anaglyph colors and Start paused. Down was exercised without audio confirmation. A+Start on the early Game Over card had no immediate visible effect in eight frames. See [scenarios](scenarios.json).

[US release listing](https://gamefaqs.gamespot.com/nes/587550-rad-racer/data) and [Nintendo Life](https://www.nintendolife.com/games/nes/rad_racer) agree on a 1987 US NES release for Rad Racer. The eight-course race and optional 3D view match local observations. Release history alone does not identify this dump’s revision.

For the pass 003 README, [NesCartDB's US cartridge listing](https://nescartdb.com/profile/view/640/rad-racer) also agrees with [Nintendo Life](https://www.nintendolife.com/games/nes/rad_racer) on the English title and 1987 US release year.
