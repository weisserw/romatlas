# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001

Title frame shows Impossible Mission II ©1989 Epyx. Likely US AVE NINA-001 per [cartridge profile](https://nescartdb.com/profile/view/1081/impossible-mission-ii) and mapper 34 with 64 KiB CHR. Revision uncertain. [Mellonius NES walkthrough](https://gamefaqs.gamespot.com/nes/587352-impossible-mission-ii/faqs/28976) suggests eight towers, elevator travel via Up/Down, external inventory interface on B, A for jumps or equipped explosives when crouching and item use at terminals. Elevator and movement confirmed, item use untested. Local [routes](scenarios.json) confirm title Start, robot rooms, and score/name screen after artificial endgame. No standalone boss or built-in password established. Treat the debug $3F path as an internal hypothesis only.

## Redirect r1

[Ordinary tower replay](redirect/r1/retry.txt) confirms B opens an external tape and code interface, Right moves its cursor. See [before](redirect/r1/inv65.png) and [after](redirect/r1/inv30.png). No item consumption established.

## Release and objective cross-check

The combined PRG and CHR CRC32 of 92A3D007 agrees with the [US AVE cartridge record](https://nescartdb.com/profile/view/1081/impossible-mission-ii) for 1989. [NES credits](https://www.mobygames.com/game/2964/impossible-mission-ii/credits/nes/) corroborate the title Impossible Mission II and year. The [NES manual](https://www.digitpress.com/library/manuals/nes/Impossible%20Mission%20II%20v1.pdf#page=2) describes retrieving music from safes and assembling a melody for the central elevator. The [replays](scenarios.json) exercised the inventory screen and an artificial endgame. They do not demonstrate a natural solution to the musical puzzle.

## Pass 003 · Public description

The [NES release list](https://www.mobygames.com/game/2964/impossible-mission-ii/releases/nes/) distinguishes the US American Video Entertainment release in 1989 from the later 1991 edition. The profile keeps the title Impossible Mission II and describes the musical lock from the [manual objectives](https://www.digitpress.com/library/manuals/nes/Impossible%20Mission%20II%20v1.pdf#page=2).
