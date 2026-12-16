# Gameplay research

At initialization no research had been performed. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — Magician

Title capture [boot](r1/boot.png) identifies Eurocom Magician. The coordinator
matched [NES-XD-USA](https://nescartdb.com/profile/view/1272/magician), February
1991, by PRG CRC32 7A4D4EAF, CHR 8AA188C2, combined 91E2E863. This ROM displays
1990 copyright. Tested on the NTSC MMC3 adapter.

[Matrix Picks](https://matrixpicks.com/games/nes/magician/cheats/) suggests $51 as
level selector. Confirmed a specific pre-increment use at the Merlwood map,
not general arbitrary warping. [Video Games 101](https://www.youtube.com/watch?v=Kp3BWWMXApo)
lists Abadon as final boss and an ending. [1UPheart](https://1upheart.com/nes/magician/)
suggests movement, two action controls and Select for the backpack. Local checks
confirm Right for travel and Select for the inventory with resources, items,
spell slots and status. No precise action-button assignment inferred from the
web keyboard layout. Right in inventory changes the selected item. Up and A
near town displayed an empty-hand/no-conversation message. Spellcasting and
shop purchases remain unconfirmed. Press Start at frame 130, wait through map
text and enter town per [replay](scenarios.json). Tested later points include
the dark Caverns, Tower entrance, moonlit Tower Top boss, victory return and
the mountain epilogue. Those visits use state edits. They establish no normal
completion route. No password or Game Genie edits used. The area-name stream
at physical $1C35E names Town, Wilderness, Lake, Forest, Caverns, Dungeon,
Castle, Tower, Tower Top and Completed.

## Public description evidence

The retail chip match above and [US release listing](https://gamefaqs.gamespot.com/nes/587434-magician/data)
support the 1991 US NES date. The [spell list](https://gamefaqs.gamespot.com/nes/587434-magician/faqs/7134)
and [gameplay overview](https://en.wikipedia.org/wiki/Magician_%28video_game%29)
describe assembling magic words from sounds and managing food and water in
this side-scrolling action RPG. These guide details describe play. The local
inventory and initialization support distinct supply meters, but this run
did not establish a complete spell transcription sequence.
