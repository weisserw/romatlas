# Round 1 redirect handoff

Attempt: analysis/redirect/r1-behavior-and-evidence/ (plan.md, findings.md, tools, inputs, logs). Input: pass-001-final and the round 1
commentary. The map, state, commentary and ROM were not edited. "Findings" numbers refer to findings.md. In this file "patched" means RAM was set;
everything called unpatched used controller input from reset, usually with the game's own title code to reach a stage.

## 1. Map corrections proposed

One (lead R1-L4, ready). Nothing else in the map was contradicted.

Split UnusedNoise7_12, file 129808-130096, 7:FB00-FC20, 289 bytes:

| File | Length | CPU | Type | Note |
|---|---|---|---|---|
| 129808 | 256 | 7:FB00-FBFF | Data | noise, keeps its label |
| 130064 | 32 | 7:FC00-FC1F | Padding | all $FF |
| 130096 | 1 | 7:FC20 | Data | $00, the byte `STA $FC20` at 7:C394 writes to; suggested label SoftResetWriteTarget |

Evidence: soft-reset.log (A = 0 at the store), ROM bytes, noise-check.log. Why the byte is there (avoiding a bus conflict) is an inference.

## 2. Commentary corrections

Wrong:

| Location | It says now | Evidence | Suggested |
|---|---|---|---|
| 7:EEC9 OverworldLoop, after the Hook fight | "Losing to Hook ends the game at once: no continues are left." | fight-ends.log: one life lost, continues 0, map again with the remaining life | "Losing to Hook also takes all continues. Play goes on while lives remain, but the next game over is final." |
| 7:C391 SoftReset | "The stray write to ROM space reaches the MMC1; its value is whatever StopMusicThunk left in A." | soft-reset.log: A is 0, and so is the ROM byte | "StopMusicThunk always returns with A = 0, and the byte at $FC20 is also 0, so this write to the MMC1 has no bus conflict." |
| 3:9745 PirateStagger | "The variants tested here, $19 and $1B, do not exist, so staggering pirates never fall off an edge." | Findings B4 | "$19 and $1B are the object types of the two pirates that leave edges, but the code compares them with the variant. The test never matches, so staggering pirates never fall off an edge." |
| 4:B320 UnusedNoise4_00 | "No code or pointer refers to it." | reader-extents.log, 40 bytes | Add: "At the bottom of the Hook's cove the map readers fetch the first 40 bytes as the row below the map." |
| commentary/uncertainties.md | Pitch carry at 6:8615; Hook's write at 2:A2E9; rock barrier at 3:9E9A | instruction addresses | 6:8627; 2:A2EB; 3:9EA0 |

Names (InitCrab and others are guesses from pictures; these are better guesses, still not certain):

| Location | Now | Suggested |
|---|---|---|
| 3:9F9C, 3:9FBD, 3:9FDF | InitCrab, UpdateCrab, CrabFrames, "crab-like creature" | InitCaveSpider, UpdateCaveSpider, CaveSpiderFrames; "spider-like creature that crawls over the cave walls" |
| 3:AB45, 3:AB58 | InitHangingBall, UpdateHangingBall, "a ball in the tree tops" | InitHangingAcorn, UpdateHangingAcorn; "an acorn that hangs in the Nevertree". FRAME_ROUND_BALL is shared with other balls and can stay |
| 3:AB72, 3:AB97 | "probably a bee" | Keep the names; say "a white-bodied stinging insect, called a bee here" |

Additions:

