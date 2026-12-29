# Round 1 redirect handoff

Input: checkpoint pass-001, 40976 / 40976 bytes classified. Map, state, source and ROM were not changed.
Result: no classification or boundary correction. The five suspected bugs are confirmed. Eight comment corrections are listed below.
Evidence is in `analysis/redirect/r1-behaviour/`: each script records its exact patches, inputs and frame counts.

## Findings per question

| Question | Verdict | Evidence |
|---|---|---|
| Limit-table index | Confirmed | t1.py, t3.py |
| CheckRivalPath returns X = 0 | Confirmed, also in unpatched play | t1.py, t2.py, natural.py 0 |
| Escape-jet overrun | Confirmed, visual effect small | t1.py, t3.py, t3-frames.png |
| Leftover shot state | Confirmed, also in unpatched play | t2.py, natural.py 0 |
| Warm reset keeps the last scores | Confirmed | t3.py, t3-frames.png |
| Readers of $9FC3-$9FC4, $0616, $52 | None found | static_refs.py, t4.py |

"Unpatched play" is controller input only, 7,000 frames of area 1's fast half, using the game's own title cheat for invulnerability.

1. **Limit tables** ($96BD). Poking $0503 to 0-17 gave these limits:

   | Stages cleared | Shot limit $B1 | Tank limit $AE |
   |---|---|---|
   | 0-1 | 4 | 2 |
   | 2-3 | 6 | 3 |
   | 4-7 | 8 | 3 |
   | 8-9 | 2 | $AD |
   | 10-11 | 3 | $05 |
   | 12-13 | 3 | $0E |
   | 14-15 | 3 | $BD |
   | 16-17 | 4 | 2 (index wraps) |

   No area has more than four tank records, so tanks are unlimited in practice at 8-15.
   In area 1's slow half, 0, 7 and 8 cleared stages gave 2, 3 and 4 tanks, with at most 4, 8 and 2 shots on screen.
2. **Rival path check** ($9F15, used at $9CBB). At $9CBB, X was 0 while CurrentObject was 8.
   - With $08 set in record 0, a driving rival with a clear path stopped moving and ignored contact with the player. With it clear, it moved and bounced normally.
   - Only rivals set $08, so record 0 must be another rival that is avoiding scenery. That lasts eight frames.
   - In unpatched play, 57 frames had an unmoved driving rival while record 0 was avoiding. This is a position comparison; the branch itself was not traced there.
3. **Escape jet** ($F0BB, $F0C7). Frame A draws seven sprites: its own three, frame B's three, then shot tile $2E. Frame B draws four.
   - The shot tile has the same position as tile $EB. Eight of its 13 opaque pixels show through $EB's transparent ones.
   - The jet appeared through the normal wreck route, after setting the tank's damage byte to $10.
4. **Leftover state** ($AD5F, $AD9B, $ADD0). SpawnObjects never writes ObjState.
   - A rival created in such a record starts in the knockback state with timer 0, which counts down from 255. It sat at X = 2 for 255 observed frames, then drove normally. The control rival drove at once.
   - In unpatched play this happened to three rivals, at positions $11CA, $2852 and $32E2. By position, three leftovers with $04 match lattice towers and a fourth, with $06, matches a finned launcher.
   - The launcher's leftover comes from SpawnRadialShots, which the source comment does not mention.
5. **Unread bytes.**
   - $9FC3-$9FC4: no absolute or indexed operand can reach them. No pointer in PRG targets either byte. The "faster shot settings" idea remains a guess.
   - $52, $0616/$0626 and $0E/$0F: changing them left RAM and picture identical over 400 frames of play. Static search found no live reader; $0E/$0F are read only by the caller-less TestPlayerProximity.
6. **Map labels.** Still first-pass names. This is optional and not a classification issue.

The toolkit's `emulator.reset` clears RAM, so it acts as power-on. The warm-reset test set PC to $8000 with RAM kept.

## Classification challenges

- **$FD0F-$FFF9: data, bounds hold.**
  - $FD0E is the one-byte RTI that the IRQ vector targets; $FFFA starts the vectors. No code operand points into the range.
  - It has two recognizable formats. Five symbol names are spaced exactly 59 bytes apart from $FD36.
  - From $FE63, source lines are separated by $FE, previous length, next length. The length matches the distance to the next $FE in 14 of 16 cases; the other two gaps cross an embedded block header.
- **$928D, $9F6E, $9F95: code, bounds hold.**
  - Each follows an RTS and ends in one. No operand, branch, pointer word or RTS-style word anywhere in PRG targets them.
  - UpdateHighScore still prepares the digits that $928D prints. Calling them unused is a static conclusion only.
- **Table extents: no correction.**
  - The handler and box tables are bounded by the type limit of $60. The box table ends where the first metasprite starts.
  - RivalKnockbackFrames has 24 entries but RamPower has no cap. Its end rests on the next table's own references.

## Correction list for commentary (`commentary/source/game.asm`)

No bytes change. Edit through `commentary/authoring/`, because build_source.py overwrites direct edits.

| Near line | Label | Change |
|---|---|---|
| 3080 | EnemyShotLimits | "after eight cleared stages" becomes "at 8-15 cleared stages" |
| 3097 | RunObjects | Replace "This looks like a bug" with the confirmed effect: shot limit 2-3, tanks effectively unlimited, normal again at 16 |
| 4370 | CheckRivalPath | Replace "looks like an oversight": while record 0 is another avoiding rival, this rival stops and ignores the player, for up to eight frames |
| 6361 | SpawnEnemyShot | Say what inherits the state: a new rival waits at the left edge for about 256 frames |
| 6398, 6433 | SpawnSplitShot, SpawnRadialShots | Mention the same leftover ($04 and $06) |
| 3260 | SpawnObjects | Add that ObjState is not initialized |
| 10218 | EscapeJetSpriteA | Give the counts: seven and four sprites, with the shot tile partly visible behind the jet |
| 11277 | DevelopmentLeftovers | Add the 59-byte symbol spacing and the linked line format |

In `commentary/uncertainties.md`, move the five "likely bugs" to confirmed and drop "Its record layout was not decoded" in favor of the partial formats above. The CheckWarmReset source comment is already correct.

## Leads

All are in `analysis/leads.json`. None is ready for disassembly.

- Verified: R1-B1 (limit tables), R1-B2 (path check), R1-B3 (jet), R1-B4 (leftover state), R1-B5 (warm reset).
- Closed with no reader found: R1-B6 (unread bytes).
- Classification upheld: R1-C1 ($FD0F-$FFF9), R1-C2 (caller-less routines).

## Disposition

- **Unknown complement:** empty, 0 bytes.
- **Another disassembly round:** no concrete reason. The next step is the commentary corrections, then the final audit.
- **Gameplay:** all 14 earlier milestones stay visited. Eight or more cleared stages was added to `analysis/scenarios.json`, reached by RAM patch.

## Open questions, not actionable

- Original object names, and the intent of $9FC3-$9FC4 and of the caller-less routines: the ROM holds no further evidence.
- Which project the leftovers came from: this needs outside material and affects no classification.
- 1,401 opcodes had not been fetched at pass-001: these are rare branches inside established routines. This pass did not recount them.
- Areas 2 and 3 in unpatched play: I stopped those runs early because area 1 had already answered both questions.

Only processes started by this worker were stopped, by PID.
