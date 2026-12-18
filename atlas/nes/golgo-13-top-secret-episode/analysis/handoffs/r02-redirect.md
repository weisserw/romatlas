# Round 2 redirect handoff (attempt r02-a1)

Input: checkpoint pass-002 plus commentary round 2. The ROM, state.json, maps/current.json and commentary/ were not changed.

## Result
- Accuracy sample: 12 errors in 120 regions. 10.0% of regions have an error of their own (95% interval 5.8 to 16.7%), 5.0% a wrong fact (2.3 to 10.5%).
- Large tables: all 11 decoded. No boundary is wrong and no map change is proposed. Unknown-byte gain: 0.
- L-021 and the open part of L-006 are closed. No lead is open for structure.
- One more commentary pass is justified, aimed at certain kinds of claim (see Next).

## Accuracy sample
All 120 members of `analysis/evidence/r02-accuracy-sample.json` (7,765 bytes) were read against the code, none replaced. The fix list was not opened until the judgments were made.

| Severity | Errors |
|---|---|
| Wrong fact | 6 |
| Misleading name | 1 |
| Unclear or incomplete | 5 |
| Total | 12, each first found in a different region |

A symbol error is counted once. Two of them also touch four other sampled regions, so 16 regions (13.3%) contain or use something wrong.

Limits: nearly all judgments come from reading. The one claim about a picture that was also checked on screen was wrong, so the true rate may be higher. The sample covers code regions of 20 bytes or more (620 in the map); it says nothing about data comments.

Per-region verdicts: `analysis/redirect/r02-a1/sample-verdicts.tsv`. Error details: `sample-errors.json`.

## Corrections from the sample

| ID | Location | Now says | Code does | Severity |
|---|---|---|---|---|
| E01 | 1:8F9F ChooseSubmarineView | Fires if visible; if hidden and flagged, hits unseen | Hidden without the flag also launches a missile. All five shipped submarines have the flag | unclear |
| E02 | 1:96A4 FireJetMissile | Fires at the run's first step | Fires at step 1, the second step | wrong fact |
| E03 | 1:9ACB FireSoldierRifle | A hidden soldier hits the player unseen | Only a hidden covered soldier does, at both steps of the aiming script. A hidden walking one does nothing | unclear |
| E04 | 1:A0AB UpdateBossFigure | Strikes from one of four screens | Screen fixed by phase (1 to 3, 2 to 0, 3 to 2); only X is random | wrong fact |
| E05 | symbol `boss_phase` $04AA | Bit 7 blocks another change until the phase is set up | Bit 7 is set when the needed figures have arrived (targets vulnerable), and when victory starts in phase 6 | wrong fact |
| E06 | symbol `message_position` $0410 | A position | Stage 0 to 4 of the talk screen; rename, e.g. `talk_screen_stage` | misleading name |
| E07 | symbol `cell_code` $6A, also LookUpDoor | Row high nibble, column low nibble | Column (maze_x) high, row (maze_y) low | wrong fact |
| E08 | 7:C0C0 UpdateFirstPersonObjects | Runs its spawner | Calls 1:AF00 UpdateGunfightShots: shot animation and hit test | wrong fact |
| E09 | 7:DF44 UpdateBedroomScene | Counter appears as `exit_code` | $29 is reused as the scene clock, $00 to $90; say so | unclear |
| E10 | symbols `player_box_flag`, `player_box_*` | $80 while the player can be hit | In gunfights this is the hit box of the gun sight; say so | unclear |
| E11 | 5:825E SlidePortraitIn | Rifle comes in from the other side | Both pictures enter from the right and move left; the rifle comes from the lower right | wrong fact |
| E12 | 5:829D HoldPortrait | Wait, then darken again | Starts the fade-out of the red words TOP SECRET EPISODE; the portrait stays | unclear |

## Corrections outside the sample

| Location | Correction |
|---|---|
| 7:FA8E ApplyShotDamage | "Protects the object for 15 counts" is wrong: about 10 frames in the helper. See L-023 |
| 5:A424 NotePeriods | Not all four last note numbers are unused: note 12 occurs 146 times. Its period is 0, so it is probably a rest |
| 85105 FadeToRed, 85150 FadeFromRed, 82586 TintPortraitRed, 82631 DarkenPortrait (file offsets, bank 5) | They fade the red words in and out, not the portrait |
| 6:B5A0 SpawnLists | Each list ends with two $FF bytes; the reader tests the second |
| file 499 SceneScreenLists | 128 bytes (0:833D and 0:83A3, 64 each) have no scene record |
| 6:A467 UpdateWallCannon | Now outdated: a helper run reached the cannons of scene $1E and they fired |
| Uncertainties | Drop L-021 and "large tables were not decoded". Item names and the type 39 effect are now confirmed in the helper |

Caller lists: 681 "From:" lists were compared by script. The mismatches are almost all calls to a second entry point. Three were not followed up: CreateDirectHit (21628), SetObjectPosition (78796), NmiEntry (114833).

## Table decoding
Scripts and raw results: `tiling.py`, `tiling.json`. Eleven regions, because two tie at 1,952 bytes.

