# Gameplay research

Game: **Rollerball** (on-screen title "ROLLER BALL"), NES, US release.

| Fact | Value | Source / status |
|---|---|---|
| Published English title | Rollerball | https://en.wikipedia.org/wiki/Rollerball_(video_game); title screen confirmed locally |
| Genre | Pinball | same |
| Developer / publisher | HAL Laboratory; US label HAL America | Wikipedia; ROM text "copyright @1988 hal america inc" (file area bank 6 $B3E0) |
| US NES release | **February 1990** | Wikipedia article above; search listings (giantbomb.com releases, clz.com) agree. The ROM copyright says 1988, the Japanese release year (20 Dec 1988) |
| Other releases | MSX Japan 1984; NES Europe 1992 | Wikipedia |
| Staff | Producer Satoru Iwata, NES designer Makoto Kanai; music Hideki Kanazashi, Hiroaki Suga | Wikipedia; staff-roll text in ROM has nicknames consistent with this |
| Board | MMC1, 8x16K PRG, 4x8K CHR | https://datacrystal.tcrf.net/wiki/Rollerball; header |

Distinctive features (Wikipedia, with local confirmation noted):
- Skyscraper mode: 1-4 players alternate on a New York themed table four screens tall (confirmed: menu, screens index 0 top .. 3 bottom in $7B, PRG/CHR bank = index).
- Top screen: blimp and seven "SKY HIGH" sensors lit in random order ($064C target, $064D remaining); reward leads to bumper/bonus states ($BF = 00,01,20,21). Ball save/kickback, two-ball multiball.
- Second screen: Empire State Building spire and slot machine with rewards and penalties (static: reels $06C0-$06C5, evaluated at bank 1 $8D79).
- Lower screens: drop targets, bonus tally and multiplier (2x-5x), flipper shots back up, extra-ball lights.
- Match Play: two-player single-screen table; each player's points fall as hazards are hit. The US version shows a donkey where the Japanese version had a giraffe.

Controls (observed/code $EA06-$EAD9, $8F4A): d-pad = left flipper, A or B = right flipper, A = pull/release plunger (hold, then release), Start = menu advance, Select/arrows = menu cursor. In Match Play pad 1 and pad 2 each control their own pair.
Menu route: title -> Start -> SELECT GAME (Skyscraper / Match Play) -> HOW MANY PLAYERS (1-4) -> score board -> table. Start must be held about 24 frames because menu text drawing polls slowly.

There is no level sequence or ending in the design: play is for score and finishes at game over -> score board -> title. A staff roll plays in the title attract loop once a top score exists (code $A0AE-$A0C0, $A163).
strategywiki.org and nesguide.com refused automated access; not consulted.
