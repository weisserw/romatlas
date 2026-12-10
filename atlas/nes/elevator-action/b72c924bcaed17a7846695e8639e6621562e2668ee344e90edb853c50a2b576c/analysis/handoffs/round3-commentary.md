# Round 3 commentary handoff

- Phase: commentary, round 3 (single pass; complete for the current source).
- Input checkpoint: round3-pass-001 (maps/current.json = maps/round3-pass-001.json, sha256 e525d5c3...bfa3).
  The map changed since the round-2 baseline, so the whole round-2 commentary was archived first:
  analysis/round-2/commentary/ (diff -r identical copy), then commentary/ was re-prepared (799 regions, byte-identical).
  The round-1 archive analysis/round-1/commentary/ is untouched.
- Fresh checkpoint: round3-commentary-001 (maps/round3-commentary-001.json, generated/round3-commentary-001,
  analysis/round3-commentary-001-verification.json: ok, byte_identical true; map unchanged from round3-pass-001).
- Commented source: commentary/source/game.asm (sha256 cc9d402a097324ca6ec28479f913dfad0bc968aea56bcf9630df08522d9eb0d5);
  commentary/verification.json byte_identical true (fresh at handoff).
- Reading copy: commentary/reading-after.asm (refreshed at handoff).
- Reproduction: `python3 commentary/tools/annotate.py` (before/game.asm + tools/ann/*.txt -> source/game.asm),
  then `python3 commentary/tools/review.py`.  New this round: tools/ann/70_round3.txt; edits in 11/20/30/40/41/60 ann files.

## Scope / readability assessment
- Classification unchanged: 100.00% (40976/40976), Code 19329 (Observed 17120 / Static 2209), Data 13583, Image 8064.
  The map was not modified.
- All classified source is covered.  The round-2 commentary was carried by address onto the new layout and checked against
  the new region starts.  Instruction-level diff to round 2 is only the intended operand changes (no stale assembly).
- New/split regions (75 changed spans): every data split has its own note (format, index domain, consumer, unread bytes);
  the 32 code split points are new region headers inside routines that keep their original headers.
- Symbols: the old operand aliases ShaftTileData+3/+13/+23/+35, RiderBitMask, RiderClearMask and JumpArc+18 are replaced by
  CarStripPtrs, LinkedCarStripPtrs, ShaftTileRows(+12), LampTileRow, RiderBitMasks-7, RiderClearMasks-7 and HopArc.
  0 raw absolute/branch operands remain.  10 more immediate pointer pairs are symbolic: FloorVramTable at 3 sites, plus 7 pairs
  that round 2 missed (mostly loaded high byte first): MenuStrings, BlankTiles x2, PlayerScreenStrings, PlayerScreenStrings+5,
  GameOverString, SoundSeq_28.
- Prose fixes: 7 bare code addresses in comments became label names, the stale LayoutTablePtr comment was fixed, JumpPhase2-4
  headers were added, and the FloorShaftTable, shaft tile, player data and enemy data notes were rewritten.
- review.json: 799/799 entries reviewed (review_round 1: 431, 2: 156, 3: 212), 962 units; editorial_audit intentionally pending.
- Gate: readable explanations and consistent symbols across all currently classified source: MET.

## R4-L3 consumed
- FloorVramTable pointer pairs at $CB7C/$CB80 and $CC8E/$CC92 are symbolic ($D0B7 already was).  A fourth site at $D113/$D117
  (QueueLampTile) was found and fixed.
- FloorScrollY/FloorNametableBit: the consumer reads entries 0..30, so 9 entries are never read (was "8").
- HopArc/EnemyHopArc: the hops index n..1, so $E62F and $F27A are never read, and the last step overlaps the next table's first byte.
- EnemyActionTable: the read window $F22A-$F2AC is stated; the 80-byte end comes from adjacency only.
- $D270-$D275: note says FloorVramTable-pattern words with no reference found; role not established.
- CompareWithCarY: @CarBelowFloor was renamed @CarAboveFloor (floor numbers grow downward).  The "high byte" step subtracts the low
  bytes again, so a car above is almost always treated as far.
- Shaft-fall contract: note at $D9B9 (C=1 board; C=0 A=1 keep walking; far car, not on its bottom floor -> shaft edge, then fall).
  PlayerFallShaft says it was exercised only in the RAM-patched run r2-a1 c1h.
- StairTowardPlayer: the note now gives the replay result (dying player's flags $01 equal enemy 8's floor 1, frame 964).

## Unresolved
- Adjacency-only extents: EnemyActionTable end, BuildingRowIndex/BuildingAttrRows ends.
- Generic, role not established: $D270-$D275, $E676, $F2EC-$F2FB, $F34A-$F357, $F378-$F385, $A281, $973A, $C55B tail.
- Game meanings stay tentative: documents, lamps, getaway car, Alt animation bit.  Sequence visuals were not inspected.
- Whether the CompareWithCarY slip noticeably changes play was not measured.  Static code (2209 bytes) remains for redirect,
  e.g. EnemyFallShaft $EE3D.

## Leads
- Consumed: R4-L3 (analysis/leads.json attempt recorded; R3-L1 note applied).  No new leads from this pass.
- Toolkit: no new toolkit issues found (analysis/toolkit-issues.md unchanged, TI-001..TI-007).  The review.py/annotate inputs are
  workspace tools, not the toolkit.
