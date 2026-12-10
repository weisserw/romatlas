# Round 3 - disassembly handoff

## Scope

One disassembly pass covering ready proposal P-4 (L-001) from the round-2 redirect
(analysis/handoffs/round-002-redirect.md; evidence in analysis/redirect/r002-a/fragment_review.txt and population.txt).

- Input: analysis/state.json (pass-002 state).
- The baseline was not recreated, and commentary/ was not touched.
- No gameplay was replayed. All milestones were already visited (S-R2-01), and execution cannot discriminate the residual bytes.
- I checked the ROM bytes and the enclosing routines in commentary/source/game.asm. The BvGravity twin was compared for $E058.

## Checkpoint and verification

- Checkpoint **pass-003**: maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json
  - ok=true, byte_identical=true
  - map sha256 999fa427e4b8c3b839891c4d2d227513185e749bf0e3c9a3fbaf89dff922bfa4
- map.validate ok. The CLI `map validate` (through checkpoint) is ok.
- analysis/state.json is saved and maps/current.json is exported.
- input/game.nes sha256 is unchanged (9820714c...).

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

The exact figure is 99.9992%. Status: **incomplete**, with 2 bytes unknown.

## Per-bank counts (classified / unknown)

| Area | Classified / unknown | Breakdown |
|---|---|---|
| Header | 16 / 0 | Data 16 |
| PRG bank 0 | 16384 / 0 | Code 574 Obs + 140 Static, Data 15670 |
| PRG bank 1 | 16384 / 0 | Code 696 Obs + 464 Static, Data 15224 |
| PRG bank 2 | 16384 / 0 | Code 2337 Obs + 1455 Static, Data 12592 |
| PRG bank 3 | 16384 / 0 | Code 654 Obs + 280 Static, Data 15450 |
| PRG bank 4 | 16384 / 0 | Code 1523 Obs + 121 Static, Data 14740 |
| PRG bank 5 | 16384 / 0 | Code 62 Static, Data 16322 |
| PRG bank 6 | 16384 / 0 | Code 1512 Obs + 612 Static, Data 14260 |
| PRG bank 7 (fixed) | 16382 / 2 | Code 8142 Obs + 1239 Static, Data 7001 |
| CHR | 131072 / 0 | Image |

Totals: Code 19811, Data 111275 (including the header), Image 131072, Unknown 2.

## Per-fragment decisions (P-4 review against evidence-policy.md)

Every accepted fragment uses the same settings:
- Code, provenance Static, confidence 1, no label.
- Comment: "unreferenced instruction fragment; no known reference; reachability unknown (not observed)".
- The evidence field cites r002-a.

None is claimed Observed or dead. In each case the claim is structural role only.

| Fragment | Region id | Decision | Reason |
|---|---|---|---|
| 2:$9A97 (39591) `pla` | 1277 | **Accepted** | See (a) |
| 2:$94C3-$94C4 (38099-38100) `clc;rts` | 1276 | **Accepted** | See (b) |
| 7:$EC37 (126023) `rts` | 1279 | **Accepted** | See (c) |
| 7:$E058 (122984) `rts` | 1278 | **Accepted (weakest)** | See (d) |
| 7:$C1C4-$C1C5 (115156-115157) `cli;rti` | n/a | **Stays unknown** (L-013) | See (e) |

**(a) 2:$9A97 `pla`.** This is the strongest of the four. The byte sits inside the BvDrawWakes body:
- The tile is pushed, and each sibling arm ($9A7E, $9A89, $9A90) starts with `pla`.
- @next ($9A98) loops and then runs `rts`, so the stack must be balanced when control reaches it.
- `pla` is exactly the 1-byte "discard tile" arm.
- No consumer was found, and no filler model predicts $68.

**(b) 2:$94C3-$94C4 `clc;rts`.** The fragment follows BvJumpStart's `sec;rts`, and BvJumpStart is JSR-called.
- This is a 2-instruction flag-return pair idiom.
- A referenced twin exists in the fixed bank: `sec;rts` at $DE1B followed by `@none: clc;rts` at $DE1D.
- No consumer was found and no filler model fits.
- I did not claim that callers use the carry; the code claim does not need it.

**(c) 7:$EC37 `rts`.** The byte is inside the JSR-called TdAnimatePalette.
- The `jmp @copy` at $EC34 skips only this byte.
- An exact referenced twin is 2:$9B6E: a jmp over `@return: rts` at $9B71.
- `rts` is the routine's correct exit, and no consumer was found.

**(d) 7:$E058 `rts`.** This is the weakest fragment. It sits between routines, after TdAirborne's final `rts`.
TdAirborne is JSR-called from 7:$DECE.
- **Supporting:** 5 `rts;rts` pairs elsewhere in the ROM have a referenced second `rts`. Those twins predict the exact byte $60.
- **Supporting:** none of the 50 small in-code non-code islands lacks a consumer (population.txt H), and no filler model predicts $60.
- **Counterweight:** the bank-2 twin BvGravity has an identical tail without the extra `rts`. I judged this neutral:
  TdAirborne has its own prefix and differs anyway, and a byte-identical twin does not make an extra
  code byte into data.
- **Verdict:** the code hypothesis predicts the byte value, and the data hypothesis has no support. This is
  more than "an unreferenced return opcode alone", so the fragment is accepted. If a consumer or filler
  mechanism is ever found, revisit it.

**(e) 7:$C1C4-$C1C5 `cli;rti`.** No new evidence was found: no vector, pointer, reader or build artefact.
- The contract check still fails: `rti` is the wrong exit after the JSR-called SetMmc1Control.
- No IRQ vector points here, and `cli` is used 0 times in code.
- I reuse the r002-a rejection review unchanged.

## Leads

- **Consumed:** L-001, now verified.
- **Updated:** L-013 gets an attempt note ("not reopened") and stays blocked.
- **Produced:** none.
- **Still open:** L-002, L-007 and L-010 (semantic or labels only). L-004 and L-013 are blocked.

## Unresolved (exact unknown range, physical)

| Physical | CPU address | Bytes |
|---|---|---|
| 115156-115157 | $C1C4-$C1C5 (fixed bank 7, context [null,null,14,15]) | 58 40 cli;rti |

This range reopens only with a vector, pointer or reader reaching $C1C4, or an external build artefact.

## Deferred to commentary

Refresh the 4 notes that still say "unknown", in commentary/source/game.asm:
- line ~2804 ($94C3)
- line ~3754 ($9A97)
- line ~12155 ($E058)
- line ~14234 ($EC37)

These places are now Code regions in pass-003. The generated source emits them as instructions with region_* labels.

## Toolkit

No new issues this pass. One analysis.decode call failed because I passed context without cpu_address; that was a
caller error and the API reports it correctly. Earlier entries TI-001..TI-008 are unchanged. None of them is a blocker.
See analysis/toolkit-issues.md.
