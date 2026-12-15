# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Marble Madness

The USA NES release is a strong match. The displayed title, Milton Bradley presentation and local PRG CRC32 09874777 match [NES-MV-USA](https://nescartdb.com/profile/view/206/marble-madness), as checked by the coordinator. No independent board revision determination.

[Manual](https://www.world-of-nintendo.com/manuals/nes/marble_madness.shtml) and [course list](https://www.nesmaps.com/maps/MarbleMadness/MarbleMadness.html) suggest six timed courses, Select to change mode, and D-pad movement. [Input research](https://toolassisted.run/runs/M100141/) suggested short menu inputs, zero-based course IDs, A for the default angle and Start during races. These are leads only. No external assets used. Local code at $84C7 toggles one/two players and $856B switches control angles. Port 1 Up+Left wraps the keyboard cursor onto END, A confirms and A accepts default orientation. Movement with directional changes plus A and Start pause/resume confirmed. The game awards time in five-second steps and carries a live-player condition into later races.

See [scenarios](scenarios.json) for six courses, encounters, timeout and final results. The later courses used controlled RAM shortcuts, not natural completion. No distinct boss milestone identified. The final screen animates a score tally and balloons.

### Public release identification

The headerless 128 KiB PRG CRC32 matches the [licensed USA cartridge, NES-MV-USA](https://nescartdb.com/profile/view/206/marble-madness). Its 1989 US NES release year agrees with [GameFAQs release records](https://gamefaqs.gamespot.com/nes/587438-marble-madness/data). The README description uses the six races and selectable steering angles. The 1988 Rare notice in the program is a copyright date.