| Location | Add |
|---|---|
| 0:8105 DrawStageMarkers | "The loops start at index 27, one past the 27 flags. For player 2 that byte is SfxRequest. When it is set, DrawStageMarker takes two code bytes as the address and writes tile $A8 to $2020, in the hidden left column." |
| 1:820E WalkAcceleration | "Class $FF, solid ground and the snow floor of the winter stages, indexes far past the table and reads $C9 from UpdatePlayer. Peter then reaches full speed in two frames. A port must keep this." |
| 3:B1E1 InitFlame | "ObjFrame is not set, so the first picture uses the frame number of the slot's previous object." Found from slot contents; see section 3 |
| 1:8A23 ApplyConveyor, 1:8AA6 TestControlSwapTile | "No stage map contains this tile class." Classes 13, 17, 22 and 25 are absent as well (19, 20 and 23 are the conveyors and the swap tile) |
| 3:9800 PirateClimbDown, 3:984A PirateThrow | "Started only from PirateUnreachedChecks, so it never runs." |
| 2:A2E6-A2ED Hook's fall | "The main loop only tests the sign, so $78 still counts as a win. The final delay is missing, and the scene fades at once." |
| 7:C514 ProcessVramQueues, flying player | "After a flight one last frame can be copied with bank 0 selected. Nothing of it was visible." |
| 1:83C6 SwayCamera | "Both stages are built on ships (masts, rigging, gun ports), so this is probably the rolling of the ship." |

Confirmed at runtime, no change needed: rock barrier always pushes left, third swim probe ignored, rolling ball fraction in slot 0,
reversed limits in DrawObjectSpriteWideCull, ShoveActive never set, 3:95E5 never reached, pitch carry never taken.

## 3. Open questions

| Question | Further work? |
|---|---|
| SfxStart 6:804C noise test | No. Static reading is clear (X is 0-3); not tested at runtime |
| InitFlame as the source of the bad frame | Optional. The overrun was observed; the object was identified from slot contents, not traced from creation |
| Origin of the noise bytes; single bytes at $xFF9; 6:87B5 | No. No consumer in any run or in static search |
| On-foot stage or a whole game cleared without the title code | Optional (R1-L6). Milestone only, no effect on map or comments |
| Frames, sounds and messages in the 71 data regions never read | No. Static pointers already give their roles |

### Review of rejected or unresolvable claims

**"The 25 code regions never fetched might be data."**
- Decisive evidence: each decodes completely, ends in a return or jump, has branch targets on instruction starts and fits exactly between known neighbors. The seven stub copies are byte-identical to the stub that runs in bank 7.
- Rules out: random or tabular data, for all but the six single-byte `rts` regions.
- Independent constraint: the longer ones work on variables that executed code also uses (PadHeld, ControlsSwapped, sound channel state).
- Strongest competing interpretation: a single $60 byte could be a data byte. Four of them are handler table targets; 3:9442 and 6:84A0 have no reference.
- Conclusion: Code stands, statically supported. Reachability is not claimed.

**"The noise regions hold code or data with a role" (11643 bytes).**
- Decisive evidence: no read or fetch in any run except the 40 map bytes above; no operand refers into them except $FC20; at most 4 distinct mnemonics before a return.
- Rules out: code, and any table used by the traced readers.
- Independent constraint: the fill polarity flips every 256 bytes, independent of content.
- Strongest competing interpretation: leftover build data. Nothing shows structure.
- Conclusion: generic Data stays.

**"SwapLeftRight, the conveyor and the control-swap tile work somewhere."**
- Decisive evidence: the tile classes are in none of the 16 stage maps and no class table.
- Rules out: any use in the shipped stages.
- Strongest competing interpretation: a map changed at run time. Map data is read from ROM only.
- Conclusion: rejected.

## Milestones and coverage

- Unpatched: node 19 cleared, all seven flights, Rufio, Hook with ending and credits, player 2 turn, all 25 nodes entered, soft reset.
- Patched: high-score name entry, exit sequence of an on-foot stage, full plank scene.
- Not reached: an on-foot stage cleared by play (best 3 of 4 and 4 of 5 items).
- Instruction starts fetched: 16203 of 18763 unpatched (was 6109), 17386 with patched runs (was 11134).
- Code regions never fetched: 25 of 505 (was 153).

Toolkit issues: none found.
