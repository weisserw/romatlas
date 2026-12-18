# Handoff: redirect round 1

Status: complete, not interrupted. Input: map pass-001, commentary round 1 (game.asm sha256 66f53052...0cc8).
Map, state, ROM and commentary source are unchanged (redirect/r1/input-hashes.txt). Bytes proposed beyond the accepted 262160: 0;
all proposals correct boundaries, bank contexts, names or comments. Unknown bytes: 0.
Evidence is in analysis/redirect/r1/ (paths below are relative to it).

## 1. Map edits, ready to apply
- Exact edits: `proposal-edits.json` (`remove_ids`, then `edits` as map.annotate regions). Readable list: `proposal-list.txt`.
- Procedure: remove every id in `remove_ids` and every existing id named in `edits`, then annotate with id 0 (`trial.py` shows it).
- Trial on a copy, repeated at the end of this pass: 505 removed, 451 annotated, map.validate ok, unknown 0, generate ok,
  verify byte_identical true. Regions 2181 -> 2127.
- `null` in a bank slot means that the bank varies between callers.

| Group | Change | Evidence |
|---|---|---|
| Score tables | ObjectScoreClass E:$DC00 length 208; ScoreValueTable E:$DCD0 length 144 | types $00-$CF; 24 classes x 6 read from base $DCCF |
| Contexts, object system | F:$E125, $E15D -> bank 2; F:$E1A2, $E1A5, $E1A8, $E246, $E249, $E24F -> bank 0 | static; all but E125, E15D, E1A8 also seen in traces |
| Contexts, sound | F:$ED5E, $F009 -> bank 11 | static and traces |
| Already right | F:$E1B0, $E1B3, $E1E3, $E261 resolve to bank 2 | map views; only the region split changes |
| 0:$8009 | no entry: F:$F009 calls B:$8009. Merge into 0:$8005 length 48, banks 0/8 | trace shows $802F code reading bank 8 |
| Bank 0 stage engine, $8000-$8DCC | $A000 holds a stage data bank (8, 9 or 10), not bank 1 or 3 | `ctxscan.py`, `obsctx.py` |
| Other shared code | 332 code regions in all get a corrected view, 6 are split | `ctx.json`, `opscan.py` |
| Hitbox pointers | 2:$97BA and 2:$9812, 88 entries each including index 0; data from 2:$986A length 1502 | first pointer is $986A |
| Other boundaries | one-origin tables, per-field splits of record tables, stage metatiles (full list in the file) | consumer base and index range, `databounds.py`, `indexscan.py` |

## 2. Commentary corrections
1. Hitbox tables start one byte earlier: use `HitboxPointersLo,y` and `HitboxPointersHi,y` without `-1`.
2. ClosingPairChaserIntervals has 8 values (5:$A3A2-$A3A9). ClosingPairStage8Attributes is 5:$A3AA, two values, read as `label-1,y`.
3. GroundTurretTiles starts at 4:$A3E4; $29 is the wreck tile, not a ninth interval.
4. ScoreValueTable: drop the note about the map being one byte off.
5. KillRankBonus, FloorTurretHealth, SplittingShell: confirmed by running, with values (section 3). Remove "not confirmed".
6. 3:$A40D StartShipDeparture: not without a caller. F:$E33B stores it as the state of object 0 at stage clear; 3:$A464 was seen running.
7. Introduction: say that the stage code in bank 0 runs with a stage data bank at $A000.
8. Character banks $40-$47 and $50-$53: no scanned selector chooses them. $63/$64 hold bomb sprites and are selected by a computed value (probable).
9. MissileCarrierShotCounts 4:$A7DB has an unused ninth byte.
10. Shop money and NON-DEATH: confirmed in play (section 3).
11. Object names: `object-pictures.md`. The rows marked "wrong" are justified corrections; the others are optional comments.
Update commentary/uncertainties.md for items 1-5, 8 and 11.

## 3. Runtime results
"Natural" = inputs only, snapshot or power on without any patch, `artificial` false. Budgets are in the logs.

| Question | Kind | Result | Log |
|---|---|---|---|
| 2:$866D reads KillRankBonus | natural, 612 traced frames, 11 hits | bug confirmed: with bank 4 mapped it read 216, 57, 210, 32 where the table has 6, 10, 9, 8 | exp1.log |
| Shop money | natural from power on, control run | Select+Left held through the welcome pages: $018E=10, $32 bit $40 cleared, shop opens; the money line still showed 0 | exp2.log |
| Up+Start | natural | $8E40, $8E43, $8E46, $8E51 executed, A=0 from $FFF9: shortcut not taken | exp2.log |
| NON-DEATH | natural | A+B held at the story check sets $F2; sixth CONFIG.SYS row sets $01BE=1; idle ship 1800 frames, lives stay 2. Control: GAME OVER in about 1680 frames | exp3.log |
| FloorTurretHealth | artificial spawn, $4D patched | ranks 0-7 give 10, 20, 25, 35, 98, 28, 29, 189 | exp5.log |
| SplittingShell | artificial spawn, 6 seeds | `lda Random` gives $A5, heading always $1A | exp5.log |
| Type $78 | artificial encounter patch | octopus boss with tentacle copies | ghost.log, ghost.png |

## 4. Classification soundness
- All 15 Padding regions are pure $FF and have no reader.
- A scan of all data for code found no credible routine; two hits (D:$B123, F:$F8C4) are coincidences inside streams and samples.
- D:$B70A is the RTS reached for sounds $15-$1E; B:$8F9B serves music commands $A1 and $A2.
- 270 tables indexed by rank or difficulty were checked; only FloorTurretHealth is too short.

## 5. Rejection review
| Claim not settled | Decisive evidence | What it rules out | Why no further test |
|---|---|---|---|
| 0:$869F, 2:$8683, 4:$B6BC, E:$C311, C4FD, C560, C5A9, C64B, CC92, D6C1, D847, F:$E934, F:$E93F are reachable | no direct call, pointer word or split immediate names them; E:$D84C-$D84E runs through another path | direct and tabulated entry. A computed address is not excluded | the code role rests on clean decoding, a preceding exit and valid helper calls together. The competing reading, data, has no reader. No selector is left to trace |
| B:$895D, B:$8E55 are used | no inline sound or sound pointer reaches them | use by this ROM's sound data | the driver formats fit them; they stay Static code |
| 5:$AD3A, 5:$ADCC, 6:$BCCF have a reader | no operand or pointer reaches them | direct use | form matches neighbouring tables; "Unused" names are adequate |
| FloorTurret ranks above 3 in play | $4D limits allow ranks 4-6 in stage 8 at default difficulty; patched run shows the effect | a claim that it cannot happen | natural proof needs skilled full play; it would not change the map |
| Up+Start ending | $FFF9 = 0 | the shortcut in this image | the ROM must not be changed |
| Sounds $0E, $2D, $3A, $41 are requested | no request found | immediate requests | their data format is already settled |

No remaining question can change a byte's classification. The next disassembly pass should review and apply section 1; commentary then applies section 2.
