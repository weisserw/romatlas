# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## North & South, NES, round 1

The licensing sequence names Kemco and Infogrames, 1990, Nintendo of America. Title in [a2](d1/a2.ppm). Likely US version, revision unknown. [NES manual](https://www.digitpress.com/library/manuals/nes/North%20%26%20South.pdf#page=5) suggests pointing at flag or soldier and using A to change human/CPU and difficulty. Those two specific toggles are untested. Confirmed on this cartridge that direction moves the pointer, A selects, and Start exits setup. This is turn-based map progression with different tactical encounters. No discrete boss observed.

[Scenario checklist](scenarios.json) uses frames/buttons/capture. Empty buttons release all, s is Start, a/b are face buttons and u/d/l/r are directions on port 1. Every new command replaces the whole mask. A leading + enables tracing just for those frames. Use [route.py](d1/route.py) from workspace root with a fresh server per segment, restore the named .sav before replay. PPMs are endpoints, JSON roots are cumulative within each segment. Budget per step 99,999,999 ticks and 60 seconds. The first exploratory 180-frame full trace timed out and was discarded. Intro neutral replay reaches the input loop by t13. Raw logs before a5 except r5 include tentative presses sent with the wrong parameter, corrected to their actual neutral state in scenarios. Use buttons array.

A5 to m4 selects the year, st5 reaches January 1862. g6 pointer ends at ($B2,$90). Move to territory 9 and then 10 to initiate the at4 field encounter. For artificial shortcuts from g6 use [end](d1/end.log), [train](d1/train.log) and [fort](d1/fort.log). $8097 reads $05FF bits 3 and 4 after the turn and sets $04C1. $9997 in pair 6 handles the outcome. $93E7 and $943D in pair 2 set $57 then invoke train and fort selectors through $FC8B. Those artificial calls are useful through the encounter only. Natural trigger requirements and the other victory path were not tested. The ten masks at physical $1B80B are compared in the intro by $B7DB, suggesting Up Up Down Down Left Right Left Right B A. Effect untested.

## Round 1 redirect

Confirmed the ten intro presses after restoring t13. [Sound display](redirect/r1/menu5.ppm) after Select, three Right presses and A. Existing input notation applies with t for Select. Restoring g6 and changing the victory flag to hex 10 instead of 08 produced the [Union victory](redirect/r1/union5.ppm) and [cannon sequence](redirect/r1/union9.ppm). Run PYTHONPATH=analysis/d1 python3 analysis/redirect/r1/play.py menu or union in a fresh output directory if genuinely necessary, preserving existing captures. Same step budgets as d1. Both side control flags are clear in g6. See the [redirect findings](redirect/r1/handoff.md) for setup aliases, selector and layout evidence.

## Round 5 credits evidence

[Saved route](redirect/r4/handoff.md) from e9 with RAM $05FE cleared and A for six frames, then neutral 360, three traced neutral frames, then 100 neutral reaches [staff](redirect/r4/panel.png). Edited outcome only. Zero mask opens the sequence. Equal computer flags set $55 during outcome logic. Unequal flags allow year-by-year clearing subject to side results. Natural unlock untested.

## Release identification for the README

North & South, U.S. NES, 1990. [GameFAQs release record](https://gamefaqs.gamespot.com/nes/587496-north-and-south/data) lists the U.S. Kemco issue in December 1990. [Arcade History](https://www.arcade-history.com/game/55409/north-and-south-model-nes-n5-usa) gives the ampersand spelling and NES-N5-USA designation. The local licensing sequence, campaign and field battle agree. No exact revision claimed. The campaign alternates map turns with real-time control of the three battlefield arms.
