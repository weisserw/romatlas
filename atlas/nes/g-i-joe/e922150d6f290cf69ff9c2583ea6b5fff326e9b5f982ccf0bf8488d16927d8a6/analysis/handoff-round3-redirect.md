# Handoff: round 3, redirect (2026-12-15)

- **Checkpoint:** pass-003 (maps/current.json, sha256 55f45999). Map, state and commentary were not changed.
- **Records:** analysis/redirect/r3-a/ (results.json, sample.json, scripts, run logs, bird.png); analysis/leads.json (L-25 closed); analysis/scenarios.json (3 entries added).
- **Runtime:** three short experiments, all RAM-patched. They show what the code does in that state, not that normal play reaches it.

## 1. Runs
| Item | Result |
|---|---|
| L-25, 6:$9755 | The bird **rises**: Y 16.5 to -88 in 210 frames, half a pixel per frame, until the stage ends. The present comments are right. Raptor's body falls at the same time |
| 13:$B850, drifting bomb | The comment is right. To the right: +16/256 per game frame, up to 4 pixels after 48 steps. To the left: -239/256, 3.8 pixels after three steps. The left shot was planted; the Condor fires such a shot only from gun 3, and that was not seen |
| 9:$AADF, stones | The comment is right. The four left stones start with X offset -256 and are off the screen for the first 2, 2, 4 and 8 frames |

commentary/uncertainties.md still lists all three as not run.

## 2. Accuracy check
Seed 20261215. Frame: 590 routines of 8 or more instructions in banks 6-15. The sample was fixed before reading and not changed.

| Bank | Routines read | Notes (new this round) | Wrong | Imprecise |
|---|---|---|---|---|
| 6 | 5 of 26 | 39 (10) | 1 | 1 |
| 7 | 5 of 50 | 20 (6) | 1 | 2 |
| 8 | 5 of 64 | 67 (19) | 1 | 2 |
| 9 | 5 of 53 | 34 (11) | 0 | 0 |
| 10 | 9 of 67 | 40 (11) | 1 | 1 |
| 11 | 2 of 6 | 4 (0) | 0 | 0 |
| 12 | 9 of 51 | 59 (18) | 2 | 1 |
| 13 | 6 of 65 | 27 (10) | 0 | 0 |
| 14 | 9 of 107 | 37 (11) | 1 | 0 |
| 15 | 9 of 101 | 25 (11) | 0 | 0 |
| Total | 64 | 352 (107) | 7 | 7 |

- **Result:** 7 of 64 routines (11%) have a wrong statement; 7 of 352 notes (2%). Two of the seven are notes added this round.
- **Estimate:** about 60 of the 590 routines, weighted by bank. The uncertainty is large: 5% to 21% of the routines (95% interval, treating the sample as simple random).
- **Names:** no wrong routine or branch name was found.
- **Data:** 20 script-noted regions of 1,965 were checked against bytes and consumers; none is wrong. The contact-sheet remark at CHR $36000 was not viewed again.
- **Limits:** one reader; shorter routines were not sampled.

### Wrong statements
| Address | Present text | What the code does | Correction |
|---|---|---|---|
| 6:$9048 | Speed: 2.5 pixels per frame down, X from the table by gun. | Type 3 shots ignore VelY: ShotDrifting adds 2 to ShotY (13:$B815 on). Seen in bomb.py | Y speed 2.5 is stored but not used: the drifting bomb always sinks 2 pixels per frame. X speed from the table by gun. |
| 7:$A3F2 | The caller has set X. | SpawnObject clears ObjX; the missile in state $10 sets it every frame to the machine position + $37 | X is set by state $10 itself: position of the machine (slot 0) + 55. |
| 8:$A69C | ObjVarA, set to 60 by the last hit, counts the fall; then state 6, only drawn. | The 60 frames are used up in state 4, so ObjVarA is 0 here and wraps to 255. He is below the screen after about 50 frames, and that branch skips the counter | ObjVarA is 0 when the fall starts and would need 256 frames; he leaves the screen earlier, so state 6 is not reached this way (only by the parade). |
| 10:$8A16 | the third print goes to the first page again without the third name in later quests | The third name is skipped inside the two passes when Quest is not 0. The third print never contains it, in any quest | Two passes with the name table bit toggled; the third name is left out in later quests. Then the common text is printed once more on the first page. |
| 12:$8869 | It is the gun the Condor fires in this frame. | Condor_Update does DEY first (6:$8DE1): 1 = gun 0, 2 = gun 1, 0 = no shot | It is the number of the gun to fire + 1; 0 = no shot. |
| 12:$95F0 | SplitVar19 tells the interrupt code that it changed. | In split mode $14 SetFrameScroll (15:$F21A) writes SplitVar19 as X scroll of the top band; it grows by 1 per frame | SplitVar19, the X scroll of the top band, advances by 1. |
| 14:$C6AD | SpriteTile flag byte F7: bit 6 = row above or below the screen | $F7 is LayoutLo; HideRow sets bit 6 only for rows above the screen. A row below ends the list | LayoutLo holds flags: bit 6 = row above the screen, bit 7 = column off screen. A row at line $C0 or below ends the list, because the status bar starts there. |

