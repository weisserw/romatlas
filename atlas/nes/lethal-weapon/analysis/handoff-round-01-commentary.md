# Handoff: round 1 commentary

Scope: all classified source, physical 0-262159, 587 regions and 279 code units. No range remains.
Input checkpoint: round 1 (maps/current.json); maps, analysis state and toolkit unchanged.

## Readability
Every routine has a descriptive name and a purpose comment, with the mechanism where it is not obvious.
Branch labels say what they test. RAM, registers, states, types, flags and VRAM targets are named.
Tables carry format and role notes. Compressed-looking data (maps, tiles, song phrases) is described
by format and reader, not entry by entry. Remaining plain numbers are arithmetic, masks used once and
distances explained nearby. This is the worker's own editorial judgement; the final audit is pending.

## Verification
commentary.py verify: byte_identical true (commentary/verification.json). Naming check: no issue.
commentary.py read refreshed commentary/reading-after.asm. input/game.nes unchanged.

## Examples
CheckHits, DrawMetasprite, UpdateGrenade, ChooseBrawlerMove, RunLevelScript, UpdateSound, BuildMenuScreen.

## Answers and leads for redirect
All expected byte gains are zero; these are questions of meaning or reachability.
- Q3, partly answered: Script_Arg11 is read as a second timer and as the ground patch value.
  $D80E and the bank 6 tail remain unexplained.
- Q5, answered from code only: an enemy grenade at rest can be picked up as type 4. Not yet observed.
- Q1, Q2, Q4: still open.
- New: does using a continue skip the credits after the ending? (AdvanceOnStart, ContinuesLeft)
- New: does hitting a bomb in its first picture cost 32 health, and killing the hostage reset the
  score? (EnemyDefeated) A short artificial-state run could settle both.
- New: does landing while shooting play the gunshot sound? (PlayerShootFall)
- New: are enemy type 4, aircraft types 14 and 15, pattern banks 21 and 22, and sound effects 0 and 9
  ever used? No table or script record selects them.
- New: SoundDisable ($06F8) and SfxRandomByte ($C0) have no writer in the traced code.
No structural reclassification is requested.

## Remaining gaps
The open meanings in commentary/uncertainties.md and the final editorial audit.
The two idle rpc.py daemons and scratch/ were left as they were.
