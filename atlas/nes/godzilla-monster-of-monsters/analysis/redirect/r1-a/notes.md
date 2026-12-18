# Redirect attempt r1-a (round 1)

Input: pass-001, 262160/262160 bytes classified. No unknown complement, so no residual ledger. Map, commentary and ROM were not changed.

Scripts in this directory (run from the workspace; `boot.py` first, it makes the snapshots in analysis/scratch; `exits.py` makes `lvl0` for `tally.py`). Results of all runs: runs.log. "Natural" means pad input only. "Patched" lists the writes in each script's docstring.

## 1. Classification
| Question | Method | Result |
|---|---|---|
| 38 gaps without a direct reference | gaps38.py, stale_align.py, reading each neighbour | All are data with correct bounds. 23 are parts of stale bank tails; the other 15 are the bank 0 signature and those below. |
| Stale tails, code/data split | stale_align.py aligns 5:A480-BFC1 with live bank 6 and 1:BBC2-BDDF with bank 2 | 6915 of 6978 and 542 of 542 bytes align; every aligned byte has the same kind as the live byte. Banks 0, 1, 2, 3, 4 tails equal bank 5 byte for byte. Only 3:BC05 differs in kind: it is the cut second half of an instruction. |
| Code hidden in data | hidden.py: code-like runs with valid call targets, and same-address copies of live code | One find: 5:A472-A47F equals live code 2:A472-A47F. Other hits are the known reset stubs and the foreign residue. |
| Data inside code | codecheck.py | None. 59438 walked bytes are all Code in the map; the other 59 are the reset stubs. No jump into the middle of an instruction. The 11 data reads based inside code are biased bases (index never 0). |
| 7:FC61-FFBC | huc.py | Kept as Data, see below. |

Single gaps: 1:9190, 2:B01B, 2:B563, 7:E948 and 7:E98D are read with base minus one. 7:D5DB is addressed by an ADC #$DB / ADC #$D5 pair. 1:8E1C is read through base-2 as a motion record. 0:BD14 is the data of sound $3F. 4:8B32 holds the three sprite numbers the code above loads as constants. 7:FC32 ($1E) is the operand of a cut BCS to 7:FC51. 0:86E0, 1:81D0, 3:9C24 and 4:81BE have no reader and do not decode as a routine.

7:FC61-FFBC is the end of another program's 8 KiB page assembled for $4000-$5FFF. Its own table reads fit exactly that base: `lda $5CFF,y` and `$5D07,y` name the bytes at FCFF/FD07, `$5D90` those at FD90, `$5E45` FE45, `$5ED0`/`$5ED8` FED0/FED8, `$5F89`-`$5F9D` FF89-FF9D; `$5FEE` lies under the cartridge header. It uses STZ, PHY, PLY, INC A and DEC A and work RAM at $3100-$38xx. On the NES those addresses are registers and open bus, so it is not code of this machine or program. The 22-byte BFC2 tails (BFC4 in bank 6) start like its routines (`lda $32E0,x`, `bmi`, `ora #`). The kind is a convention, not an open fact: Code in this map means 6502 instructions of the NES. Data is supported; no return to Unknown.

## 2. Progression
- Natural: Mothra flew level $08 from start to exit (natural.py 7). levelFlags bit 3 was set by the end marker, queuePos advanced, $FF ended the queue and the board returned with 57/64 life. Repeated from power-on without a snapshot (replay.py): same end state.
- Natural: DESTR0Y ALL M0NSTERS, M0NSTER 0 and JUP typed with the pad (pw.py).
- Patched start, then natural input: planets 0 to 1, 3 to 4 and 6 to 7, and planet 7 to the ending (planets.py). Patched: planet, Godzilla on the terrain-7 cell, all other monsters defeated, entry at BoardLoop.
- With an enemy beside that cell the game asks for the fight instead (captures/hq_enemy_adjacent.png). Clearing the board is not required: the test is that every living player monster has left and no enemy stood next to the one leaving.
- The new planet restores full life to all monsters, including a defeated Mothra.

## 3. Static claims
- Player monster 2 is Rodan and 3 is Angilas. MonsterNameLow/High entries 2 and 3 point at RODAN and ANGILAS (the strings are stored in the other order) and the status bar shows them.
- Monster 3 (type $0C/$0D) walks with the pad. Its sprite page $0B is now the title logo, so the figure is garbage (captures/angilas.png).
- Monster 2: PlayerBodyTypes holds $1A, whose routine 1:8940 sets objFlags to $CA. That includes SCENE_DONE, so the level ends at once. With type $0F instead the game hangs: sprite page $0C has an empty tile $FE, so sprite 0 never hits and the status bar split never finishes. With page $08 it flies and shows sprites $68/$69/$6A (rodan2.py).
- $05 bits (exits.py, written at 7:EC48): $01 starts the duel in $017E, $02 ends the scene, $10 skips to the next planet when the board returns, $20 does nothing. UpdateInput is the only caller of ReadControllers and clears $05, so pad 2 cannot reach these bits.
- 2:9450 service $FC (tally.py): enters 4:8061, sets the X velocity of the removed object to $FF.F0; the type-0 wipe clears it on the next frame. Harmless.
- 2:8556 slot $18: the arrays are contiguous, so slot 24 reads objFlags[0] and objY[0]. Both are non-zero while a player exists ($8A and $93 in the test), so it is never taken. 2:807D has the same overrun and searches slots 24 down to 2.
- 4:9A53: the branch at 4:9A51 leaves Z set, so it can never be taken. Proven by the instructions alone.
- Sound $9A/$9B: sound.py walks all 70 records and every stream (no parse errors, 12811 of 12943 bytes; the rest are transpose tables, one program and end bytes). Neither command occurs.
- 7:DCEB: no CHR page has a letter font at ASCII+1, the code its text uses, and the names (FANNESA, CRIFT, ROMANCIA ...) are not from this game. No setup in this ROM can show it.
