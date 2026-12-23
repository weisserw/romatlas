# Redirect round 1 findings

Input checkpoint: round-01 (262160/262160 bytes classified). No map, state, source, commentary or ROM edit.
Tools: tools/redirect_static.py (static-search.log), tools/redirect_exp.py (exp-*.log, exact patches as `P` lines),
tools/oldbuild.py (reads CHR banks 29-30), tools/stale_map.py (map picture), tools/natural_bot.py.
All exp-* runs are artificial state unless stated; they show mechanics, not natural reachability.

## Key find: CHR banks 29-30 are $D000-$EFFF of an older build of PRG bank 7
- With base $D000, 54 of 80 in-range JSR targets land just after an RTS or JMP; the next-best page base gives 6.
- Routines are in the current order: old $D1A2 = $D4A1 (alternate kick), $D35E = $D669 (stun), $D659 = $D80E (step
  table), $EE84 = $F030 (EnemySpriteSet), $EEC7 = $F073 (first script handler). RAM addresses differ a little.
- It is 8 KiB of program in pattern ROM. Nothing selects banks 29-30, so the CPU and PPU never use it.
- It serves as an independent second witness below ("old build"). Its limits: $C000-$CFFF and $F000+ are not in it.

## a. A used continue skips the credits: CONFIRMED (exp-a.log)
Start on the ending with ContinuesLeft 1 -> credits (screen 9), counter 0. With 0 -> title (screen 2), counter 1.
Also with the counter spent by the game itself: snapshot `continue`, choose Continue, jump to the last record of
stage 3-3 by patch -> ending -> Start -> title. The same counter allows only one continue per game.

## b. Bomb and hostage: CONFIRMED (exp-b.log, exp-b2.log, frames/bomb-A7.png, bomb-A8.png, hostage.png;
the garbled scenery in the bomb pictures comes from the camera patch)
- Bomb destroyed on picture $A7: health $40 -> $20 and the background flashes. On picture $A8: no loss.
- In BOTH cases the +800 score is awarded and BombInterval is halved ($40 -> $20).
- Hostage destroyed: score 1234 -> 0000, no health cost. The old build has the same code ($E2F3-$E349).

## c. Landing while shooting requests the gunshot sound: CONFIRMED (exp-c.log)
SfxRequest is $01 on landing with the gun, $0E (landing) with the flying kick.
It is not unique: PlayerThrowFall requests SFX_SWING on landing. Both attack-fall landings repeat the sound their
own attack starts with. In the old build PlayerThrowFall ($D013) does the same with sound 2.

## d. Q5, pickup type 4: CONFIRMED in play (exp-g5.log, frames/grenade-picked-up.png)
Stage 1-2, shooter record 1. Stage, position and bare hands were patched; from then on controller input only.
The shooter's grenade came to rest (ObjRest 1, fuse 110, owner slot 4); walking onto it gave WeaponMode 2,
ObjRest $FF, no health loss. It must be reached within 112 frames, on the player's own ground level.

## e. Selector closure (static-search.log)
- Enemy type: written only by SpawnEnemy and ScriptScenery (17). SpawnEnemy's type is always an immediate LDY in a
  script handler: 0-3, 5-16, 18-22. Type 4 has no handler at all. Types 14 and 15 have handlers $F0B9/$F0BD, named by
  none of the 1042 records, by no JSR/JMP and by no other pointer. None can occur in normal execution.
- SpriteChrBank: written only as $10 at stage start and from EnemySpriteSet; 21 and 22 cannot be selected.
  Pattern banks 20, 21 and 22 are byte-identical, so nothing is hidden there.
- SfxRequest: all 30 stores are immediates, 1-8, 10-14 or $FF. SoundCommand is only called with Y = 0 or 1.
  Effects 0 and 9 are never requested. All ten songs are requested.
- SoundDisable ($06F8), SfxRandomByte ($C0): no direct store; indexed stores with in-range indices do not reach
  them; the indirect stores are the ground map and the reset clear. The only operand bytes F8 06 in PRG are the four
  BIT instructions. Both stay zero; read as 0 in all seven snapshots checked.

