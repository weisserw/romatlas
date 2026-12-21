# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 in progress

Prepared pass-001, verified original, inspected compact bank views in analysis/c1.py and drafted routine notes in analysis/c1names. All windows included. Five uncertain groups in uncertainties.md. Pending symbol integration, branch and data review, verification and reading copy.

## Round 1 handoff on pass-001

Current-source readability complete across all 16 physical PRG banks and the header. The unchanged scaffold covers 131,088 bytes in 1,124 regions. 1,232 physical unit fragments represent 591 distinct named units, split at scaffold boundaries. All code regions have complete unit coverage, all five unknown groups have source notes, and no current classified ranges remain pending. Editorial audit is reserved for final acceptance. Structural classification remains 131,079 bytes, including 35,115 code bytes and 95,964 non-code bytes.

The local source and reading copy explain bank service stubs, frame dispatch, players and shared RAM, stack staging, movement, contests, scoring, display, math, controller and sound routines. Examples include StageBasePatterns paired with UploadPatternPrefix, WalkFlightPath with two axis steppers, RecordBasket, BuildContestStandings and RepeatSoundPhrase. Direct addresses use symbols with the bank identity resolved before naming. Branch names describe local tests or effects, with mechanically named paths where game meaning remains uncertain. Data notes distinguish indexed bases from exact extents. See uncertainties.md for field aliases, read overlaps and redirect checks. Analysis helpers c1* reflect the round 1 baseline and must not be reapplied over later edits.

Fresh commentary.py verify passed byte-identical against input (verification.json). Source SHA-256 2f1622b7c712a78243b803ac257d3edb312518707552dac982c2ed2ffe0e76c0. commentary.py read refreshed reading-after.asm. Baseline and current map and state all hash to ba02918d00b55d2110affbb2dbd9dec1a5f27a7dce88565cbac0b7108a22ebd7. No toolkit issues found. See ../analysis/toolkit-issues.md.
