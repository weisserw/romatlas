# Gameplay research

## Identification
- **Title:** LIFE FORCE (title screen, and ASCII "LIFE" / "FORCE" at 7:FFE6). Konami; on-screen "TM AND (C) 1988 KONAMI INDUSTRY CO.,LTD. LICENSED BY NINTEND[O] OF AMERICA INC." Confirmed locally: US release build.
- **Platform/board:** NES, mapper 2 (UxROM), 128 KiB PRG, CHR RAM. Trailer text "RD011" at 7:FFD8.
- **Genre:** scrolling shooter (shoot 'em up), alternating horizontal and vertical stages, 1-2 players simultaneous. NES version of the arcade game Salamander.
- **US NES release year: 1988 (August 1988).** Sources agree:
  - https://videogamegeek.com/videogame/72487/life-force (North American NES edition 1988-08-01, Konami)
  - https://www.timeextension.com/games/nes/life_force (NES, Aug 1988)
  - Consistent with the 1988 copyright on the title screen.
  - A later search agreed on August 1988 (NES Guide: https://nesguide.com/games/life-force ; TCRF gives August 26, VideoGameGeek August 1, so the day is uncertain).
  - All were read as search-result excerpts, not full pages.

## Sourced instructions (hypotheses until confirmed)
- 30-lives code at the title: Up Up Down Down Left Right Left Right B A Start.
  https://gamicus.fandom.com/wiki/Life_Force/Codes . TCRF (https://new.tcrf.net/Life_Force_(NES)) says Left/Right are ignored
  and that the power meter disappears before some bosses; an Action Replay code sets 07EF=01 for 30 lives.
- Six stages, final enemy Zelos: https://strategywiki.org/wiki/Life_Force/Table_of_Contents , https://www.nintendolife.com/reviews/nes/life_force
- Limits: direct fetches of TCRF (DNS failure) and StrategyWiki (HTTP 403) failed; only search excerpts were available.

## Confirmed locally
- B fires, A selects the highlighted power-up (corrected in the commentary phase: PadHeld bit $40 = B fires a shot, bit $80 = A uses the meter; also seen in the auxiliary emulator); meter items seen: SPEED, LASER, RIPPLE, OPTION. Start pauses ($24).
- Odd stages (1,3,5) scroll horizontally, even stages (2,4,6) vertically ($40 = stage & 1, zero-based $30).
- 30-lives code works: HUD shows 29 in reserve and $07EF=1 (auxiliary-emulator run).
- Attract mode cycles three recorded-input demos (stages 1,2,3) from 7:F892.
- Bosses seen: stage 2 mechanical ship with rotating arms, 3 dragon, 4 skull, 5 pharaoh head, 6 Zelos (red sphere and serpent) then a high-speed escape. Stage 1: a brain with two arms, destroyed in redirect attempt R1-A2. Stage ends set $4E; whether each boss was killed or timed out was not separated.
- $07DF counts Zelos encounter stages (incremented at 5:AF66, 5:B050 and 5:9B52). If it is below 3 when stage 6 ends (Zelos timed out rather than killed), 7:FCC9 sends the player back to stage 4.
- Stage 5 has 26 invisible spots (type $51, pages 22-28) that drop a power capsule when shot; those with ObjDrop bit 2 exist only in the first loop.
- $31 counts loops up to 2. The ending is the same star field and KONAMI logo after each loop; no staff credits were seen.

## RAM map used for shortcuts
| Address | Meaning |
|---|---|
| $18 | game mode (1 title, 2 demo, 5 play) |
| $2C | play substate (0 load, 3 play, 4 stage advance, 5-6 game over/continue, 7-8 ending) |
| $30 / $31 | stage 0-5 / loop |
| $34,$35 | lives P1/P2 |
| $44,$4A | scroll page / map screen index |
| $4E | nonzero = stage cleared |
| $70,$71 | player state (6 = out) |
| $78,$79 | power meter cursor |
| $84,$85 | invulnerability timers |
| $07DF | Zelos defeat progress; >= 3 is required for the ending |
| $0384,X | object state, X=0-16 |

Stage select: write $30=n with $2C=0 during mode 5. Recipes and results: analysis/scenarios.json.
