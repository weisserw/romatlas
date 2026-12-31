# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1 · Super Cars (USA)

Electro Brain/Gremlin title text and unheadered PRG CRC32 419461D0 match NES-6S-0 at https://nescartdb.com/profile/view/1033/super-cars (US UNROM). NES booklet https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Super-Cars-Game-Manual.pdf suggests top three to advance, nine circuits selectable in any order, higher class codes, B for gas and A with up/down for missiles. Damage and fuel can end play. Prize amounts, missiles and qualification threshold remain untested.

[Scenarios](scenarios.json) confirm Start twice after intro, steer hand with directions, A to open sales, garage, model specs or choose circuit. Race uses B with steering and Start pause. Three classes, $04DE, have nine selection marks $04DF..E7 each. The game tests them after results. Setting color cells $0200..0F from the second bank-5 pattern led through its own match handler to class 3. Selecting track 9 initializes a distinct circuit. Forcing success $78=5 and a full set of marks reached the trophy screen, class 1 instead shows the next code. $78=1 showed crash loss. See [investigation](investigation.md) for artificial scope. No evidence of separate bosses, credits or bonus stages.

## Public title and release check

The 128 KiB PRG CRC32 419461D0 matches the [NesCartDB cartridge record](https://nescartdb.com/profile/view/1033/super-cars) for Super Cars, released in February 1991. [MobyGames releases](https://www.mobygames.com/game/12839/super-cars/releases/) also lists the Electro Brain US NES release in 1991. The title screen's 1990 copyright predates this release. The [NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Super-Cars-Game-Manual.pdf#page=4) describes the racing season, repairs and missile purchases. The README uses these documented features. Only the garage visit itself is claimed from the recorded route.
