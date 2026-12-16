# Round 2 — commentary handoff

Status: **complete** (full current-source readability pass over the whole ROM;
final editorial audit not run, by design).  Input checkpoint: pass-002
(maps/current.json = maps/pass-002.json; classification 100.00%, 0 unknown).

## Preservation and baseline
- Map changed since round 1, so the entire round-1 commentary directory was
  copied to analysis/round-1/commentary/ (verified identical) before a fresh
  `commentary.py prepare` (baseline byte_identical true, 1397 scaffold entries).
- Round-1 notes carried by bank:CPU address (physical identity) and rebuilt on
  the new baseline; stale notes about formerly unknown ranges were rewritten.
  Method and tools: commentary/progress.md "Method".

## Scope covered
- New code (pass-002): bank-0 sound driver additions (jump block $8568,
  envelope duty command, special commands $80-$8C, stream commands, all 30
  effect scripts with records), bank-13 boss handlers $A12E-$A807, bank-12
  $977A, residual code bytes ($9334, $9652, $97F8, $A4FD/$A530/$A5E3/$A66B,
  $C9C0, $C9D6, $CE01, $E849, $FA61, $FEF5) and the newly called $DABE.
- New data structures, explained with formats near the structure:
  LevelHeaderTable (32-byte field layout), level map column tables/column
  definitions/run tables/overlays/parameter blocks/spawn lists/metatile sets
  (banks 4-11, 13), SongTable + song headers + channel streams (bank 1), sound
  tables (periods, priorities, presets, envelopes, vibrato, pitch envelopes,
  DMC, noise drums), animation data (AnimTablePtrs format block), bank-3 RLE
  nametables, card world blocks/text, story messages and text-line templates,
  TextFade tables, bank-8 title data and palette sets, StatusBarTemplate, demo
  input, bank-12/13 operand tables.
- Depth gap closed: all derived `_Skip`/`_Cont` branch labels in every bank
  (sound driver, enemy/boss handlers, animation engine, fixed banks) now have
  descriptive names; inline comments rose from ~65 to 551.

## Readability assessment
- 942/942 code entry points descriptively named; 825 local labels (150 keep
  routine-prefixed `_Loop`/`_Return` names); 257 data labels; 338 RAM/PRG-RAM
  symbols; 429 routine/structure headers; no raw RAM operands except one
  deliberate `lda z:$ff` (commented as a probable bug).
- Every data region carries a one-line role (structure name/format) or a
  format header; generic data keeps short boundary/uncertainty notes.
- review.json: 1397 entries + 1197 units, all reviewed; editorial_audit pending.

## Verification
Fresh `scripts/commentary.py verify`: ok true, **byte_identical true**
(commentary/verification.json).  input/game.nes unchanged (workspace hash
check passes).  Reading copy refreshed: **commentary/reading-after.asm**.

## Examples
- `SndStreamRead` header: full music stream grammar; `SndStreamCommandTable`
  lists all 28 commands with operands; `SndEnvelopeRead` gives the envelope
  stream format.
- `Sfx0A_JumpStart` / `Sfx0A_Jump`: effect $0A (Felix jump), pulse preset $17.
- `LevelHeaderTable`: field-by-field layout; level map spans name the round set.
- `BossFireControl`: per-second shot timer, interval shrinking every 10 s,
  BossShotInterval/BossShotTimer RAM names.
- `StateList_Type27`: boss kind per world (state = world + 3).
- `ObjCollideAll_*`, `FelixFloorCheck_*`, `RoundStartMode_*`: branch-level names.

## Unresolved meanings / questions for redirect
(details and suggested checks: commentary/uncertainties.md)
1. Bank 8 $86B0-$86CF: evidence says palette, only consumer is the status-bar
   template copy (role correction; classification unaffected).
2. Bank 3 $BA5F stream is referenced by template $E8CC (evidence says
   unreferenced).
3. Bank 3 $B780-$B781 shared by card text and the $E8C0 RLE stream; region
   boundary at $B782 splits the stream.
4. Bank 1 $A000-$A015 is probably noise drum pattern 12 (NoiseDrumTable entry 12
   -> $A001) - specific role for the L021 generic data.
5. Bank 3 $B1F7-$B225 has a consumer (TextSequencerStep_Load) - specific role.
6. Structural doubt: lone unreferenced RTS bytes ($9334, $A4FD, $A530, $A5E3,
   $C9C0, $E849, $FEF5) are code by pattern only; the evidence policy says an
   unreferenced return opcode lacks sufficient structure on its own.  Weaker
   doubt for the unreferenced sibling-shape code ($8568 block, $9652, $97F8,
   $A66B, $C9D6, $CE01, $FA61, bank 12 $977A).
7. $80 lead-in bytes (bank 4 $8231, bank 6 $8000, bank 13 $A8EC): check
   consumption by the column grammar.
8. Optional runtime: boss visit to confirm the world->state mapping and who
   sets boss state 2.

## Remaining gaps
No unprocessed source ranges.  Not done: final editorial audit (reserved);
runtime confirmation of boss/SFX roles; meanings of LevelHeaderTable +30/+31,
SndStreamParamDD/E1 (written, never read).
