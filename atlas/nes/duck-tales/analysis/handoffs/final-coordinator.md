# Final coordinator handoff — terminal INCOMPLETE (workflow terminated; ROM not complete)

Game: DuckTales (NA), mapper 2 (UxROM), 128 KiB PRG, CHR-RAM. ROM sha256 c7419d5c…3367 (input unchanged).

## Result
- ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).
  The rounded 100.00% is NOT completion: bank 3 CPU $8512-$8513 (file 0x0C512-0x0C513, bytes `lda #$07`) remain Unknown.
- Per bank: banks 0,1,2,4,5,6,7 fully classified; bank 3 16382/16384 (see analysis/progress.md).
- Final map checkpoint: round-03-disassembly (maps/round-03-disassembly.json; analysis/round-03-disassembly-verification.json, byte-identical).
- Current-source commentary: round 3 complete — commentary/source/game.asm (sha256 c79f5b19…), commentary/verification.json byte_identical=true, reading copy commentary/reading-after.asm refreshed, review.json 529/529 entries reviewed. Final editorial audit (commentary/editorial-audit.md) is intentionally pending for archive acceptance.
- Gameplay: title, land select, all 5 lands, all 5 boss rooms, land-clear, full ending to "End." reached (boss rooms/ending via documented RAM patches; analysis/scenarios.json S04/S05/S08). Boss defeat by damage not observed (code-read only).
- Toolkit issues: TK-001 (NES input button/pressed form ignored, confirmed bug), TK-002 (NES static discovery stops at JSR/indexed store, missing feature) — analysis/toolkit-issues.md. Non-blocking.

## Rounds
| Round | Disassembly | Commentary | Redirect |
|---|---|---|---|
| 1 | 43.01% (round-01-disassembly) | complete | r01-a: proposals for 74701 B |
| 2 | 100.00%, 2 B unknown (round-02-disassembly) | complete (rebased) | r02-a: annotation-only leads L-R3-01..03; L-R3-04 blocked w/ rejection review |
| 3 | annotation-only (round-03-disassembly) | complete (rebased) | not rerun — see below |

## Terminal rationale / rejection review
- Decisive review: analysis/handoffs/round-02-redirect.md "Rejection review ($8512-$8513)"; ledger analysis/redirect/r02-a/unknown-ledger.json.
- Coordinator check (analysis/progress.md Coordinator log): bytes sit between `jmp $8228` and referenced entry $8514 whose load at $8516 overwrites A; no control-flow, LE-word, target-1 (RTS dispatch) or immediate-pair reference exists (all hits coincidental code operands); never executed in any traced run; no data pattern. Code-vs-data decision materially ambiguous → correctly kept Unknown. Coordinator found one tool inaccuracy (r02-a refsearch.py docstring claims split-table search that its code does not perform) and closed it with an independent search; no corrected inference or new discriminating test remains.
- Round 3 produced no new evidence (annotation/commentary corrections only), so the r02-a review remains on unchanged premises; per goal.md a further redirect would cycle on unchanged leads and was not launched.
- Reopen trigger: any new entry evidence for $8512/$8511 (lead L-R3-04 in analysis/leads.json).

## Open semantic uncertainties (non-blocking)
commentary/uncertainties.md: object-type identities, maps 7/8 game role, respawn code $85, 8 uncalled routines' reachability, ObjSpeedTable/FindSolidObjectX overlap intent, bank 5 FramePtr→RAM $04C0 entries, bank 4 block $B840, $FFEC-$FFF9, sound-stream boundaries.

## Archive readiness
archive-options.json lists additional final documents and scratch omissions. No archive, cleanup or publishing was performed.

---
Superseded (2026-12-07): see analysis/handoffs/final-coordinator-round-04.md. Offset correction: the
residual range is physical 0xC522-0xC523 (not 0x0C512-0x0C513); now Manual-fallback Data per
analysis/manual-fallback.md. Text above is retained as the historical round-3 terminal record.
