# Round 1 commentary handoff

- Phase: commentary, round 1 (single pass, complete for the current source).
- Input checkpoint: maps/round1-pass-003.json (map unchanged; maps/current.json identical).
- Fresh checkpoint: round1-commentary-001 (maps/round1-commentary-001.json, generated/round1-commentary-001,
  analysis/round1-commentary-001-verification.json: ok, byte_identical true, map sha256 0f71890b...2099).
- Commented source: commentary/source/game.asm (sha256 da6629ba839aa09f68c85c9e807cde9b8eb01233b887d6db006b0ef8619542ba);
  verification commentary/verification.json (byte_identical true, fresh at handoff).
- Reading copy: commentary/reading-after.asm (refreshed at handoff).
- Reproduction: commentary/tools/annotate.py applies commentary/tools/ann/*.txt to commentary/before/game.asm;
  tools/review.py fills commentary/review.json.  Edit the annotation files or the source directly in later rounds.

## Scope / readability assessment
- All classified source covered: 19329 code bytes (every task, routine and shared entry has a header or a
  one-line note), 13583 data bytes and 8064 image bytes (every region has a boundary/role note, consumer
  tables labelled where starts are known).  No raw ROM jump/branch targets remain; every RAM
  operand is symbolic; hardware registers named; key constants (task ids,
  pad bits) defined.
- Branch labels: descriptive in core, scheduler, NMI, title, scroll, elevator, player, bullet, enemy spawn
  and sound routines; mechanical @loop/@skip labels remain in long enemy/player state bodies (role explained
  by the routine header).  Region provenance lines ("; Code; Observed; physical a..b") kept.
- review.json: 533 scaffold entries reviewed, 739 units; editorial_audit intentionally pending (final gate).
- Classification unchanged: 100.00% (40976/40976), Code 19329 / Data 13583 / Image 8064.

## Findings (code reading)
- Cooperative scheduler at 30 Hz logic; NMI VRAM string list + 3-tile strip queue; metasprite composer task $34.
- Object slot map (bullets 0-5, lamp/car 6, player 7, enemies 8-11, bonus 12, doors 13-16) and ObjFlags bits.
- Elevator controller task $16 with 11 real cars + 2 linked upper segments; uses its own code bytes at $C91A
  as a random table.  Building scroll engine streams rows/attributes (A46F-AA9A) at 48 px per floor.
- Player state machine (task $06): stand/walk/ride/duck/jump/stairs/shaft fall/crush/door; enemies
  (tasks $08-$0E) with difficulty from NmiCounter high byte; scoring 100/150/300/500, extra life at 10000,
  level bonus (building+1)*1000; pause; 2-player block swap $0588-$05D3; demo input script at $FF6A.
- Sound driver: 40 request bits, 6 slots, command dispatch through $F956.

## Unresolved questions
- Tentative gameplay meanings (lamps, documents, stairs, getaway car, difficulty) - R1-L8.
- $F0C0 ObjFlags+7 vs floor comparison - R1-L7.  Table extents inside generic data blocks - R1-L9.
- $A281 island, $D586 records, unreferenced fragments (R1-L2/L4) unchanged.

## Leads
- Consumed (commentary notes added): R1-L2, R1-L3 (partly), R1-L4.  Produced: R1-L7, R1-L8, R1-L9.
- Deferred: runtime confirmation, table extent splitting, final editorial audit.
- Toolkit: no new toolkit issues found in this phase (analysis/toolkit-issues.md unchanged, TI-001..006).
