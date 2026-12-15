# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — Mad Max, NES

Local title shows Mindscape, copyright 1990 and Nintendo of America licensing. Treat as the US NES release, exact revision unconfirmed. [Pluvius's NES guide](https://gamefaqs.gamespot.com/nes/587428-mad-max-1990/faqs/36967) and the [NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Mad-Max-Game-Manual.pdf#page=6) suggested alternating road and arena stages, the final duel, Select inventory and combined inputs for jumping/ducking. [Password reference](https://cah4e3.shedevr.org.ru/cheatsbase_m.php) and [cheat listing](https://gamefaqs.gamespot.com/nes/587428-mad-max-1990/cheats) motivated checking the local selector. The ROM's $FED5 holds MMAX, WAST, BLAS, MAEL and HUMU. $83A7 compares four entered characters, increasing $0584 to unlock menu rows. Password typing untested. $0583 is zero-based selection with even road and odd arena entries. The final arena transition clears this byte after the last arena.

Title and story respond to Start and A. Verified Road War 1 driving, Select inventory and stage selection. Artificial visits confirmed alternate terrain on Road War 3, the shop's repair options, on-foot movement, Arena 3, a final-battle announcement, the duel and a car illustration with closing text. The [routes](scenarios.json) show which inputs and edits were combined. No claim about naturally winning, collecting prerequisites or completing every level.

## Release and README check

The local title and level names agree with the [US release listing for Mad Max](https://www.vgmpf.com/Wiki/index.php?title=Mad_Max_%28NES%29), which identifies the NES action game and its 1990 US release. The [NES walkthrough](https://gamefaqs.gamespot.com/nes/587428-mad-max-1990/faqs/36967) describes trading food and water for arena entry. The recorded routes confirm driving, walking, the shop and the arena separately. They do not demonstrate a completed pass purchase.

The [NesCartDB cartridge record](https://nescartdb.com/profile/view/1036/mad-max) identifies Mad Max as NES-3M-USA, released in the United States in July 1990. The [National Film and Sound Archive of Australia](https://www.nfsa.gov.au/collection/item/mad-max-nes-game) independently dates the licensed NES game to 1990. The retained description uses the year.
