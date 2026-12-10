# Commentary progress

## Round 1 (2026-12-09), baseline pass-001

### Method (resumable)
- source/game.asm is generated from the frozen before/game.asm plus the curated
  notes in notes/*.txt by tools/build.py: routine/branch/data labels, RAM and
  hardware symbols, controller/game-mode constants, bank cross-references
  (xref), routine headers, inline comments, region notes and bank context.
  Only comment/label/.org/.reloc/equate lines are added; bytes are unchanged.
- Rebuild: `python3 commentary/tools/build.py`, then
  `python3 /root/romatlas/scripts/commentary.py verify <workspace>`; refresh
  review.json with `python3 commentary/tools/review.py`.
- Hand edits to source/game.asm are overwritten by the next build.  Later rounds
  should keep editing notes/*.txt (or stop using build.py deliberately).
- tools/units.json: 916 units (823 code entry points, 93 data labels) with
  physical offsets and source lines; review.json is filled from it.

### Scope covered (all currently classified source)
- Fixed banks 14/15: reset, NMI/IRQ splits, main loop and all 8 game modes,
  title/attract demo, VRAM command queue (3 command types), banking stubs,
  controllers/demo input, object dispatcher, story text printer, round card,
  Continue screen, camera and column streaming, map decoding, spawning,
  collision lookup, round start/play/death/goal logic, Felix control, physics,
  power-ups, items, score/lives, sound glue.
- Bank 0: level header loader and the sound driver (music sequencer, stream
  commands, envelopes, effects, APU output).
- Bank 2 animation/metasprite engine; bank 4 demo input; bank 8 palettes/fade;
  bank 10 new-game init; bank 13 projectile spawner.
- Bank 12: object helpers (gravity, movement, probes, object-object collision)
  and every object state handler, with type-level role descriptions.
- Data regions: labels for referenced tables, static readers, phase-1 evidence
  or bank context; unclassified regions: range, consumers and bank context.
- 332 RAM/PRG-RAM symbols (object fields, sound channel arrays, game state);
  no raw RAM operand remains.  All 823 code entry points have descriptive names
  (no Sub_XXXX left); 296 are `_ContN` labels where a phase-1 region boundary
  splits a routine.

### Names/interpretations changed during the pass
- $0040/$0041 are sprite/background palette sets (not an APU value).
- $062C/$066E are X/Y position fractions; $6F00 is a RAM-built VRAM command.
- MergeStartIntoPad has a caller (type $1B scripted sequence).
- RoundIndex $13 is 8-1 (auto-scroll round), $16 is 9-3.

### Readability limits (editorial follow-up)
- Branch labels inside routines are derived (`_Loop`, `_Skip`, `_Return`)
  except where hand-named; inline comments are concentrated in the fixed banks.
- Sound driver command handlers and several enemy handlers are named and
  described at routine level only; enemy roles are inferred from code.

### Verification
- Fresh `commentary.py verify`: byte_identical true (see verification.json).
- Reading copy refreshed: commentary/reading-after.asm.

### Deferred / unresolved
- See uncertainties.md (redirect questions 1-5).  Classification unchanged.
