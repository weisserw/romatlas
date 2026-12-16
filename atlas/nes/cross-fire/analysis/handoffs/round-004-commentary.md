# Round 4 commentary handoff

Status: **complete** for current-source readability on checkpoint pass-004. The editorial audit was not run; it is
reserved for final acceptance. Classification is separate: the ROM is still incomplete (1 unknown byte, bank 2
$8E6E, physical 20094; accepted residual L-R2-001).

## Scope and method
- maps/current.json and analysis/state.json (pass-004, sha256 5a370167...63b9) differed from the frozen round-3
  baseline (pass-003). Change: provenance only, 38 code regions (2325 B) Static->Observed from artificial-state
  traces; no kind or boundary change.
- The entire round-3 commentary was preserved intact at `analysis/round-3/commentary/` (moved, 10 MB). A fresh
  baseline was prepared with `commentary.py prepare` (1349-entry scaffold, same offsets/lengths/kinds).
- Names and comments carried by physical range (overlay commentary/annotations/*.txt keyed by PRG bank + CPU
  address). First rebuild differed from round-3 source only in the 38 regenerated provenance headers; no carried
  comment claimed those regions were unobserved, so none needed invalidation.
- Review credit carried by identical (offset, length, kind) from round-3 review.json: 1187 round 1, 59 round 2,
  98 round 3, 5 round 4 (revised). 1349/1349 reviewed, 855 units. All classified source covered (16 PRG banks,
  header, vectors, CHR).

## What changed (L-RD3-002, consumed)
- `BossC_End` (bank 10 $97DC): tested (r3-a S26) - boss C's end leaves ProgressFlags $05CB=0 and scrolling
  resumes; boss C is the first of two bosses in round index 1.
- `BossD_End` (bank 10 $9FD2): opens the round-index-1 exit; $05CB=1 ~120 frames after the kill, map ends at
  column 272, walk-off starts round index 2 (S27).
- `BossB_Defeat_End` (bank 10 $8E69): $05CB=1, round-index-0 map ends at column 240, walk-off -> helicopter
  pickup -> round index 1 (S28).
- `GameLoop_CheckExit` (bank 0 $8482), `AtRightScreenEdge` ($9633), the `ProgressFlags` RAM comment and the
  bank-9 boss life-cycle banner updated: every boss end except boss C opens the exit.
- commentary/uncertainties.md: the boss C "not tested" item is resolved; a round-4 section notes the kills were
  emulated (lethal-hit injection) with natural walk-offs, and that the 38 promoted regions are artificial-state
  only. analysis/leads.json: L-RD3-002 marked consumed.

## Verification and reading copy
- Fresh `commentary.py verify`: byte_identical=true, source sha256
  51f2e23e796df50eecff27473990b82ef92c1fd0d83adfbe5e55fa111e6622e7 (commentary/verification.json).
- Reading copy refreshed: commentary/reading-after.asm.
- input/game.nes, maps/ and the toolkit were not modified.

## Unresolved meanings (commentary/uncertainties.md)
Unchanged from round 3 apart from the resolved boss C item: inferred game meaning of boss movement scripts,
unused StateTable entry-17 words, SndCmd_Halt purpose, static-only routines without callers (L-C2-001), RAM $D0,
PaletteFlashTables+48, small generic data owners, natural reachability of the brake/round-3 end (L-R2-002).

## Remaining gaps
- None in current-source readability.
- Classification: bank 2 $8E6E (1 B) unknown, explained in source (L-R2-001).

## Next
No open commentary leads. Final editorial audit / archive acceptance is the natural next step.
Toolkit: no new issues (analysis/toolkit-issues.md unchanged).