### Imprecise wording
| Address | Present text | What the code does | Correction |
|---|---|---|---|
| 6:$9136 | Raptor flies in on a sine path. | State 0 comes down in a straight line; the sine is added from state 1 on | Raptor flies to and fro on a sine path. |
| 7:$B61D | Any other hit: flash for three frames. | Body contact does not flash, and the hit that changes the phase flashes too | Every weapon hit: flash for three frames; body contact does not. |
| 7:$B65C | Any other hit: flash for three frames. | As $B61D | As $B61D |
| 8:$AFE9 | a dive is allowed again | The move goes up; the header and names say leap. Same word at $AFFB and $B0D2 | Write leap in all three notes. |
| 8:$B2F6 | it appears there 120 frames later | ObjVarA starts with the pass number (1-3), not 0 | 117 to 119 frames later. |
| 10:$8A21 | The leader's name is written to both pages | Stands before the third print of the common text; the name follows from $8A3C on | Delete it, or move it to $8A3C. |
| 12:$89C0 | Step 5: automatic scroll to the end of the map. | The scroll does not end: page 16 goes back to page 15 | Automatic scroll; the last page repeats. |

### Found outside the sample
These are not in the counts.

| Address | Present text | What the code does | Correction |
|---|---|---|---|
| 9:$AAA1 | Time ObjVarA (0-96) * StoneSpeedX / 256 horizontally | The speed is doubled by ASL: time * 2 * (value AND $7F) / 256 (stones.py); the note inside the routine is right | Time * 2 * speed / 256. |
| 10:$8D98 | six members, a blank one, a row of filler characters | Entry 6 is empty ($FF only); entry 7 is 14 times tile $01, the blank used between words | six members, an empty entry, and 14 blanks that erase a name. |
| ram:$C2 | BossTimer: wait counter before a boss starts; used only by objects | 15 of the 16 stores that follow a constant load in banks 6-9 write 3, the length of the hit flash; the other clears it | frames left of the hit flash of a boss. |

## 3. Structure
- The borders of pass-003 equal the round-2 proposals exactly: 2,896 regions, 393,232 bytes.
- **Sound:** 150 targets of command $FF. 100 are region starts, 50 are song loops inside their own region.
- **Pointers:** all 276 descriptor pointers and all 53 sprite table pointers into $A000-$BFFF meet a valid start.
- **Changed regions:** 39 references land inside one. 31 are later bytes of a record or word, 2 are the biased base of the interrupt table ($F385), and 6 are sprite pointers that mean bank 5, not bank 13.
- No overlooked reference was found, and no new consumer for an unreferenced region. The earlier searches for those regions were not repeated.

## 4. Rejection review
The reviews of rounds 1 and 2 stand.

| Item | Could kind or border change? |
|---|---|
| 17 unreferenced runs and 15 lone RTS (confidence 0.85) | Only their reachability is open. They decode as complete routines between known neighbours; a caller would not change the kind |
| 13:$BFDF | No. It is a branch target for a state that is never set, and equals the CHR filler byte |
| Overlay code in the CHR stream | Should be Code, but the toolkit cannot express it (T-3). Borders are settled |
| Stream $2551 (15 bytes) and $28AB ($60) | Same limit: they look like code, stay Data |
| 12:$8694, 8:$BEDC, 8:$BF58, 7:$BFFD, 2:$888C, 5:$B408, map record rests, stream $4E62, 13 sound pieces | Only a reader could refine them, and none was found. Data in every case |
| Table ends without a loop limit | Judged from the code that sets the index, not proven. No contrary reference |
| L-5 (3-4 freeze) | Not a question of the map |

## Verdict
- **Another disassembly round is not justified.** No open item would change a border or a kind without new evidence, and no credible method for getting it is left.
- **A commentary correction is needed** for the tables above. Because about one routine in ten may still have a wrong statement, reading the remaining routines against the code would be useful. It needs no new map.

## Not checked
- Comments in routines outside the sample, and routines of fewer than 8 instructions.
- Natural play: no stage was reached without patches.
- Other code-only oddities in uncertainties.md (for example 7:$AB53 and the ObjYHi carries) were not run.
