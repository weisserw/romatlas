# Round 1 commentary handoff (checkpoint pass-001)

Status: COMPLETE for current-source readability (all classified source reviewed). Final
editorial audit (review.json editorial_audit) intentionally left pending for archive acceptance.
ROM classification unchanged: 99.98% (65541 / 65552 bytes; 11 bytes unknown).

## Scope and checkpoint
- Input: maps/pass-001.json (= maps/current.json), analysis/state.json; prepared
  commentary/ (frozen before/, baseline.json, phase1-state.json). 525 regions, 531 review entries.
- Covered: entire PRG source $8000-$FFFF (all 444 code regions, 81 data regions), header,
  CHR banks (boundary notes), the 6 unknown ranges (explanatory notes only).

## Verification
- `scripts/commentary.py verify` -> ok, byte_identical true (commentary/verification.json;
  game.asm sha256 b9c45250...8fb1). reading-after.asm refreshed with `read`.

## How the source is produced
- commentary/source/game.asm = tools/cmt/gen.py applied to commentary/before/game.asm plus
  tools/cmt/ann/*.txt (symbols, labels, branch names, comments, immediate symbolisation).
  tools/cmt/review.py refreshes commentary/review.json. Edit ann files, re-run gen + verify.

## Readability assessment
- Every routine/jsr target and table head has a descriptive name and header; 460 global
  labels, 672 local labels (~85 still mechanical @loop/@skip/@return), ~200 RAM/hardware
  symbols (object field arrays, sound channel arrays, pointers), button/joypad/pickup constants,
  immediate pointers expressed as <Label/>Label. No raw RAM operands left except page bases in
  the reset clear loop. Long routines carry inline comments. Generic data blocks have
  boundary/format notes rather than per-byte decoding.
- Examples: SoundUpdate/SoundTrackStep (track/phrase format), LoadScreenDescriptor (8-byte
  descriptor), ScriptInterpreter + 34 ScriptOp* (room layouts read from CHR bank 3 via PPUDATA),
  AnimateObject (5-byte animation steps, 11 commands), DrawObjectSprites, PlayerState00..22,
  EnemyAI_*, PlaceBombFloor/ExplodeBombFloor, CheckItemPickups.

## Findings
- Gameplay mechanics: bombs ($0566) placed with B (3-s fuse, or remote with a detonator $0567);
  enemy contact/blast/Select set OxygenFastDrain (oxygen drains every other frame);
  pickups $48-$4f in rooms; every 10th $4e item starts InvincibleTimer; four type-$0d targets
  create door record 4 (hidden room via RoomForFloorTable); room layouts are scripts in CHR ROM.
- $93d7 is almost certainly the last DemoInputScript button byte (pair alignment).

## Unresolved questions (detail: commentary/uncertainties.md)
- Item meaning of KeyCount $0565 / type-$0c tiles; PowerPiece naming; SpecialMode0584 (type-$0e
  tile); CheckRoomExit branch sense; descriptor 3 usage; several flags with no reader/writer.

## Leads
- Updated L-002 ($93d7 evidence), L-004 (table heads). New L-006 (KeyCount/$0c tiles),
  L-007 (SpecialMode0584), L-008 (split data at identified heads), L-009 (room exit sense,
  descriptor 3). analysis/leads.json.

## Deferred
- Final editorial audit; data-region splitting (redirect/disassembly); sound audition; runtime
  confirmation of tentative names.

## Remaining unreviewed ranges
- None.

## Toolkit
- No new toolkit issues this phase.
