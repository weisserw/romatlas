# Handoff: round 3, commentary

Status: finished for all currently classified source. The final editorial audit is still pending by design.

## Checkpoint
- Input map: maps/current.json = maps/pass-003.json, SHA-256 e470f32128bd8c4185ea56a2b131d8fef9a77c493427784459aac84e9e13a65a. Maps, state and ROM are unchanged.
- Commented source: commentary/source/game.asm, SHA-256 80a242c96389ae57f5e2c37ab8c9c5414c6881cb822646a3057e2d005cfd684d. Reading copy: commentary/reading-after.asm. Tables that produce the source: tools/commentary/ (in sync).
- Round 2 is preserved in analysis/round-2/commentary/ and analysis/round-2/tools-commentary/.

## Scope
- Regions reviewed: 2101 of 2101 (2100 classified, 1 unknown byte with its note). Code units: 640 of 640.
- **Carried over:** all 2101 ranges have the same offset, length, kind and map label as in round 2. Before any edit the new baseline gave the round 2 source byte for byte. Every name, unit and header is still present; one branch label was renamed. The bank and evidence fields of 284 records come from the new map.
- **Reread:** all code, once, in order: 12,132 instructions (bank 0: 769, bank 2: 649, bank 4: 1381, bank 5: 1930, bank 6: 2204, bank 7: 5199). Banks 1 and 3 hold no code.
- **Not reread:** data tables. Most of their headers were seen while reading, and three were corrected; values and record layouts keep their round 2 review.
- The two "B" lines in names_b7.txt were removed; the map now gives bank 2 there.

## Changed
55 header comments, 5 new notes and 3 rewritten notes, 1 branch label, and 61 instruction operands that now use a better or symbolic name. Full list: analysis/r3/commentary-changes.json.

**Wrong before:**

| Place | Was | Is |
| --- | --- | --- |
| 6:$B00A | only Jupiter shows hostages on the plan | Jupiter is the mission that omits them |
| 5:$80E9 | climbs three pixels a frame | three pixels at the end of each seven-frame step |
| 5:$A5EE | helicopter lowers four men | a rope, then three men |
| 2:$803D, $8533 | lettering is scrolled in | the old picture is scrolled off, then the lettering is unpacked in view behind a black palette |
| 5:$9090 | the script's result stops the caller | the caller tests DemoInterrupted |
| 5:$991D | buttons count as pressed on the first frame | on every frame of the entry, which lasts one frame longer than its duration |
| 7:$CF56 | time over at 00:00 | one second after showing 00:00 |
| 7:$D092 | music resumes where it stopped | looping music restarts from its beginning |
| 7:$C954 | matches CameraX | matches RappelCameraY |
| 6:$9966, $99A2, $AC79 | groups move by frames; others may wait | groups move by calls; no enemy moves while one is in view |

**RAM names that did not match their use:**
- 0:$8021: the attract script variables (DemoEntry, DemoFramesLeft, DemoInterrupted).
- 0:$822C: ManHoldFrames.
- 7:$C6FD: the six FigureEnemy records it clears.
- 7:$C805: MapColumnHi.
- 6:$98C9, $B00A: MarkSide and MarkCell.

**Behavior a porter would miss, now explained:**
- 5:$8DF0: one enemy fills both silhouette records of his floor. Confirmed with analysis/r3/silhouette_check.py (RAM-patched).
- 6:$913D: after a rescuer is lost, enemies stand still on the rope and scope screens. Confirmed with analysis/r3/frozen_enemies_check.py (RAM-patched): 0 of 16 moved in 300 frames, 12 with the mark cleared.
- 6:$AC95: with nobody in view, the index reaches EngineFlags.
- 4:$A958: tests a searchlight byte instead of ShotActive.
- 4:$8385: a left-facing hit uses the right-facing picture.
- 0:$81E6, $833E: button presses that are ignored.
- 4:$8D67: a fifth visible light would overwrite Rank.

**From the new map and round 2 research:**
- Bank rules are stated at the readers of $8000-$BFFF: maps and metatiles bank 0, room views 1, room objects 2, sound data 3, and the caller's bank for palettes, metasprites, tile blocks, packed screens and jump tables. Where a group shares a bank, it is said once at the head of the group.
- Never-reached instructions, the fourth searchlight and 7:$DD24 are explained in place. uncertainties.md lists what was settled, including Ultimatum at Commander rank completed by play.

## Verification
- Fresh rebuild byte identical (commentary/verification.json). Rebuilding from tools/commentary/ gives the same source.
- Naming check (naming_issue in scripts/commentary.py): no address-like names. The final `audit` command was not run.

## Mistake made in this phase
I deleted the 17 .snap files in scratch/ before checking that scripts and analysis/scenarios.json name them. All 17 were made again with the route scripts in tools/routes/, from the saved inputs in scratch/n1.json (n1.snap), and with analysis/r3/make_ncmd_snapshot.py (ncmd.snap, which had no script). The new files were not compared with the old ones, because no copy existed. The new ncmd.snap gives the recorded scope result: 523 clipped frames, no lost tile. No other file was lost.

## Remaining
- Commentary ranges: none for the current map.
- Meanings still open: commentary/uncertainties.md. File 0x1C2E5 stays unknown.
- Structural questions: none. The new findings concern behavior and change no boundary, kind or bank.
- No toolkit defects were found in this phase.