| Region (file offset + length) | Result |
|---|---|
| Sound 91712+5807 | 69 headers and their sequences reach the exact end. 11 single $FF bytes are not reached; 17 bytes are shared by two pieces |
| Gunfight frames 29248+3474 | Exact, 151 frames |
| Strips 1221+3232 | Exact, 202 strips; scene records use 175 |
| Side frames 108642+3208 | Exact, 143 frames |
| Maze frames 79336+2568 | 59 frames, exact end; 4 bytes left over at 4:BCF8, a sixteenth sprite entry after a frame that counts 15 |
| Spawn lists 112048+2304 | Exact, 40 lists. Two records are out of column order (6:B6EC, 6:BB7A) |
| First-person panoramas 37320+2176 | 17 of 128 bytes; the one at 2:95B8 has no scene record |
| Side columns 4453, 6501, 8453, 11685 | Exact: 256, 244, 251, 244 records; every id used is in range |

## Lead outcomes

| Lead | Outcome |
|---|---|
| L-021 | Resolved, premise wrong. $930D is where the script for action 0 begins (first pointer at 1:9307), so reads there are normal. Actions stayed 0 to 2 in 8 helper runs of all four warship scenes |
| L-006 | Closed. In the scene and first-person exit records only $43 leads to $44, and only a maze door leads to $43. The stub stayed in RAM from maze through $43 and $44 in the helper. The freeze needs the level select |
| Maze items | Confirmed: crates 400 bullets, bottle full life, goggles, key, rifle (all of it plus its flag); the document is drawn as a green book. The exit to room $2C setting the key flag was not tested |
| Type 39 | Effect confirmed with a control run: stuns a standing player and sets life to 200. What the small white object is stays unknown |
| Object of exit $77 | A small human figure falls from the burning helicopter; matches the current comment |
| Identities | Seen: shark (2), diver (10), jet (12), drones (24), wall cannon (35). Type 4 (scene $3A) was not seen in two attempts; stopped |
| L-023 (new) | Suspected game mistake, below |
| L-024 (new) | Unread table parts; stay Data |

Suspected game mistakes:

| Place | Result |
|---|---|
| 4:AABE scroll height not cleared | Confirmed by reading; in the helper the height stayed at $EF |
| 4:B298 counter twice per frame | Confirmed by reading; hold of about seven frames in the helper |
| 1:A6B5 random pause overwritten | Confirmed by reading |
| 7:FADA shot B hides two sprites | Confirmed by reading |
| 7:FB00 tests two of four bullets | Confirmed by reading: FireBullet uses $58 to $64, the test covers $58 and $5C |
| 7:E693 search without an end test | Confirmed by reading |
| 6:81AA slot not given back | Confirmed by reading for SpawnTorpedo, SpawnDeltaJet and SpawnSubmarine. "Jet" means the delta jet (type 14), not the fighter jet (12); say so |
| 7:FA8E (new, L-023) | A hit overwrites loop counter X, so the loop runs on over page $03 and shortens the flash. Confirmed by reading and in the helper |

## Progression checklist
No unvisited milestone has a practical shortcut left. The only entry without a visit is the whole game without patches, deferred because the shortcuts reach every engine. The old "Continue limit (soft reset)" entry is covered by a visit in round 1. Three visits were added: wall cannons, maze items, type 39.

## Rejection review

| Claim | Decisive evidence | Rules out | Competing reading | Outcome |
|---|---|---|---|---|
| L-004: 4:80A3 and 4:B1AE have a reader | No pointer or operand to either start found in banks 4 and 7; the one match is an LDX #$80 | A direct absolute reference to the start | Indexed or computed read from further away | Stays rejected; both Data |
| L-015: code inside BIT operands as regions | Double decoding is real; the map holds one decode per byte | A region change | None | Stays rejected |
| L-016: 4:AE50 has a spare byte | Round 1 decoding uses all five bytes; not re-derived here | A spare byte | None | Stays rejected |
| L-021: a fourth warship pointer | First pointer equals $930D | A four-entry table | None | Premise wrong |
| L-024: unread table parts belong to live content | No scene, panorama or frame record uses them | Use through the known records | Leftovers of replaced content (inference) | Stay Data |

All bytes are classified, so no structural residue remains.

## Not checked
- The 500 code regions of this size outside the sample, shorter routines, and data comments in general.
- Pictures and sounds behind most purpose claims.
- No new toolkit run. All emulator results here come from the helper interpreter with patched states; they show mechanics, not natural reachability or hardware behaviour.
- Toolkit issues: none new; TK-001 and TK-002 stand.

## Next
- Commentary: apply the corrections above, then make one bounded pass over the 500 unsampled regions. At the measured rate about 50 hold an error (roughly 30 to 85), about 25 of them a wrong fact (roughly 10 to 50).
- Aim it where the errors were: symbol comments in symbols.inc, RAM bytes reused between engines, step numbers and hidden or off-screen cases, and claims about what is seen on screen (check those in the helper).
- Measure again with a fresh random sample afterwards.
- Disassembly: nothing to apply. Another redirect round is not justified by open leads.
