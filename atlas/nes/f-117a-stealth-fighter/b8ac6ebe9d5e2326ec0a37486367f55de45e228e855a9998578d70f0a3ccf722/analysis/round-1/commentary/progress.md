# Commentary progress

## Round 1 (2026-12-09) - complete current-source pass

Scope: all classified source of pass-001 (maps/pass-001.json; 43,976 code bytes in banks 1, 2, 3, 5, 7,
9, 11, 13, 30, 31; all data regions; 660 unknown ranges noted).

Method: commentary/source/game.asm is produced from the frozen before/game.asm by the local helper
commentary/tools/build.py using the annotation file commentary/tools/notes.txt (RAM symbols, routine and
branch names, block/inline comments, data labels, pointer tables) and tools/unknown_notes.json. The helper
only adds labels, symbols and comments (explicit z:/a: prefixes are kept), so verification stays
byte-identical. Later rounds can keep using the helper (edit notes.txt, rerun build.py, review.py) or edit
source/game.asm directly - but do not mix both without folding manual edits back into notes.txt.
tools/review.py fills review.json entries (status reviewed, summaries, source lines, routine units).

Done:
- Hardware (PPU/APU/MMC3) and ~130 RAM symbols defined and used in operands.
- 692 routines named (no address-only routine names remain); ~300 have hand-written headers, the rest
  have descriptive names plus a generated mechanical summary (callers/calls/variables).
- 1,638 local branch labels (@loop/@skip/@return plus hand-named ones); every in-bank branch/JMP/JSR
  target resolved to a label, including fixed-bank calls into banks selected by SetPrgBankA000/8000.
- Pointer tables rendered as .word label lists (JumpTableD089 sound commands, NmiStateTable, NmiSubStateTable,
  RtsJumpTableA0F9); ~60 consumer-referenced data tables labelled with format notes.
- Every data region carries its phase-1 boundary/role note; every unknown range a note (9 with concrete
  consumer evidence -> leads L-011/L-012).
- review.json: 3,055 scaffold entries reviewed with summaries/source lines; 1,183 routine units attached
  to code entries. editorial_audit left pending (final acceptance only).

Verification (final): commentary.py verify ok=true, byte_identical=true, game.asm sha256 661cd941...6fff25 (commentary/verification.json); reading-after.asm refreshed.

Deferred / thin areas: routines with only mechanical summaries (mostly small sprite/text helpers in banks
1, 5, 9, 13); semantic meaning of many data tables in the $8000 data banks; see uncertainties.md.
