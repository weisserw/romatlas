# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Sesame Street Countdown

Local English opening, Hi Tech Expressions, 1991 copyright, Nintendo of America licensing and NTSC debugger support a US NES identification. Revision unconfirmed. [Instruction booklet, pages 4–22](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Sesame-Street-Countdown.pdf) suggested Hop vs Run, red-button world entry, wheel selection, matching digits and groups, bonus puzzles, Start/Select speech, eight worlds and the nighttime castle finale. No password needed or tested. Wrong matches deplete bats according to the booklet. No separate boss encounter identified.

[Routes and observations](scenarios.json) confirm horizontal mode selection, A/B, spinning digits, street scrolling, speech reader activity and jumping. Edited branches confirm worlds 4 and 8, bonus containers and finale followed by menu. Counts and speech contents were not independently transcribed. The bonus test produced the container game despite setting $0471=2, so do not assume it forces the equation game. Test $D543–$D55D if needed. No external source supplies map evidence.

### Release identification

The on-screen 1991 copyright precedes the US NES release in 1992. [Arcade History](https://www.arcade-history.com/game/55531/sesame-street-countdown-model-nes-85-usa) identifies the US cartridge and date. [MobyGames](https://www.mobygames.com/game/33496/sesame-street-countdown/) corroborates the title, year, movement modes and number matching.

### Commentary round 1

[EnterBonus and RollBonus](../commentary/source/game.asm#L7388) explain the artificial container result. $0471 bounds the roll, capped at three. Zero picks containers, one groups and two equations. Setting it to two therefore excludes equations on that call. [SetupEquation](../commentary/source/game.asm) takes the target into account when choosing addition or subtraction. These are static mechanics, with no new controller experiment.

### Redirect r1

From streetHop the marker path with range 3 reaches [addition](redirect/r1/plus.png) and changing goal $0455 to 2 reaches [subtraction](redirect/r1/draw.png). [Artificial routes](scenarios.json) include movement and action after setup. No solved puzzle or natural unlock claimed. Group adjustment, failure and remaining scenery variants deferred as described in the [handoff](redirect/r1/handoff.md).

### Pass-002 release check

[NesCartDB](https://nescartdb.com/profile/view/94/sesame-street-countdown) and [Arcade History](https://www.arcade-history.com/game/55531/sesame-street-countdown-model-nes-85-usa) support the English title Sesame Street Countdown and the 1992 US NES release. The retained description uses the movement choices and number matching documented above.
