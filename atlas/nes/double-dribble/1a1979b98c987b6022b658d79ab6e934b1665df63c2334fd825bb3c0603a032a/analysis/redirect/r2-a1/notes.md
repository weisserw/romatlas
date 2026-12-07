# Redirect round 2, attempt r2-a1 - research notes

Input: maps/pass-002.json (sha256 312151d5...a1, identical to maps/current.json), commentary
round 2 (commentary/source/game.asm). ROM, map, internal state, source unchanged. Runtime work ran
on a copy of the state store (scratch/r2a1/state-copy.json) via tools/rpcd.py (socket
/tmp/ra1a19_r2a1.sock), configured binary /root/romatlas/target/release/romatlas.

Residual: 13 B in 11 ranges (unknown-ledger.json): L-010 (11 B lone $60) and L-011 (7:$C261-$C262).

## Pre-retry record (why this is not an unchanged replay)
- Prior method (r1-a1): absolute operands and LE words equal to the target; inline JSR $C41C
  tables; 2 indirect JMP sites. Outcome: no reference. Prior runtime: S01-S12 coverage, no fetch.
- Changed methods here: (1) RTS-trick targets (T-1) for words/operands; (2) immediate lo/hi pairs
  within 12 instructions (PHA/PHA/RTS or pointer setup); (3) split lo/hi table pairs from every
  pair of indexed loads within 16 instructions (index 0-255); (4) RAM-copied/self-modifying code
  search; (5) terminator-adjacency statistics across all classified code; (6) toolchain fill value;
  (7) runtime fetch coverage in previously deferred states (in-play dunk, free throws, tie at
  game end, modes 6/7) and a Read trace of VRAM stream 0 for the 2 bytes after it.
- Expected discriminating result: any reference/fetch/read -> proposal; otherwise terminal review.
- Stop condition: methods exhausted with no positive hit.

## Static results
- xref.txt (tools/xref.py): hits only (a) JSR $CEB6 (NullRoutine, a normal call, T-1 of $CEB7 by
  coincidence; JSR does not use the RTS trick); (b) LE words inside DPCM sample 3, metasprite
  records, VRAM streams 29/34/39/45/46 and bank-1 data blob (byte-stream noise, no pointer table);
  (c) split-table pairs whose index lies beyond the real table extent (e.g. VramStreamPtrs idx 226,
  SoundPtrTable_CBDA (6 B) idx 173) or whose "table" lands in code -> noise. No PHA/PHA/RTS
  dispatch exists in code at all. Indirect JMP sites: JMP ($0000) (DispatchJumpTable, inline tables
  closed in round 1) and JMP (SndVector) (bank-1 sound tables). Neither reaches a residual.
- ramcode.txt: no JSR/JMP absolute into RAM; immediate stores of $20/$60/$6C are object-state or
  timer values, not opcode writes. No RAM-executed code path.
- termstats.txt (tools/termstats.py): of 496 unconditional terminators followed by classified
  code, 10 are followed by an RTS; all 10 of those RTS bytes are referenced entries (6 Observed;
  4 Static, reached through jump-table words at 0:$89F5 (PlayerStateTable), $A091, $A01D, $A023 and 1:$AC4D) - i.e. every
  classified "RTS after terminator" in this ROM is a table-dispatched null handler. The residuals
  are the only RTS-after-terminator bytes without any entry.
- Fill: every Padding region in banks 0/2/7 is uniform $FF (bank tails, DPCM alignment); $60 is not
  the toolchain fill value.
- Mode table: MainModeTable entries 6 and 7 both point to $C258 (Mode6_ReturnToTitle). GameMode is
  only incremented by NextMode (called from modes 1, 3, 4) and WinnerSequence_Next (8->9); mode 5
  never advances to 6/7 and no writer stores 6/7 -> modes 6/7 have no natural entry (static).
- No overtime exists: PlayState_PeriodEndCheck sends period 4 straight to GM_GAME_SET; Mode8_GameSet
  returns to the title on a tie (CompareScores A=0).

## Runtime results (artificial RAM-patch states from analysis/snapshots/snap_midgame.json)
Coverage aggregate (trace enabled, capacity 0) checked for all 13 residual offsets after each run.
| Scenario | Patch / inputs | Result | Residual fetches |
|---|---|---|---|
| mode6 | $18=6, 120 f | $C258 fetched, title (GameMode 1) | none (exp-mode6.json, mode6.png) |
| mode7 | $18=7, 120 f | $C258 fetched (not $C261), title | none (exp-mode7.json) |
| tie | $7F4=$7F8=$10, $7F5=$7F9=0, $34=4, $58=0, $57=3; 700 f | period end -> GameMode 1 title -> attract picture; no overtime | none (exp-tie.json, tie-*.png) |
| freethrow | $6A=2, $65=$FF, $0340=$0B, $48=0, $56=$FF (StartFreeThrows effect); 666 f, B/A taps | SetupFreeThrowLineup body ($8534) ran; free-throw lineup around the key (ft-a..d.png) | none (exp-freethrow.json) |
| dunk | run_until PC=$B189 (ShotRelease, bank ctx [0,1,14,15], X=7 CPU shooter), then ObjCell[7] ($05B7)=$A5; 660 f | ShotRelease_SetNonCourtScreen ($B1B4) ran x2; in-play dunk cutscene (dunk-a.png), back to live play | none (exp-dunk.json) |
| stream0 | $2A=5 (PS_PERIOD_SCREEN -> LoadVramStream0); Read trace phys [116335,116379), 30 f | stream 0 read exactly phys 116335-116376 (42 B, ends at $FF); 116377/116378 never read | n/a (exp-stream0-reads.json) |
Debugger mutations prove no natural reachability; these are artificial-state observations only.

## Conclusion
No reference, fetch or data read for any residual byte. See the rejection review in
analysis/handoffs/round-2-redirect.md. Server stopped after the run.
