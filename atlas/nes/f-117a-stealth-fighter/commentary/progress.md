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

## Round 2 (2026-12-09) - complete current-source pass on pass-002

Baseline: maps/pass-002.json (sha256 241c639d...56cd) differs from the round-1 baseline (pass-001), so
the whole round-1 commentary directory was first preserved as analysis/round-1/commentary/ (copied and
compared with diff -r before removal) and a fresh baseline was prepared with `commentary.py prepare`
(3,059 scaffold entries, byte-identical baseline).

Carry-forward: all 2,395 pass-001 regions are unchanged in pass-002 (same offsets, lengths and kinds;
only 39 code regions changed provenance Static -> Observed), so every round-1 name, comment, data label
and review entry was carried by physical range: tools/build.py + tools/notes.txt were copied from round 1
and re-run against the new before/game.asm, and tools/review.py carries the round-1 review credit for
identical (offset, length, kind) entries. No carried record needed invalidation; carried notes that
referred to formerly unknown bytes (RestoreWindowRow's masks, AtanTable extent, B05_EnemyMarkerTiles,
B01_RankScoreThresholds) were revised.

New in round 2:
- 10 new code regions (174 bytes) named and explained: DeadJmpPostMissionA/DeadJmpReset/
  DeadJmpSortieStart (bank 31 dead JMPs), FillNametableFF ($EBE3), UploadAttributeTable ($EC04),
  SplitTensUnits ($D9CD), B05_ShapeStepUnusedCase ($A942, dead rotation case), and the unreferenced
  sound stubs UnusedSq1Stream8443/8514/8602/8B81 and UnusedSq1Stream8756/UnusedNoiseStream88C7/
  UnusedTriStream88B8/UnusedSq2Stream8832. Former local targets that became global were named
  RunPostMission ($E209), StartSq1Exclusive ($CE2F), B05_ShapeStepNegated ($A95F), B05_ShapeStepEmit ($A9D5).
- 654 new data regions: consumer-bounded tables got labels/format notes (B01_LevelChoiceBits,
  B05_HeadingRotationCase, B05_BitMasks, B05_EnemyMarkerAttrs, B05_LockBracketTable, ApuChannelBits,
  AttrQuadrantMasks, DefaultBestPilotTail, DefaultPilotRecord, HudPanelB/C/DTiles; extended
  B01_RankScoreThresholds and AtanTable); stale code images B07_StaleCodeImageBD84 and
  StaleCodeImageFE00 labelled and explained; bank-30 $C000 data identified as DMC sample bytes
  (DmcNoiseSample; lead L-021). The ~630 generic pockets/fillers carry a short boundary note; the
  shared pass-002 control contract is stated once in the source header instead of 600 times.
- Round-1 backlog: all 447 routines that had only a generated "mechanical summary" now have
  hand-written header comments (sound commands/PCM pieces with stream/sample parameters, NMI job steps
  with CHR banks/nametable sources/palettes, window system, password codec, menus, flight controls,
  enemy spawning, renderer helpers, outcome scenes). No mechanical summaries remain.
- Operand symbols: pointer-table reads now use JumpTableD089/NmiStateTable/NmiSubStateTable; HUD panel
  reads use HudPanelBTiles-$DC etc. (new `B<n> ADDR = expr` operand-override directive in build.py).
- review.json: 3,059 entries reviewed (2,395 carried, 664 new with a "Round 2" summary prefix); 1,294
  units (routine units on code entries, new data-structure units for labelled tables);
  editorial_audit pending.

Tools: build.py gained shorten_evidence (short pocket notes + header contract), DATA_UNITS
(tools/data_units.json), table-aware operand symbols and OP_OVERRIDE; review.py carries round-1
credit and attaches data units.

Remaining known limits (not gaps in coverage): absolute operands into the $8000 data window stay
numeric (the mapped bank depends on context; stated in the source header); semantic meanings listed
in uncertainties.md.

Verification (round 2, final): commentary.py verify ok=true, byte_identical=true, game.asm sha256 e67f9d98...51a2 (commentary/verification.json); reading-after.asm refreshed.

## Final acceptance (2026-12-09) - editorial audit

Sample-based final editorial review (details in commentary/editorial-audit.md); review credit from
rounds 1-2 reused. Fixed: Observed-vs-reachability wording and ZP scratch note in the source header;
raw handler addresses in RadarMode/PanelMode/AutoMode/NmiSubStateTable notes replaced by labels;
FlightEndCheck landing-site description corrected and its `jsr a:$a000` symbolised; ReadJoypads uses
ActivePlayer. Regenerated with tools/build.py + tools/review.py. editorial_audit set to reviewed.
