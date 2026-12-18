# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — HeroQuest, English NES prototype

The local title credits Gremlin and 1991 rights holders. [Prototype catalog](https://hiddenpalace.org/HeroQuest_%28Aug_21%2C_1992_prototype%29) and [other German build](https://hiddenpalace.org/HeroQuest_%28May_5%2C_1992_prototype%29) indicate multiple unreleased revisions. No exact build/region match or actionable NES controls guide established. Used local NTSC display, RAM and disassembly for all controls and progression.

[Routes](scenarios.json) confirm Start, one/two character and password choices, accelerated directional cursor, A inside a rectangle. At $8AE7 the menu index $07 chooses rectangles, with cursor at $0502/$0510. Select a hero, click letter and END, advance narrative and choose the left card. Quests use $0F indices 0–13 then 14–23 through More Quests. Access test $862C compares $12, initially $FF here. Players have map coordinates $75/$78, with $13 requesting redraw. Use $06F1=1 then $070F=1 in the single Barbarian dungeon to simulate victory and escape in quests 13 or 23. $90D7 and $914F set the objective normally under different conditions. Final quest actor list at physical $FC49 ends with (13,9,type 11). Court arrival confirmed after placing hero beside it. Natural quest victory, password syntax, other classes and separate credits unverified.

## Publication status

[Developer interview with Chris Shrigley](https://www.retrovideogamer.co.uk/rvg-interviews-chris-shrigley/) and [the British prototype record](https://hiddenpalace.org/HeroQuest_%28Aug_21%2C_1992_prototype%29) support the unreleased NES status and the title HeroQuest. Neither a copyright notice nor a prototype label dates a US retail release. No release year or specific dump revision is assigned here.

## Credits route from the editorial review

[Static evidence and proposed experiment](../commentary/editorial-audit.md#credits-route-for-the-next-bounded-gameplay-check). On the title, hold controller 1 Right+Select+A+B together. The branch at CPU $B365 enters $B7B5 in pair 0/1, which draws programming, art and music credits from eight packed text offsets. Release all before a fresh A or Start. Static prediction pending runtime confirmation in the next check.

## Title credits confirmed · pass-001

[Local test](redirect/r1-credits/review.md) supersedes the earlier separate credits uncertainty. Hold Select+A+B+Right together at title, then release. Start or A returns to title. This shortcut uses normal inputs and is separate from the campaign endings.
