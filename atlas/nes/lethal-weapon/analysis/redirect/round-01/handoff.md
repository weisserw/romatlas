# Redirect round 1 handoff

Checkpoint round-01 is unchanged: 262160/262160 bytes classified, 0 unknown. Evidence: findings.md in this directory.

## 1. Proposed classification changes
One boundary, lead C1 (bank 3, stale captions). No kind change elsewhere, no byte becomes unknown.
- Now: Data 62419+20 ($B3C3), Text 62439+257 ($B3D7).
- Proposed: Data 62419+18 (nine low, nine high pointer bytes), 62437+1 ($B3D5, $FF, empty caption), Text 62438+258 ($B3D6).
Map evidence text to correct at the same time: Bank6_TailResidue ("16-byte pattern"), StaleMap3, StaleMapResidueA,
Chr29/Chr30 (base $D000), Chr21/Chr22 (copies of bank 20).

## 2. Commentary corrections and upgrades
| Symbol | Now says | Should say | Evidence |
|---|---|---|---|
| EnemyDefeated | score is awarded "with two exceptions", bomb and hostage | The bomb still gives its 800 points; in its first picture it also costs 32 health and flashes. Only the hostage gives none and resets the score. | b |
| PlayerShootFall | gunshot on landing "looks like a copying slip" | Confirmed. PlayerThrowFall also repeats its attack's own sound on landing; only the plain fall and flying kick use the landing sound. | c |
| AdvanceOnStart | "By this logic ... would also miss the credits" | A player who has used the continue misses the credits (confirmed by run). | a |
| PickupGrenade, UpdateGrenade | no source of a loose grenade given | An enemy grenade at rest can be picked up during its 112-frame fuse. | d |
| UnusedStepTable $D80E | purpose unknown | Values equal the resting picture (object type less two, 0 for types 0-2) for types 0-7; that is now computed. Inference; no reader, and none in the older build. | Q3 |
| UnexplainedTailBank6 | build-system memory, repeating pattern | Left over from a longer script: the last 30, then twice the last 15 entries of a range array, then five zeros. Never indexed. Suggested name StaleScriptRangeTail. | Q3 |
| StaleMapFragment, StaleMapSize, StaleMenuMap | older map, picture unknown; "MenuMap" | Early draft of the gardens stage, never drawn. The fragment is the end of a second copy in map slot 2. Suggested names StaleGardensFragment, StaleGardensSize, StaleGardensMap. | Q4 |
| StaleTextPtrs | ten low bytes, then ten high | Nine and nine, then an empty caption; the text starts one byte earlier. | f |
| StaleDigitTiles | probably left over | The last 39, then the last 24 bytes of HighDigitTiles, from two older placements. | f |
| SpritesSetE, SpritesSetF | probably unused | Byte-identical copies of SpritesSetD; never selected. | e |
| StaleProgramResidueA/B | fragments match the fixed bank | CPU $D000-$DFFF and $E000-$EFFF of an older build of PRG bank 7, same routine order. Never selected. | key find |
| ScriptShooterD, ScriptAircraftC/D, type 14/15 table rows | no record uses it | Types 4, 14 and 15 cannot occur: every enemy type comes from an immediate in a script handler. | e |
| SfxRequest / effect tables | silent on use | Effects 0 and 9 are never requested. | e |
| SoundDisable, SfxRandomByte (ram.inc) | no writer found | No store can reach them, directly or indexed; only the reset clear does. Always zero. | e |
| UnusedAttackLo | no reader found | Same, now by exhaustive search; probably an earlier second attack choice (inference). | Q2 |
Keep as tentative: that the bomb is the bomb-disposal scene. commentary/uncertainties.md should drop the settled items.

## 3. Remaining questions and why they are exhausted
| Question | Decisive check | Why it stops |
|---|---|---|
| Q1 callers of the uncalled routines | Byte search of all banks for calls, pointers, split tables, branches, fall-through | Every route is excluded. Original purpose of the debug routines is not recorded in the ROM. |
| Q2 original reader of $CF60 | All bases that can reach it; older build | The older build is preserved only from $D000; its readers would be below that. |
| Q3 original reader of $D80E | Same table and same absence of a reader in the older build | No other copy exists. The role stays an inference. |
| Whether the draft map, digit tails and script tail come from one or several builds | Comparison with every bank | No dates or further copies in the ROM. |
| $00-$2F marks and TickDivider with no reader; negative-note loop in UpdateSound | Not reopened | No new evidence; effects are already described mechanically. |
| Unfetched instructions (1165, about 200 of them uncalled or duplicate) | Artificial runs, exp-gap | All but the uncalled code have static callers and settled structure; more runs would only add coverage. |
| Stages 1-2 to 3-3 with controller input only | Stage 1-1 done | Feasible, but settles no open question; the artificial tour already covers every stage. |
Rejections reviewed: the "repeating pattern" and "ten pointers" premises and the "no natural source of type 4" result were
reopened from the original bytes and overturned. The other earlier rejections were rechecked and stand.

## 4. Another round
Worth one short disassembly step (C1 and evidence text) and a commentary pass over section 2. A further redirect round is
not warranted unless that pass raises something new.

State left: the two old daemons still run, none was started. The main daemon also holds snapshots nb*, bomb0, hostage0, rb.
