# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1
Internal title reads Nigel Mansell's World Championship Challenge, Gremlin 1993, GameTek logo. Likely US NES Nigel Mansell's World Championship Racing per coordinator cross-check https://gamehacking.org/game/30411 (local CRC32 4751A751 excluding header). Revision uncertain. https://gridvids.com/nintendocomplete/nigel-mansell-s-world-championship-challenge-nes-playthrough describes qualifying, tire wear and retirement, practice, Improve with Mansell and seasonal standings. These suggested trying race selection and end standings. No confirmed external shortcut used.

Local test in scenarios.json confirms Start for title, name, single circuit, track, information and setup menus. Down selects a lower option at the setup/qualify/race menu. Hold A and steer on the road. Start pauses. $05F2 is zero-based track as shown by $8A7E control code in 16 KiB bank 5 and indexed map sources in bank 1. $0508 holds menu cursor ($70/$98/$C0) at $8EBA. $1C selects scene, $40 triggers reload in the $C190 loop. Direct RAM tests confirm trophy, standings, language and password screens separately. Password validity, tire failure and genuine season completion remain untested.

Published US NES title and 1993 release cross-checked against https://www.thelegendofnes.com/licensed-games/n-licensed-games and https://gamefaqs.gamespot.com/snes/588531-nigel-mansells-world-championship-racing/data (US NES-NC row). NES setup and weather screens documented at https://www.mobygames.com/game/14681/nigel-mansells-world-championship-racing/screenshots/nes/ corroborate the circuit and setup route.

## Redirect R1a

Five artificial branches from final race snapshot last are in scenarios.json, with exact inputs in [probe](redirect/R1a/probe.py) and [advance](redirect/R1a/advance.py). To enter pit scene 8 set step 7, lateral $66, speed zero and completed laps 1, press Right two frames. Select then Start triggers tire change. The alternate mode flag permitted continued driving without a confirmed unique lesson. For last race with season enabled the standings returned to the menu until driver zero had the highest points. Setting $03B9 to 100 and the corresponding hundreds digit $0384 to 1 before the finish led from podium to first in the standings to [world champion](redirect/R1a/win4.png). These observations establish edited transitions only.
