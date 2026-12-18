# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 · Gremlins 2, The New Batch

Local title, Sunsoft 1990, PRG/CHR CRC32 EDDD580B / 59C28B7F and combined 0ED96F42 match the [US licensed October 1990 cartridge](https://nescartdb.com/profile/view/336/gremlins-2-the-new-batch) checked by the coordinator. No finer revision assumed.

[RetroMaggedon](https://retromaggedon.com/index.php/gremlins-2-the-new-batch-nes-passwords/) suggests Down then Start, vertical letter selection, horizontal cursor and A to submit. Its NES list for 1-2 through 5-1 gives BVKF, DXNH, CGMW, NJTD, ZFPJ, SHMC, VLBB, NXRD. [GameFAQs](https://gamefaqs.gamespot.com/nes/587319-gremlins-2-the-new-batch/cheats) also identifies NXRD. These match the ROM tile records using $80=A. Only NXRD was entered and accepted. Right advances the cursor, Up decrements with wrap, Down increments. The guide's Left instruction is unnecessary to advance. Letters reside at $03E0..3, cursor at $3C, checked at $8B92 in bank 4. $CA35 converts selectors to paired stage offsets.

[Scenarios](scenarios.json) record Start to an opening cage scene, Start through it to stage play, directional movement, A and B action inputs, scrolling hazards, a small enemy, password selection and Stage 5-1. Combined input tests do not isolate every button function. RAM shortcuts in [notes](pass1/notes.md) reached additional rooms, transforming enemies, flying figures, the spider encounter and closing scenes. Other codes, side rooms and any eventual staff roll remain untested.

### US edition and public description

The published title is Gremlins 2: The New Batch. [GameFAQs release data](https://gamefaqs.gamespot.com/nes/587319-gremlins-2-the-new-batch/data) agrees with the licensed cartridge listing above on the 1990 US NES release. The overhead view in the [Stage 5-1 capture](pass1/accepted.png) and jumping mechanics distinguish the NES action platformer. The [NES manual, shop screen and items](https://www.digitpress.com/library/manuals/nes/Gremlins%202.pdf#page=9) describes exchanging crystal balls at Mr. Wing’s shop. This feature is documented independently of the routes tested here.

## Pass 001 commentary cross-check

With $80 representing A, the [nine records](../commentary/source/game.asm#L4688) decode to GBQK, BVKF, DXNH, CGMW, NJTD, ZFPJ, SHMC, VLBB and NXRD. The eight later records match the list above. The first ordinal selects the ordinary opening path. Only NXRD has a confirmed input route. No additional passwords were tested during commentary.

## Redirect 1 · pass-001

Artificial event $CD=$80 reached the [shop](redirect/r01/shop.png) and accepted A, Right, A. $85 reached [GAME OVER](redirect/r01/continue.png) with GBQK and Start faded it. [Staff credits](redirect/r01/page0.png) followed the prior closing route without Start. A separate accelerated transition reached [END](redirect/r01/lastPage.png) and the [SUNSOFT hold](redirect/r01/finalHold.png). See [scenarios](scenarios.json) and [evidence](redirect/r01/handoff.md) for precise edits, contexts and limitations.
