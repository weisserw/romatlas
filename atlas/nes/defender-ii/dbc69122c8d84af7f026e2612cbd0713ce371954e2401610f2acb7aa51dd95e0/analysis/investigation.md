# Investigation ledger

## Round 1 (disassembly, checkpoint pass-001)

Game: Defender II (HAL America 1988), NROM-128. CPU context for all PRG code:
prg_banks [0,1,0,1] (16 KiB PRG mirrored at $8000 and $C000; code executes at $C000-$FFFF;
one alias use: lda $BFFE,y at $C024).

### Method
- Static: analysis.discover_context from RESET $C983, NMI $CAA1, IRQ $CA9E
  (max_instructions 100000, use_observed=false): 5528 instructions / 11174 bytes, 0 diagnostics.
- Soundness checks on the static set: no BRK/unofficial opcodes; every "always-taken"
  branch fallthrough (lda/ldx #imm + bne/beq, clc+bcc) is also an explicit branch/jump target;
  only indirect jump is jmp ($0002) at $C052 (dispatcher over table $C000);
  only constant return-address push is $C03B/$C03F (return to $C016).
- Extra roots (gaps that decode as code and flow only into established code):
  $C016, $C056, $C161, $C25D (table $C000 entry), $CE47, $D6A9, $F8A5, $F8D1 -> +69 instrs.
  Final: 5597 instructions / 11311 bytes, one expected diagnostic (indirect jmp at $C052).
- Runtime: natural traced scenario (title, attract, 1P play, pause, deaths) fetched 3679
  instruction starts, all inside the static set (no new code); artificial game-over patch
  added 40 more starts (also inside the static set). No RAM execution observed.
- Data: every gap was inspected for consumers (indexed absolute loads, pointer words,
  immediate pointer pairs) and boundaries; see region evidence in maps/current.json.

### Region outcomes
- Code 11311 bytes (7336 Observed natural, 77 executed only under artificial patch -> Static,
  3898 Static-only).
- Data 2763, Text 70 (developer string at $C647), Padding 2256 ($FF runs), Image 8192 (CHR),
  header 16. Unknown 0.

### Uncertainties / not claimed
- Reachability of $C016 dispatcher, $C056 enqueue, table $C000 and the islands listed above
  (leads L2, L4). Structural code classification only.
- $C00A table extent (lead L3).
- C68D-C982 and FE59-FFED are classified as generic/mixed data; individual table boundaries
  inside them are not established (only the consumers listed in evidence).
- Wave-complete progression not reached (lead L1).

## Round 1 redirect (attempt r1-a, input checkpoint pass-001)

Records: analysis/redirect/r1-a/ (static-findings.md, scenario scripts, input logs,
coverage JSON, coverage-vs-map comparisons, logs). Handoff:
analysis/handoffs/round-1-redirect.md.

### Key correction
- Toolkit TI-3: NES emulator.input ignores button/pressed; round-1 "natural gameplay"
  had no controller input and was the attract demo. All round-1 statements about a
  "1P game" (Observed evidence texts, scenarios S3/S4/S5, $3E lives) describe the demo.

### Results
- Natural real game (scenario A, 1P game A, 5950 frames, deterministic replay
  verified): 4668 instruction starts fetched, all at static instruction starts
  (0 outside code); 43 Static regions (580 bytes) fully fetched, 19 partially.
- Natural 2P game B (scenario B): see natural-2p-gameB-vs-pass-001.txt.
- Artificial (RAM patches recorded per scenario): wave complete -> bonus screen ->
  waves 2-5 (tier 1-3, late terrain from wave 4), stargate warp ($DC=$80), bonus ship
  (score 20,000), game over; special groups Obj0540, Obj05E0/0600, Obj0620 spawned
  with WaveClock $EC=$40 and population below TierSpecialLimit.
- Static: L3 extent proven; L2/L4 reachability negative; $A1 invariant 0 (E897-E8CB
  unreachable via direct writers); $F90A-$F919 unread 16 bytes; song 0 never loaded;
  no ending in code.
- No classification change proposed. Provenance/evidence correction proposed (L5);
  commentary corrections (L6).

## Round 2 disassembly (input pass-001, output pass-002)

- L5-real-game-provenance verified. Natural coverage = redirect r1-a A (1P) + B (2P) + new
  round-2 C (analysis/round2/natural-1p-bot-*): every fetched start lies at a static
  instruction start (0 outside code), so no boundary is contradicted.
- Upgrades: 68 Static code regions (1988 bytes) fully fetched -> Observed; 15 partial
  regions split by decoded instruction runs (analysis.decode with the region's view) into
  56 pieces, fetched runs Observed (1356 bytes), the rest Static with notes on artificial
  fetches. Script: analysis/round2/l5-provenance.py (map.annotate edits, validated).
- Evidence corrections: all 98 round-1 Observed regions now say the round-1 run was the
  attract demo (no controller input, TI-3); 96 are also fully fetched in natural real play.
  The 13 "artificial $3E=0 lives" notes now say $3E is a sound divider and the run was the demo.
- Scenario C: natural wave completion works with a position-reading aiming bot (inputs only);
  waves 1-6 completed, tier 3, wave 7 reached; 391 of 432 previously artificial-only starts
  are now natural. Remaining artificial-only: SteerObj0540 body $D86E-$D8CA (L7).
- Remaining Static (never naturally fetched) code: 40 regions / 631 bytes, mostly the
  reachability-negative items of SF-2..SF-5 (analysis/round2/static-code-after-pass-002.txt).

## Round 2 redirect (attempt r2-a, input pass-002, no map change)

Records: analysis/redirect/r2-a/; handoff analysis/handoffs/round-2-redirect.md. Natural
(input-only) runtime and read-only inspection only; no RAM patches.
- Song 0 is loaded at game start (trace: @song0Reset, MusicIndex[0], header $FE5D-$FE61);
  r1-a SF-5 corrected. $FE59 per-frame reads are the rts dummy read at $FE58.
- LanderPickup page rule resolved statically and confirmed by 17 natural abductions in scenario C
  (16 off-screen: highest-index humanoid 256..511 px ahead of the camera in the 512-px ring).
- OBJ_09 (+9) is the sprite attribute (palette/priority) byte; OBJ_ATTR gives only h-flip;
  OBJ_TILES is big-endian. Confirmed against the OAM shadow on natural snapshots.
- L7: natural Obj0540 spawn found from a tier-3 wave with reserve ships (frame 7000 of scenario C
  + passive play); SteerObj0540 body and SteerRecordTowardShip off-screen return fetched naturally.
  Scenario C's own two SpawnObj0540 calls were refused by StartMaterialize. AdvanceRng runs in the
  idle loop (random draws depend on per-frame CPU load).
- Natural menu Up and player-2 game over fetched four more Static tails (L8).
- Static-code reachability categories: static-island-review.md (328 B no route, 65 B invariant,
  238 B gated, 133 B of which now natural).
- Coarse data blocks: finer structure is exact and already in source labels; no map change needed.
- Leads: L7 ready, L8 ready, L9 (commentary corrections) ready. No structural proposals.

## Round 3 disassembly (input pass-002, output pass-003)

Provenance only; no kind or code/data boundary change. Records: analysis/round3/ (replay.py, apply.py,
replay-log.txt, natural-*-coverage.json).
- Re-verification (not copied claims): menuup.py rerun -> MenuCursor 0 -> 3, coverage identical.
  natural-2p-p2gameover-inputs.json replayed from power-on (untraced to 9570, traced to 10190):
  GameActive 0 at end, coverage identical (2766 starts). natural-obj0540-inputs.json replayed from
  power-on: CPU RAM $0000-$07FF at frame 7000 identical to natural-C-frame7000.snap; traced 7000-8216
  coverage identical to r2-a (3713 starts). All fetches at existing Code instruction starts.
- Applied (analysis/round3/apply.py, map.annotate, validated): regions 102, 247, 238, 225, 236, 76
  fully Observed; region 104 split at instruction boundaries: $D8AF-$D8BB Observed, $D8BC-$D8BD
  Static (`lda #$34` bottom Y wrap, Y >= $D8 never reached), $D8BE-$D8C7 Observed, $D8C8-$D8CC Static
  (off-screen VX `lda #$fd; jmp`). r2-a's "$D8AF-$D8C7 Observed" overlooked the $D8BC miss.
- Net: Observed code +131 B; Static code 631 -> 500 B (reachability categories in
  analysis/redirect/r2-a/static-island-review.md; remaining gated tails not pursued, provenance only).
- No new gameplay scenarios: broad gameplay already covered (scenarios.json S1-S15); no new lead
  promised a code/data or boundary question.

## Round 3 redirect (attempt r3-a, input pass-003, no map change)

Records: analysis/redirect/r3-a/; handoff analysis/handoffs/round-3-redirect.md. Static analysis plus
natural read-only RAM polling (no patches).
- MoveFiringEnemy: shooter VY is only ever $0040/$FFC0 (wave-init table + NegateField16), so the low-byte
  sign test is the true sign; in-band rule repels the shooter from the ship's row (Y+4). Natural poll
  consistent (shooters-natural-c0.json).
- Mutant OBJ_TARGET_X has no reader (all four OBJ_TARGET_X sites and variable-index readers checked);
  IncrementTargetX on mutants is effect-free. Natural: 660 increments in 1216 frames.
- Lead L10 (comment-only) ready; recommend final acceptance with L10 in the editorial audit.
