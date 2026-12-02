# Round 2 disassembly handoff

Status: COMPLETED (single pass; overall project incomplete pending commentary/editorial gates).
Input checkpoint pass-001; state restored from analysis/state.json (identical to pass-001).

## Checkpoint and verification
- pass-002: maps/pass-002.json (== maps/current.json == analysis/state.json), generated/pass-002,
  analysis/pass-002-verification.json: ok true, byte_identical true,
  map sha256 f660299080e4b722beb66e4cfb72db4601c43a0cc2bb75548cddfa201e6cfc7c. map.validate ok.
- ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).
- Per bank: header 16/0; PRG0 8192/0 (Code 7326 = Observed 6859 + Static 467, Data 796, Text 70);
  PRG1 8192/0 (Code 3985 = Observed 3821 + Static 164, Data 1951, Padding 2256); CHR 8192/0.

## Scope / findings
- Lead L5 consumed and verified: provenance/evidence only, no kind or code/data boundary change.
  68 Static regions (1988 B) -> Observed; 15 partial regions split at instruction boundaries
  into 56 pieces (1356 B newly Observed); 98 round-1 evidence texts corrected (attract demo,
  TI-3). Artificial (RAM-patched) fetches noted in evidence only, never as Observed.
  Regions 215 -> 256.
- New natural scenario C (S12): input-only aiming bot completes waves 1-6, reaches wave 7
  (tier 3); deterministic traced replay from power-on (state matched at 5 frames);
  5157 starts fetched, 451 beyond A/B, all at static instruction starts.
  Records: analysis/round2/ (inputs, coverage, replay log, comparisons, scripts).
- Remaining Static code 631 B (analysis/round2/static-code-after-pass-002.txt): the
  reachability-negative items from redirect SF-2..SF-5 (PPU queue $C016-$C072, islands,
  ScoreAreaSwap, IRQ, negative-score paths, falling humanoid, one SFX) plus SteerObj0540 body.

## Leads
- Consumed: L5-real-game-provenance (verified). Not touched: L6-commentary-corrections (commentary).
- Produced: L7-natural-obj0540 (deferred, low): natural Obj0540 spawn for $D86E-$D8CA provenance.

## Unresolved / deferred
- Obj0540 natural spawn (S13 attempt failed on last ship). Falling-humanoid catch (S11).
- Commentary: commentary/source was built on pass-001; pass-002 splits 15 regions, so the
  commentary scaffold must be re-aligned (labels/comments unchanged; "; Code; Static" headers
  of upgraded regions now Observed) and L6 applied.
- No toolkit issues found in this pass (TI-1..TI-3 unchanged; TI-2 slowness: ~2.3 traced fps
  on the shared host, a 15262-frame traced replay took ~110 min).
