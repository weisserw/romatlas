# Handoff: round 1 commentary

Status: **COMPLETE** for the current classified source (checkpoint round-01-disassembly; ROM
classification unchanged at 43.01%, 74,703 bytes unknown — whole-ROM classification is a separate,
still-incomplete requirement). Final editorial audit not run (reserved for archive acceptance).

## Scope covered
- All classified code: banks 3-7 (12,825 instructions; sound driver, map renderer, CHR loaders,
  task scheduler/NMI, title/land select/main loop, player state machine, object system with 67
  handler types, spawner, sprite builder, text/ending code).
- All classified data (header, vectors, bank table, 10 jump tables now emitted as label tables,
  CHR page runs in banks 0-2) and boundary/role notes for every phase-1 unknown range.
- Artifacts: commentary/source/game.asm (buildable), commentary/reading-after.asm (refreshed),
  commentary/review.json (496/496 entries reviewed, 596 units; editorial_audit pending),
  commentary/progress.md, commentary/uncertainties.md, annotation inputs commentary/notes/*.txt,
  generator commentary/tools/gen.py + review.py.

## Readability assessment
- 398 routine/entry labels with header comments (purpose, inputs, formats, bank context), 1,228
  branch labels (86 generic @skip/@loop/@return inside described routines), 221 table labels,
  no address-only auto labels; all RAM/register/ROM/window operands symbolic (RAM map in
  notes/ram.txt incl. 16-slot object field arrays $0600-$07FF); BANK_* constants at BankSelect.
- Comments are routine-level plus ~150 targeted end-of-line notes; uncertain roles use tentative
  prose ("probably", "inferred", "mechanics only").

## Checkpoint / verification
- Input checkpoint round-01-disassembly (maps/round-01-disassembly.json). Commentary baseline
  prepared via commentary.py prepare (byte-identical).
- Fresh verify: ok, byte_identical=true — analysis/round-01-commentary-verification.json
  (source sha256 4c4ac036...). Reading copy refreshed.

## Examples
- NmiIrqHandler / TaskScheduler / TaskYield (cooperative tasks, $80+4n slots).
- DrawMapColumn + BuildMetatileColumn + GetScreenDataPtr (72-byte screens in bank 4, metatiles
  at $B300 and block tables $BB00-$BF00 in LevelGfxBank).
- UpdateObjects → ObjHandlerLo/Hi (.lobytes table of ObjType00..42 handlers); PlayerStateLo/Hi.
- SoundCommand / SoundFrame / MusicReadEvent with MusicCommandTable (.word table).

## Unresolved meanings
See commentary/uncertainties.md: object-type game identities, pickup kinds, second HUD line,
sub-maps 6-8, ending flow, some sound-record fields, $A1-$A3/$A6/$AE story flags.

## Structural questions for redirect (supporting source/ranges)
1. Code-like unknown gaps reached only through calls whose return the descent could not prove:
   bank 7 $D6CE-$D6E3 (after jsr bank4 $BE00), $DC68-$DD22 (after DeathPause), $E1EC-$E1F8
   (after ShowEndingScreen tail-jmp), $E8DF-$E8E1, $FD96-$FD9C (after DrawSmallMapPiece's jmp
   into bank 4), bank 6 $8893-$889F, bank 4 $BE73+ (Bank4_FinalSequenceActor loop). Check the
   callee return contracts (DeathPause, ShowEndingScreen ends jmp BankSelect, D068 → bank4 $BD80
   ends rts) and classify the continuations.
2. Uncalled code-like gaps: $C183-$C196 (PPUCTRL NMI on/off helpers), $C24F-$C266 (fill),
   $C2C8-$C2E5 (inline dispatcher, L-R1-06), $FF8D-$FF9E (task helpers) — decide code vs unknown.
3. VerticalSectionScroll step routines: word table $CA2A (RTS-push call at $C9F2) — bound the
   table and classify the step routines inside $CA2A-$CCBC.
4. Bank-7 tables with known consumers and computable extents: ChrSetPtrLo/Hi $C358 (11 entries)
   + records; CHR stream tables $C508-$C71C; LandLayout tables $CE57-$CF92; per-land params
   $DA10-$DB35; hitbox tables $F498/$F4B8 (32+32); probe tables $D3CE/$D433; camera presets
   $DDC1 (9-byte records); ending tables $E11B-$E1AE; FF filler in bank 6 $AE14/$AE55/$AE7D.
5. Large data areas with documented formats: bank 4 screens (72-byte records from $8000) and
   messages ($B888/$B89A); bank 5 sprite/anim tables ($9681/$9779, $ADE1/$AEC1, $B1C7/$B257);
   bank 6 spawn lists/templates ($B050 pointers, $BE16 templates, $B164-$B202 timed spawns);
   bank 3 sound headers ($8A40) and streams; banks 0-3 $B300-$BFFF metatile/block tables.

## Remaining gaps
None in the current classified source. (Unknown ranges stay unknown by design; they carry notes.)

## Toolkit
No toolkit issues found in this phase (commentary.py prepare/verify/read worked as documented).
Existing TK-001/TK-002 unchanged: analysis/toolkit-issues.md.
