# Round 1 disassembly handoff

## Scope
Fresh workspace (Double Dribble, NES NTSC, mapper 2 UxROM, 8x16 KiB PRG, CHR-RAM).
Created baseline (maps/baseline.json, generated/baseline, verified). One disassembly pass:
traced gameplay scenarios + static analysis + structural data proofs.

## Checkpoint
- maps/pass-001.json -> generated/pass-001; analysis/pass-001-verification.json:
  ok=true, byte_identical=true, map sha256 3be3da2cfd8ad77093a726e544e75aabf65e40ac4483b5b561af68f16dea1605.
- Internal state analysis/state.json; export maps/current.json (531 regions, validates).

ROM classification: 98.65% (129320 / 131088 bytes classified; 1768 bytes unknown).
Per-bank table: analysis/progress.md. Status: incomplete.

## Findings (evidence in analysis/investigation.md)
- Fixed bank $C000: reset $C001, NMI $C036, IRQ $C08F; bank switch $C159 (ldy #n; saves
  $8000 bank-id byte to $3C, writes via bus-conflict table $FFD0); restore $C165;
  inline jump-table dispatcher $C41C (main mode $18 table $C199, sub-mode $2A table $CDA9);
  controller reader $C314/$C2E6 (double read, $F5 new / $F7 held).
- NMI per frame calls bank 1 $807A (sound driver area) and bank 2 $8154 (sprite/OAM).
- Data structures proven: 50 RLE VRAM streams (loader $C547, tables $C5C9/$C5FB) fill
  banks 3-6 entirely; bank-2 metasprite tables ($81C3, $828D, $8BCB, $8EAA, $90C4) and
  records; 5 DPCM samples ($CBC4 table, $DA40-$FFC0); bank-1 sound header table $84CC and
  sound data $8598-$92E6; per-bank ID bytes; trailer/vectors.
- Code: 21126 bytes (16818 observed, 4308 static), via local analyzer because toolkit
  discovery stops at JSR (TK-003). Tools: analysis/tools-round1/ (build.py regenerates
  regions.json from cov.json; push.py syncs it to the server map; stats.py prints the line).

## Leads
- Consumed: none (none existed).
- Produced: L-001 (fixed-bank code fragments, 110 B), L-002 (bank-0 code fragments,
  156 B), L-003 (bank-0 $B5B1-$BAF1 block, 1344 B), L-004 (bank-0 small data gaps incl.
  $8BC8 read from $D9D6, 87 B), L-005 (dunk/foul/overtime states), L-006 (bank 1/2 small
  gaps, 71 B), L-007 (sound byte-code semantics, optional).

## Unresolved questions
- Who calls the L-001/L-002 fragments (missed pointer tables, RTS-trick dispatch, or dead code)?
- Consumer and nature of bank-0 $B5B1-$BAF1.
- Runtime bank context of fixed-bank $D9D6 `lda $8BC8,y`.

## Deferred work
- Data-read trace of bank 0 $B5B1-$BAF1 (range filter [0x35C1,0x3B01)) during play/cutscenes.
- Targeted gameplay states (L-005). Natural full-length game not played (tracing ~3.4 fps, TK-004).
- Labels/commentary for routines (commentary phase).

## Scenarios visited (analysis/scenarios.json)
S01 title, S02 attract dunk picture, S03 intro, S04 1P menu, S05 tip-off (level 3),
S06 random 5-on-5 play, S07 period change, S08 half-time show, S09 loss/game set,
S10 win ending ("You are a winner"), S12 VERSUS mode; S11 overtime attempted; S13/S14 deferred.
Scripts: analysis/scenario-scripts/; snapshots: analysis/snapshots/ (same-build, local);
captures: analysis/captures/round1/.

## Why the pass ended
Easy gains exhausted: random-play coverage flattened, all large structured data was
proven, and the remaining 1768 bytes need caller/consumer research (redirect leads).

## Toolkit issues
analysis/toolkit-issues.md: TK-001 (NES emulator.input ignores button/pressed), TK-002
(discovery budget param/entry form mismatch), TK-003 (discovery stops at every JSR on
banked mappers), TK-004 (tracing slowdown).
