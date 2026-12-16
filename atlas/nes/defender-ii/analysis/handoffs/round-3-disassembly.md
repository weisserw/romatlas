# Round 3 disassembly handoff

Status: COMPLETED (single pass; overall project incomplete pending commentary/editorial gates).
Input checkpoint pass-002; state restored from analysis/state.json (identical to pass-002).

## Checkpoint and verification
- pass-003: maps/pass-003.json (== maps/current.json == analysis/state.json), generated/pass-003,
  analysis/pass-003-verification.json: ok true, byte_identical true,
  map sha256 66faeca33959fae69b289e496054fbe9c7a6beafcd174f063bc3817d18a9ab82. map.validate ok.
- ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).
- Per bank: header 16/0; PRG0 8192/0 (Code 7326 = Observed 6990 + Static 336, Data 796, Text 70);
  PRG1 8192/0 (Code 3985 = Observed 3821 + Static 164, Data 1951, Padding 2256); CHR 8192/0.

## Work
- L7 and L8 verified by replaying the recorded natural input logs (controller input only), not by
  copying claims: RAM at frame 7000 matched the r2-a snapshot (0 diffs); all three traced
  coverages identical to the saved r2-a files; 0 fetches outside code.
- Provenance Static -> Observed, 131 B: regions 102 $D86E-$D8AD, 247 $D7B4-$D7C0, 238 $D235-$D238,
  225 $CBA9-$CBAA, 236 $D16C-$D16D, 76 $D331-$D347; region 104 split into $D8AF-$D8BB Observed,
  $D8BC-$D8BD Static, $D8BE-$D8C7 Observed, $D8C8-$D8CC Static (new region ids for the 3 tail pieces).
- Correction: r2-a recipe said $D8AF-$D8C7 Observed; $D8BC (`lda #$34`, bottom Y wrap) was not
  fetched, so L7 yields 100 B (total 131 B, not 133 B).
- Records: analysis/round3/ (replay.py, apply.py, replay-log.txt, coverage JSON). leads.json updated.

## For commentary (round 3)
- Re-align commentary/ to pass-003: only region 104 changed layout (now 4 pieces at $D8AF/$D8BC/
  $D8BE/$D8C8 inside SteerObj0540 @wrapY/@checkBottom/@offScreen); other changed regions only flip
  "; Code; Static" headers to Observed. Labels/comments unaffected. Then apply L9.

## Leads
- Consumed: L7-natural-obj0540, L8-natural-provenance-tails (both verified). Produced: none.
- Remaining Static code 500 B: reachability/provenance only (static-island-review.md); no
  code/data or boundary question open. No further disassembly work recommended.
- Toolkit: no new issues (TI-1..TI-4 unchanged, analysis/toolkit-issues.md).
