# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · T&C II Thrilla's Surfari

English NES, [1991 LJN copyright](t260.png) and [title](intro4.png), likely US, exact revision unconfirmed. The [NES manual](https://www.digitpress.com/library/manuals/nes/T%26C%20II%20-%20Thrilla%27s%20Surfari.pdf) describes skating, surfing, shark controls, A throws and Start pause, first rhino and third scorpion. [MobyGames](https://www.mobygames.com/game/34906/town-country-surf-designs-ii-thrillas-surfari/) suggests seven worlds with 4/5 stages. Level captions and dispatch records agree. [GameFAQs](https://gamefaqs.gamespot.com/nes/587721-tc-surf-designs-thrillas-surfari/cheats) suggests title Left Up Right Up Right Down A and a 1-3 river warp. Code tested at frame 402, $0C became FF, [card](debug.png) shows five lives. Warp untested.

[Local experiments](scenarios.json) show Start advancing title/intro/level cards, jungle movement with Right and A, [rhino](boss4.png), [scorpion](boss15.png), [shark](boss10.png), [shell game](bonus2.png), [lava](visit38.png) and [beach ending](epilogue.png). Later routes use RAM edits and do not demonstrate normal arrival. From 1-1 card set $04 to desired stage before Start, or from plane set it to 39 decimal before Start for reunion. $07 supplies coconuts to mode 3.

### US edition and README

The headerless payload SHA-1 eb86ceeff011b93a81630b0d5118876581bfc72b matches the [US cartridge entry](https://openretro.org/game/4b82d113-b000-441e-8ac4-dceac11115b6/edit). The README uses the expanded English title Town & Country Surf Designs II: Thrilla's Surfari from [MobyGames](https://www.mobygames.com/game/34906/town-country-surf-designs-ii-thrillas-surfari/) and [The Legend of NES](https://www.thelegendofnes.com/licensed-games/t-licensed-games). Both date release to 1992, consistent with [NesCartDB](https://nescartdb.com/profile/view/2840/tc-surf-designs-2-thrillas-surfari) under the abbreviated title. The earlier copyright screen dates the copyright.