## Q1. Unreferenced routines: no caller, now by exhaustive byte search
For all eleven entries: no JSR/JMP/JMP() byte triple in any PRG or CHR bank, no branch from outside, no fall-through
(the previous instruction is RTS or JMP), no split-table entry except $CF60 -> $D4A1. Adjacent-byte pointer matches
are inside maps, tiles, song data or ordinary instructions. In the old build the alternate kick and the stun
routine exist and are equally uncalled within the surviving 8 KiB.

## Q2. $CF60
No instruction uses $CF60/$CF65 as a base, nor a base whose index could reach it. PlayerStand and PlayerWalk both read
$CF56/$CF5B. The old readers would lie below $D000, outside the surviving part. Likely (inference) a second attack
choice dropped when each partner got one fixed blow.

## Q3. $D80E and the bank 6 tail
- $D80E: 00 00 00 01 02 03 04 05 equals "resting picture = object type less two, and 0 for types 0-2" for types 0-7.
  ScriptPlacePickup and UpdateSpark compute exactly that by subtraction. No reader now, and none in the old build,
  where the same table sits in the same place between the pickup tables and CollectPickup. Role: inference.
- $BFB2 (65 bytes): 30 bytes equal the last 30 entries of RecordRangeDepth (and of RecordRangeX), then the last 15
  entries twice more, then five zeros. It is script range data past the last record, so residue of a longer script.
  The largest record index is 1041, so it is not read. The earlier "16-byte pattern / build memory" is wrong.

## Q4. Stale bank 3 map: an early draft of the gardens stage (level 2-2)
frames/stale-map-vs-gardens.png: drawn with the gardens tiles and metatiles it is a coherent, less finished
version of that stage (same walls, doors, steps; no trees or grass). 1201 of 3120 cells equal the final map;
the next-best stage has 370. The 1498-byte fragment before it equals the last 1498 bytes of the same map, and
sits where a second copy starting at $9B34 would end: map slots 2 and 3 held the same draft and the end screens,
captions and code were written over the start of slot 2.

## f. Weak classifications challenged
- StaleTextPtrs ($B3C3): "ten low, ten high" is wrong. Nine low, nine high, $FF (empty caption), then $56, the first
  letter of the first caption. All nine pointers ($B3D6...) follow a $FF. Boundary should be $B3D6, not $B3D7.
- StaleDigitTiles ($A6F3): exactly the last 39 and then the last 24 bytes of HighDigitTiles: tails of two older,
  longer placements of the table.
- CHR 29/30: Data stays right (not executable there); the evidence is now specific. CHR 31: blank but one byte.
- StaleDup code in bank 7 and bank 3, zero runs, $EA fill: nothing contradicts the present kinds.

## g. Untraced handlers and coverage gaps (exp-g.log, exp-gap1.log, exp-gap2.log, coverage-added.json)
- Fetched in artificial runs, each from its own script record: $F0FC (and $F104 by fall-through), $F11A, $F11E, $F12B,
  $F137, plus $F17B, $F1AD, $F0B5, $F07F. Each made the expected actor (boss gunners 20 and 21, bomb 22, scenery 17).
- 263 more instructions fetched; union 6292 of 7457, none outside the mapped instruction starts. exp-gap1 was cut
  by a time limit at its eighth case; the rest were rerun shorter in exp-gap2. Boss striker B (cut) and boss gunner B
  were not sampled in these fights.
- Largest remaining gaps: uncalled/duplicate code, shooter firing ($E43F, $E4BD), scenery destruction ($EAEC),
  the background patch upload ($C86A), throws in the air ($D32F, $D640), some sound commands ($81FB, $83E1). All have
  static callers or table entries. Runs a-d were not traced, so code whose effect they show can still count here.

## Stage 1-1 cleared with controller input only (natural-bot.log, tools/natural_bot.py)
The bot reads RAM to steer and reloads its own snapshots after bad segments; it never writes memory. The emulator's
`artificial` flag is false at the end. From boot to the clear is 12746 frames on the surviving path, score digits
5,6,6,0, boss type 18 beaten bare-handed; the game went on to the map of 1-2 (natural-map-1-2.png) and into 1-2.
- The wall at x 3488 (depth 32-63), where the artificial bot stalled, is passed by jumping round it over the pit.
- A pit costs 32 health and puts the player back at the left edge. Both partners start each stage with 64 again.
- nbclear.snapshot (local only) holds the moment of the clear. Seeds alone do not replay the run.
