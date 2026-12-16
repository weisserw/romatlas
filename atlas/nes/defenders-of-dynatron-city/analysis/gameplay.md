# Gameplay research

## Identification
Title screen and credits in this ROM: "DEFENDERS OF DYNATRON CITY", published by JVC Musical Industries,
designed and developed by Lucasfilm Games, (c) 1991 (observed locally, round 1).

## Sources (round 1)
- Web search (standard) found only general descriptions: side-scrolling action with six heroes, pseudo-open
  world/exploration (Wikipedia/TASVideos/MobyGames summaries). Not confirmed locally beyond what is noted below.
- https://almarsguides.com/retro/walkthroughs/nes/games/DefendersOfDynatronCity/ is only an index (controls,
  Game Genie/Action Replay pages not fetched). Useful next: its "Controller Layout" page and a TAS movie for routes.

## Locally confirmed (round 1)
- Title -> [start] -> hero select (Jet Headstrong first; [select] cycles, e.g. Radium Dog; [start] picks).
- Newspaper "ROBOT RAMPAGE" -> [a]; chapter card "CHAPTER ONE / CRIME IN THE STREETS" (goal: destroy all robots in
  the streets, collect interior items, destroy the blimp, collect supercharger) -> [start].
- Chapter 1 street scrolls right past DOC building and High School to the Mega Mall, where scrolling stops.
- [select] in play opens a menu: four hero portraits, MAP, SUPERCHARGERS, CASH 0.00; [right]+[a] switches hero;
  [start] closes. [up] moves to the sidewalk; up+a shows "YOU ARE ON C STREET".
- Unconfirmed: how to enter buildings or defeat robots; chapter variable; HUD counter (starts 1200, decreases slowly).

## Round 2 disassembly notes (2026-12-02)
- Tested: page $82 leads to level $10 (factory), page $87 to level $02 (street) on this ROM; direct level patch lvl($3D) shows
  "YOU ARE IN THE SEWERS" (mode 1); lvl($45) interior is garbled by direct patch (use a door route); level $07 (mode 5 roster)
  returns to street $1E. Blimp fight needs holding [left] until camera 0 (S14) before attacking. Confirmed status: tested on this ROM.
