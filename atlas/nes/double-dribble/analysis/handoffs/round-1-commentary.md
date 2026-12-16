# Round 1 commentary handoff

Status: COMPLETE for current-source readability (classification unchanged: 98.65%,
1768 bytes Unknown; editorial audit still pending for final acceptance).

## Scope covered
All classified source of checkpoint maps/pass-001.json (531 regions; review scaffold 575
entries incl. 44 Unknown gaps): banks 0/1/2/7 code and data, banks 3-6 VRAM streams,
header, DPCM, trailer, vectors. Every code line read; no ranges remain.

## Checkpoint / verification
- Input: maps/pass-001.json (sha256 3be3da2c...1605), frozen as commentary/baseline.json.
- Fresh verification: `python3 /root/romatlas/scripts/commentary.py verify .` -> ok=true,
  byte_identical=true; artifact commentary/verification.json.
- Reading copy: commentary/reading-after.asm (refreshed). Buildable source:
  commentary/source/game.asm.
- Source is rebuilt from commentary/before/game.asm by commentary/tools/apply.py with
  all names/comments in commentary/tools/annotations.txt; review.json refreshed by
  commentary/tools/review.py.

## Readability assessment
- 411 routine entries, all descriptively named (0 address-only routine names); headers
  explain purpose, inputs/outputs and state changes for meaningful routines.
- ~150 RAM symbols (object slot field arrays, sound channel arrays, mode/game state),
  hardware registers, GameMode/PlayState/button constants in operands; ROM data equates.
- Jump tables emitted as `.word` handler labels.
- 1201 labels; 241 branch labels remain mechanical (`_Skip/_Join/_Continue`).
- All data/padding/Unknown blocks carry role/boundary notes.

## Examples
Reset/Nmi/NmiReentrant, RunGameMode + MainModeTable, PlayStateTable (intro, menus,
tip-off, live play, half-time, pictures), LoadVramStream (RLE format), QueueVramString /
FlushPpuBuffer (PPU buffer format), SoundRequest / SoundDriverTick, BuildOamBuffer /
SortObjectsForDraw (depth sort + flicker), RunPlayerState / PlayerStateTable,
UpdateBall / BallStateTable, ShotRelease (dunk check, arc), AddPointsToScore (BCD),
StreamCourtEdge.

## Unresolved meanings (see commentary/uncertainties.md)
Player/ball state semantics (mechanical names by state number), zone geometry, sound
byte-code commands (L-007), PossessionFlags bits other than 3/6, metasprite/stream
contents (format only).

## Structural questions for redirect
1. L-003: bank 0 $B5B1-$BAF0 (1344 = 42 x 32 bytes) looks like nametable column data:
   StreamCourtEdge ($B530) streams one 32-byte column per frame for 42 columns, reading
   via word pointers at $B52B-$B52E (also Unknown; operands `ScrollEdgeTables-2/-1`).
   Bounded check: data-read trace of $B52B-$BAF0 while scrolling the court to an edge.
2. Unknown bytes read as tables by decoded code: 0:$8452 (PickZoneCell, 14 B),
   0:$8BC8 (fixed-bank FindOpenCellAhead $D9D6, 48 B, bank-0 context assumed),
   0:$9EB3 (ResetPlayerAttributes via $9EB1+X, X=2-11, 10 B), 0:$AC73 (ZoneToCellIndex,
   7 B), 1:$A58F (MenuAction_Level, 4 B), 7:$C0FC (Sprite0Template, 4 B), 7:$C3BA
   (InitNewGame, 2 B), 0:$BB6A (possible tail of TeamShortNames, 2 B).
3. Unreferenced Unknown fragments after RTS/JMP (L-001/L-002/L-006): listed in source
   with notes, e.g. 7:$C0D3, $C34B, $C3FC, $C444, $C458, $C462, $C71B; 0:$8FA2, $9F51,
   $AB29, $B16E (inside BallBouncePhysics after BMI), $B43F (after BPL); 1:$AE48, $AE99.
4. 14 fixed-bank calls to $8000-$BFFF without explicit bank selection are assumed bank 0
   (targets also decode in bank 1); a runtime bank-context check would confirm.

## Remaining gaps
None for this phase's readability scope. Optional later polish: more descriptive names
for the 241 mechanical branch labels and further semantic naming of player states.

## Toolkit
No new toolkit issues found in this phase (analysis/toolkit-issues.md unchanged).
