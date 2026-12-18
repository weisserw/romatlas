# Gameplay research

Identity: **Gun-Nac** (US release). On-ROM evidence: title screen "1990 (c) TOKYO SHOSEKI /
PROGRAMED BY COMPILE / PRESENTED BY NEXOFT CORP. / LICENSED BY NINTENDO OF AMERICA INC."
(text at CPU 0/1:$91xx), "GUN-NAC CONTROL ROOM", and build stamp "1990-12-17 USA" at $FF00.

- Published US title: Gun-Nac. Genre: vertically scrolling shooter (shoot 'em up).
- Release year: Japan 5 Oct 1990; North America September 1991 (Wikipedia).
- Publisher: Japan Tonkin House (Tokyo Shoseki label). US: the ROM itself says Nexoft Corp.;
  Wikipedia says ASCII Corporation (Nexoft was ASCII's US arm). The ROM text is authoritative here.

## Sources (web, consulted 2026-12-16)

- https://en.wikipedia.org/wiki/Gun-Nac : title, dates, developer, eight areas, five weapons, four bombs;
  says the US version removed the first phase of the last boss (unconfirmed locally).
- https://www.hardcoregaming101.net/gun-nac/ : Wing absorbs a hit, shop between stages, CONFIG.SYS options
  (sprite priority, ricochet), US graphic changes, removed cut scenes.
- https://almarsguides.com/retro/walkthroughs/nes/games/gunnac/actionreplay/ : RAM cheats
  $018D lives, $01BE debug invincibility, $018F bombs, $003C turbo, $0189 ship speed, $0036/$0037 spread.
- https://tcrf.net/Gun-Nac_(NES) : the fetch returned no article, only anti-bot text; nothing was used from it.
- A web-search summary attributed "hold Up+Start on the Nexoft logo shows the ending" to TCRF. Locally, code at
  0:$8E43 tests Up+Start ($18 == $18) but only when the $FFF9 byte is nonzero; it is zero in this ROM, so static evidence
  does not support that shortcut for this image. Not tested.

## Local facts (from this ROM; static unless noted)

- Pads: $18 held, $16 newly pressed. Bits: A $80, B $40, Select $20, Start $10, Up 8, Down 4, Left 2, Right 1.
- Select cycles ship speed ($0189), B fires, A drops a bomb, Start pauses.
- Holding A+B when the Nexoft logo starts opens CONFIG.SYS (0:$8DEB -> 0:$929E). Holding A+B during the story's hidden check
  sets $F2, which reveals the NON-DEATH option ($01BE).
- $0180 stage (1-8, 9 = ending), $018D lives, $018E money, $018F bombs, $0190 bomb type, $33 weapon level, $34 weapon,
  $3C turbo rank, $4C difficulty (0-3), $4D computed rank, $26 bit7 attract mode, $26 bit4 stage clear.
- Shop: weapon $10, turbo $6, area bomb $4. A hidden pad combination at shop entry changes money (0:$9C6B). Not tested.

## Observed in play (2026-12-16; artificial patches listed in scenarios.json)

- All eight areas were played in order, each advancing to the next stage (the "AREA-n CLEAR" text was captured for several of them) and followed by the shop, then the ending and credits.
- The continue screen restarts the same stage at the shop with money reset; choosing GAME OVER returns to the opening.
- The attract demo starts after the title times out and shows GAME OVER text while the demo runs.

## Confirmed in redirect round 1 (inputs only unless marked)

- Holding Select+Left during the first shop welcome gives 10 money units and opens the shop. This replaces "Not tested" above.
- Holding A+B at the story's hidden check shows "DEATH & NON-DEATH FREE SELECT MODE OK!". The sixth CONFIG.SYS row then offers
  NON-DEATH, which keeps the ship alive.
- Up+Start on the logo has no effect in this image.
- Area themes as seen in pictures (artificial state): 1 moon and rabbits, 2 fire, 3 water, 4 wood and paper, 5 money, 6 pottery,
  7 sun and moon, 8 machine base.

## Added in redirect round 2 (artificial runs unless marked)

- Bomb types 0 to 3 use their own tiles: character bank $64 for type 0, $61 for 1 and 2, $63 for 3.
- Area 2 has winged craft, eye-shaped and clawed enemies, rocket fireworks and burning rings; its second boss is a seated yellow giant that scatters small flames.
- Area 3 has small octopuses that sleep on the ground and wake in the upper part of the screen. Area 7 has framed orbs and flaming suns.
- On a continue, score, money, weapon, ship speed and bomb type are reset. Turbo power stays, and bombs left for later areas are halved (static).
- The attract mode picks weapon and level at random; its random bomb type is overwritten with type 0 (static).

## Release year check (2026-12-17)

- North American release September 1991 also given by https://nesguide.com/games/gun-nac/ and https://nescartdb.com/profile/view/1219/gun-nac
  (the latter names Nexoft as publisher; others name ASCII). The build stamp 1990-12-17 in the ROM is consistent with that.
