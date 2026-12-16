# Round 1 commentary handoff

Status: COMPLETE (current-source readability pass over all classified source of pass-001).
Not claimed: whole-ROM classification (still 98.60%, 7,358 bytes unknown) or final editorial acceptance
(editorial_audit pending; `audit` not run, as instructed).

## Scope covered
- Baseline: maps/pass-001.json (map sha fd7f3aa2...fdc4c), prepared with `commentary.py prepare`.
- All code: banks 1, 2, 3, 5, 7, 9, 11, 13 ($A000/$8000) and fixed banks 30/31 (43,976 bytes, 692 routines).
- All data regions: phase-1 boundary/role notes emitted at each region; about 60 consumer-referenced tables
  labelled; 4 pointer tables rendered as `.word` label lists (sound commands, NMI jobs, palette writers,
  RTS table).
- All 660 unknown ranges: boundary note; 9 carry concrete consumer evidence (L-011, L-012).
- review.json: all 3,055 scaffold entries status=reviewed with summary + source line; 1,183 routine units on
  code entries; editorial_audit pending.

## Readability assessment
- Symbols: NES/MMC3 registers plus about 130 RAM variables (NMI job system, bank shadows, joypads, sound engine,
  math, menus/career record, flight objects/weapons/alert, renderer) used in operands.
- No address-only routine names remain. About 300 routines have hand-written header prose (NMI architecture,
  main loop, bank switching, sound engine and stream format, maths, windows, menus, password codec, flight
  physics/AI, 3D view/horizon/sprite builder, HUD, landing/take-off, briefing/debriefing/promotion). The others
  (mostly small sprite/text helpers) have descriptive names plus a generated mechanical summary.
- 1,638 branch labels (generic @loop/@skip/@return plus named ones). All in-bank control-flow targets are
  labels, including fixed-bank calls into banks chosen by `LDA #n / JSR SetPrgBankA000`.
- Examples: NmiHandler/NmiStateDispatch/SetNmiDispatchDelayed (NMI job chain), SoundStreamCommand (stream
  opcode list), B01_EncodePassword/B01_DecodePassword, B03_ApplyMovement, B05_DrawHorizon, B07_LandingSequence.
- Thin spots: mechanical-summary-only helpers in banks 1/5/9/13; field-level meaning of ActivePilot and flight
  object records is inferred; which picture each NMI "LoadScreen" job draws is unknown (commentary/uncertainties.md).

## Remaining gaps
None in classified source (no INTERRUPTED ranges). The unknown ranges are documented, not decoded.

## Verification
- `commentary.py verify`: ok=true, byte_identical=true, game.asm sha256 661cd941...6fff25
  (commentary/verification.json).
- Reading copy refreshed: commentary/reading-after.asm.
- Source: commentary/source/game.asm. It is rebuilt from commentary/before/game.asm by
  commentary/tools/build.py + tools/notes.txt (+ tools/unknown_notes.json). tools/review.py refills
  review.json. Notes: commentary/progress.md, commentary/uncertainties.md.

## Leads for redirect (analysis/leads.json)
- L-011: unclassified ranges read as indexed tables by classified code. Bank 30: $D084 (APU channel bits),
  $D5FD-$D604 (attribute masks), $DB3B, $DB55-$DB5B (default pilot record). Bank 1: $AF86. Bank 5: $A13D,
  $A42A, $A43A, $B350. The consumer index domains bound their extents.
- L-012: bank 31 $F0E3-$F0F3 (physical $3F0F3-) is the end of HudPanelUpdateB's $EFF4,Y tile table (Y=$DC-$FF);
  $F0F4-$F103 still needs checking.
- L-013: labelled data regions should carry CPU views so regenerated source gives labels CPU values (TK-004).
- Still open from disassembly: L-001..L-010 (for example the L-005 RAM routine at $078D source, and bank 31 $FE02).

## Toolkit findings
- TK-004 (analysis/toolkit-issues.md): the generated NES source places data labels outside `.org`, so their
  values are physical offsets. It has no branch-target labels, and mid-routine `region_` labels break
  cheap-local scopes. Not blocking (worked around locally).
