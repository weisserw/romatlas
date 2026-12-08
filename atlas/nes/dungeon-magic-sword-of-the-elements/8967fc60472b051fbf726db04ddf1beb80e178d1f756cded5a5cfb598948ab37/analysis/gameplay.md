# Gameplay research

Game identified from the title screen: *Dungeon Magic: Sword of the Elements* (Taito 1989/1990, programmed by
Natsume), NTSC US, MMC1 with battery.

## External sources (round 1)

Attempted: GameFAQs FAQ index and StrategyWiki page (both HTTP 403), nesfiles.com (no entry). No guide was
obtained; all facts below are local observations from this ROM (round-1 disassembly), not sourced claims.

## Locally confirmed controls and mechanics

- Title (state $02=1, ~frames 200-245 after power-on): START opens menu "BEGIN A NEW ADVENTURE" (state 3);
  START again begins the game (state 4). If no input, the attract story intro (state 2) runs (~3000 frames,
  input not polled) and returns to the title.
- Field: first-person view. Up = step forward, Left/Right = turn, A = talk/read/act (signs, NPCs),
  START = command icon row (weapons & armor/FIGHT, items, spells, ?, camp); Right moves between icons; B backs out.
- Starting town is Granville; an NPC gives a compass. Food/water start empty; walking outdoors drains HP
  (HP at $DC) until death ("YOUR LIFE IS OVER" / "EVIL WINS AGAIN").
- Random monster encounters outdoors switch the panel to FIGHT.
- Ending (state $02=5): wizard/princess portrait with ending text, then a river scene with a "Fin" plaque.

## Shortcuts (artificial; see analysis/scenarios.json)

- Leave town: from a town snapshot write $95=$10, $03=$10, $11=$00 (area initializer $D90B) -> forest.
- Ending: write $02=5, $03=0 from any in-game state -> full ending sequence.
- Survive outdoors: rewrite $DC (current HP) each step.
- Unresolved: selecting a specific area/town/dungeon (lead L-003); PRG-RAM save area ($6000-) cannot be
  written by the debugger.
