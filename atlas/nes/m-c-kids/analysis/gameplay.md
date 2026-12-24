# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — M.C. Kids, US NES

Local headerless CRC32 B0EBF3DB (PRG 6C15F90E, CHR 32AF2F1B) matches [NES-4Q-USA](https://nescartdb.com/profile/view/1127/mc-kids) per coordinator identity check and [US combined CRC](https://gamehacking.org/game/30146). PRG names and publisher text corroborate the US cartridge. No further board or print revision inferred.

[US manual transcription](https://www.world-of-nintendo.com/manuals/nes/mc_kids.shtml) describes a playable player-count screen, left/Start for single player, right for two. Jump at the switch to change characters. A jumps or enters an arch, B picks up/throws, down+B lifts from below, Start pauses, Select while paused aborts. The map gates later levels on completed exits and worlds on returned puzzle cards. The manual informed Start, map, jump and abort trials. Local [routes](scenarios.json) confirm Start at the choice screen, story progression, dialogue, map movement, level entry, jumping, pause and restart. The right-hand route, card thresholds after world one, and completing the game without edits remain untested.

The [Data Crystal ROM map](https://datacrystal.tcrf.net/wiki/M.C._Kids/ROM_map) search excerpt suggested $254C for layout low bytes, $2801 for stage text and $3F714 for ending data. Full wiki retrieval unavailable. All three are supported locally by addressing, ROM structure or screen output. The stage and transition edits below derive from this ROM. No ROM changes, external assets or cheat patches used.

Map node $06DE selects a name and internal scene through $A77F in bank 1. After a stage returns, the $06DB ending flag at $DA35 routes to $4B, then $5B. Set $06DF to leave the loop via $DE09. Shortcuts reaching these scenes do not establish a successful boss defeat. See scenarios for exact start states, budget and captures.

## Redirect 1 — Magic Cave encounter

The earlier rail test stopped near the first emitter. The [decoded scene 57 layout](redirect/r01-returns/results.txt) places type $4B at column 25, row 1 and type $59 at column 74, row 7. [Setup](../commentary/reading-after.asm#L21779-L21796) copies the spawn cell before the [camera and player coordinates](../commentary/reading-after.asm#L10561-L10602) are initialized. Writing $041C/$041D during this interval sets up the camera and actors together. [Reproduction](redirect/r01-returns/phase.py) and [selected accepted instruction contexts](redirect/r01-returns/phase.txt) establish the bank 11 encounter initialization and first $0F wave after an artificial spawn. The subsequent phase shortcut skips the waves. [Interaction](../commentary/reading-after.asm#L6125-L6136) requires TypeParam 2 and the player link before storing TouchSlot. [Pickup](../commentary/reading-after.asm#L12775-L12802) checks for type $59 and sets EndingFlag, leading to the previously sampled [ending transition](../commentary/reading-after.asm#L21855-L21867). These observations are local to the same cartridge. They do not constitute an unassisted playthrough.

## Release identification

The matching [US cartridge](https://nescartdb.com/profile/view/1127/mc-kids) and [NES release record](https://www.mobygames.com/game/12794/mc-kids/releases/nes/) identify the US release as 1992. The [gameplay description](https://en.wikipedia.org/wiki/M.C._Kids) supports the gravity reversal feature in the public summary. This description makes no claim of an observed gravity reversal in the saved routes.

The [US licensed NES list](https://www.thelegendofnes.com/licensed-games/m-licensed-games) also lists M.C. Kids for 1992. Its NES game code agrees with the [US checksum record](https://gamehacking.org/game/30146). The public description uses the year only.
