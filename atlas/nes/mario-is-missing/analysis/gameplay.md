# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — Mario is Missing! (English NES, revision unverified)

The [copyright frame](d1/t100.png) identifies the 1993 game. The [NES manual transcript](https://manuals.plus/m/db8cf7cd25ec9b22896f99ffdd67ce2b4f7fd7c7dc21f08d687dc9ff4b8d49d4) and [Daniel Engel's NES guide](https://gamefaqs.gamespot.com/nes/563440-mario-is-missing/faqs/17166) suggested the door, pipe and city progression. Seven doors give two destinations apiece. The guide lists RHLWQ6 for 13 cities and RHVWQF for all cities. Neither password was entered. The [cheats list](https://gamefaqs.gamespot.com/nes/563440-mario-is-missing/cheats) mixes versions, so seven-character and L/R shortcuts were excluded. City 13 as Beijing follows the guide order and remains tentative.

Locally confirmed with ordinary input in [scenarios](scenarios.json). Start in the first title animation did not immediately open the menu. Wait for the second publisher cycle (nat3), then press Start to enter nat4. Down and Start open Continue (password), Start from the default begins the exterior scene (newgame). Right moves, A jumps, Up opens a castle door at the right position and Down works over a pipe. The right pipe requires $0650 in $BC–$C3 and $0668=$AF at $D970. See street3 then naturalCity. An early Down press missed. The artificial city routes show different backgrounds, a walking NPC, and Start followed by Right and A opening a fax from the mayor (toolchoice). Select alone did not show a map.

For shortcuts use the saved m1005 or castle snapshots. $04CD is an even scene offset, $0473 is a city index, $049C–$04A9 hold city completion, $05CA advances the castle encounter. The fixed $EC96 path selects pair 0, clears scene state and transfers via $B82D to $B876 which reloads the saved stack, so the previous call chain is discarded. Use only at a main-thread wait and after the stack anchor has been initialized. The $0C scene with fourteen completed flags and castle position near $0478 triggered the final encounter (boss3, boss4). Scene $34 initialized the THANK YOU screen (terminal). This bypass did not demonstrate a natural victory or valid score.

## Public description check

The [NES listing](https://gamefaqs.gamespot.com/nes/563440-mario-is-missing) and the NES-MQ-USA entry in the [cross-platform release table](https://gamefaqs.gamespot.com/snes/588464-mario-is-missing/data) identify Mario Is Missing! as a 1993 US NES educational game. The [curator description](https://www.mariowiki.com/Curator) and the local HandleAnswer and ConsumeInventoryItem paths support the landmark quiz mechanic. These checks concern the published game and do not establish a particular cartridge revision.
