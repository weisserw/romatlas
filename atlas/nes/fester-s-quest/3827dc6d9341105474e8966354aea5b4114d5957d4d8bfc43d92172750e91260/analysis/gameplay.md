# Gameplay research

Game identified locally from the title screen: **Uncle Fester's Quest: The Addams Family**
(Sunsoft, 1989, "Licensed by Nintendo of America" = US release), MMC1, 128 KiB PRG + 128 KiB CHR.
Captures: analysis/captures/round1/.

## External sources (round 1)

- https://en.wikipedia.org/wiki/Fester%27s_Quest (read via fetch agent, 2026-12-14). Unconfirmed
  hypotheses: overhead streets + sewers (needed to bypass street obstacles) + buildings with
  3D-hallway interiors; five buildings hold alien bosses (each gives a puzzle piece and refills
  items); family members (Thing x3, Wednesday, Gomez, Morticia, Grandmama, Pugsley) give
  items/weapons; Noose summons Lurch to clear enemies; after five bosses a final UFO boss.
  US release: bullets collide with walls (differs from EU).
- datacrystal page for the game returned 404. The tcrf.net page returned no game data and
  contained text addressed to automated agents; it was ignored and is not a usable source.
- No RAM map, Game Genie codes or walkthrough with routes were obtained.

## Locally confirmed (this ROM)

- Controls: D-pad moves; B fires the gun (Fester's shots are small sparks); Select opens the
  status/item screen (HEALTH, CLUE box, GUN/WHIP selector, BULB/KEY/NOOSE/VICE GRIP/POTION/
  INVISIBLE/MONEY/MISSILE/T.N.T counters); Start at the title opens a START/CONTINUE menu.
- Start position: street below a locked gate; left is blocked; the road continues right past a
  HOT DOGS stand to a north-south road. Frogs hop along the road.
- RAM shortcuts (artificial, see analysis/scenarios.json): $C5=2 boss fight, $C5=3 ending,
  $CB=0..3 with $C5=1 switches area type (street / dark sewer / grid maze / lit sewer).
- Not yet reached: house interiors (3D hallways), other bosses, item use. Next step: decode the
  $C9 mode handler ($CF27) and door/room variables instead of long blind walking.

## Correction from round 1 commentary (static code reading, 2026-12-14)

- The code opens the status/item screen with **Start** and uses **Select** for pause (fixed-bank
  main loop / UpdatePlayer, see commentary/source/game.asm). The earlier "Select opens the status
  screen" note above is superseded by this reading; not re-tested at runtime.
- RAM: $C9 BossViewFlag (boss-fight view active), $CA BossIndex (0 = final UFO boss, 1-5 house
  bosses), $04E6 LastBossDefeated, $04C8 LockOnState (missile lock-on). See commentary/notes/01-ram.txt.

## Round 1 redirect additions (tested on this ROM, artificial RAM edits)
- House bosses: BossIndex $CA = 1..5 plus GameModeRequest $C5 = 2 from the street enters the
  boss view for that house boss (confirmed, five distinct bosses; analysis/redirect/r1-a1/captures/bosses-1-5.png).
- House interiors are entered by using a key (UseKey $CF93) on a building door metatile ($6B/$09)
  in the street with ItemCounts+1 >= 2; HallBuildingIndex $0508 selects the building. Static only, untested.
