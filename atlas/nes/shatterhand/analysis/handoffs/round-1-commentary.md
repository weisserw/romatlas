# Round 1 commentary handoff

Input: pass-001 (Shatterhand, US). Only this phase was run. The map, baseline, input ROM and toolkit were not changed.

## Scope
The whole current source is covered; no range remains.

| | count |
|---|---|
| Regions reviewed | 2222 of 2222 |
| Units reviewed | 1804 (1723 with their own comment, 81 continuations of a commented routine, 0 other) |
| Code regions | 1410, all read |
| Data regions with their own explanation | 324 |
| Data regions covered by a group | 354 (sound channels, layouts, animation scripts, picture rows, level tables) |
| Data regions explained by name and reader | 47 (mostly step tables) |
| CHR blocks | 87, identified from tile sheets and metasprite use |

Unit counts in review.json carry a `basis` field: own-comment, plain-name, group or part.
Sound sequences count as a group in the table but were decoded and read one by one.

## Verification
`commentary.py verify` and `audit`: ok, byte_identical true. reading-after.asm is fresh. This proves the bytes, not the explanations.

## Readability
Routines, branches, RAM, object fields and registers have descriptive names. No phase-1 or numbered names are left. Files open with their role; formats are explained at their first use (level data at area C, scripts at InterpretVramScript, sound at the top of sound.asm).
All short comments were compared with their code: about forty corrections in the longer ones, then 21 in the 256 remaining one-liners and 11 in longer comments read alongside. The most important: LandOnFloor marks an object as standing and does not move it, the boss fades to white and not the background, and bit 7 of the twins' step means that a wall stopped them.
The player's hit counter, formerly PlayerAction, is now PlayerHitAge. TEST MODE's boss states are named after the boss's area. 75 labels made from a parent and a suffix got their own name; 16 shared exits keep theirs and say so.

Good places to start: PlayerCrouch and UpdatePlayerControl (player-and-robots.asm), Obj_CommandoBoss (objects.asm), LastBossSceneSteps (collision-and-stage-events.asm), InterpretVramScript (level-data-and-scripts.asm).

## Remaining gaps
- 4,017 immediates stay plain numbers: animation, tile, speed, position, timer and count values. 1,009 use names, among them all found game states, stages, object kinds, directly chosen steps, shot types, palette groups and flags.
- The entries of the unrolled tile copy (CopyTiles) say only their length; there is nothing more to explain.
- Metasprites without a found user are named by appearance.

## Questions for redirect
Full list with addresses: commentary/uncertainties.md. Most useful first:
1. $0E:CCF3-CCF6 is data, not code.
2. Inline palette pointers at $0E:D42A, $0E:D6F6 and $0F:E0A2 need bank pair $0A/$0B as context.
3. The inline lists after BreakTerrainInlineSteps are terrain lists, not metasprites.
4. Wrong splits: $06:82E3-82E6 (text pointers), $05:A759 (record tail), $06:8079 (live JMP), spawn points in $09.
5. Boss D and TEST MODE: UpdateBossEnd should select state $24. A run is needed to see why it did not.
6. Are the uncalled entries, effects $15 and $17, and music $0B reachable at all?
7. Is $6E ever set, and does anything read $05E6/$05E7?

## Toolkit
TI-004: the audit rejects capital words such as FADE and DEAD as addresses. 11 constants were renamed because of it.
