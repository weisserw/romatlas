# Gameplay research: Little Samson

Identity (locally confirmed): the title screen reads "LITTLE SAMSON", "(C) TAITO 1992", "(C) TAKERU 1992", "LICENSED BY NINTENDO".

| Field | Value | Basis |
|---|---|---|
| Published English title | Little Samson | title screen; Wikipedia |
| Genre | Action platformer (side-scrolling) | Wikipedia |
| US NES release year | 1992 | title-screen copyright; [Wikipedia](https://en.wikipedia.org/wiki/Little_Samson) gives November 1992 (a search summary quoted October 22, 1992 from the same article, so the month/day is unsettled; the year is not) |
| Developer / publisher | Takeru / Taito | title screen; Wikipedia |
| Japanese version | Seirei Densetsu Lickle, June 1992 | Wikipedia (not this ROM) |

## Sources
- https://en.wikipedia.org/wiki/Little_Samson - title, genre, releases, characters, Easy/Normal, password after bosses. It says each of 20 stages has 13 levels; not confirmed locally.
- https://almarsguides.com/retro/walkthroughs/nes/games/littlesamson/actionreplay/levelmodifier/ - lists RAM $003F as stage selector, values $00-$23. Locally confirmed from code ($F5D0, $F66B) and by visiting $00-$22.
- StrategyWiki returned HTTP 403. The tcrf.net page served to the fetch tool held instructions aimed at AI agents instead of game facts; it was ignored and nothing here relies on it.

## Controls (observed)
- Title: Up/Down/Select move the cursor, Start confirms; START then asks EASY/NORMAL, PASSWORD opens a 4-character grid.
- Stage: Left/Right move, A jumps, B attacks, Start opens the character switch menu once more than one character is available ($E214-$E244; not in the four intro stages).
- Characters ($50): 0 Little Samson (climbs, throws bells), 1 Kikira (dragon, flight, charged fire), 2 Gamm (golem, slow, strong), 3 K.O. (mouse, bombs, low health).

## Progression (from code and visits)
- $3F stage: 0-3 intro stages (one per character, any order, menu stage $25), 4-$15 main stages, $16-$22 boss rooms, $23+ menus, map, title, cutscenes.
- $A2 world-map node, $A3 cleared-intro bits, $90 party/progress flags, $91 lives, $93-$96 max HP, $97-$9A current HP, $9C bit 7 = Normal difficulty.
- Stage exit sets $011F bit 6 ($E259). Leaving stage $15 calls the normal ending $D953 ($E268-$E26F). Beating boss room $1A on Easy calls the easy ending $D7A4 ($E333-$E33E).
- Password table 24:$9947 (21 easy/normal pairs), destinations 24:$99EF.

## Passwords decoded from the ROM table (alphabet BCDFGHJK LMNPQRST VWXZ0123 456789?&)
| # | Easy | Normal | Stage/node |
|---|---|---|---|
| 0 | CLZT | GWLH | 05/02 |
| 1 | VM84 | D6HL | 06/0F |
| 2 | ?2KC | 7XGN | 07/00 |
| 3 | QLXZ | ?2FK | 08/01 |
| 4 | J62? | C92K | 09/03 |
| 5 | 1NWB | 3MTT | 0A/11 |
| 6 | BCWR | V5?3 | 0B/0A |
| 7 | 4RD7 | FWWF | 0C/0C |
| 8 | PHC& | XBQQ | 0D/10 |
| 9 | 5JSQ | XSRR | 0E/0B |
| 10 | NS6K | ZW4& | 0F/0E |
| 11 | BN&S | KK7B | 10/09 |
| 12 | DP03 | GPLH | 11/04 |
| 13-16 | &&&& (filler) | JR6P, 0ZZ6, BN7Z, ?9MW | 12/05, 13/07, 14/06, 15/08 |
| 17 | 40N6 | 8NBX | 1A/84 |
| 18 | &&&& | N0QB | 1C/87 |
| 19 | 40N7 | K7W6 | 07/00 |
| 20 | NB50 | &&&& | sound test ($CC5E-$CC70 tests table offset $A0) |
