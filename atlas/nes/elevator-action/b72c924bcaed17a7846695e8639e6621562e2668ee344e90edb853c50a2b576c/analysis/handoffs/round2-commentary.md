# Round 2 commentary handoff

- Phase: commentary, round 2 (single pass; complete for the current source).
- Input checkpoint: round2-pass-001 (maps/current.json = maps/round2-pass-001.json, sha256 15260f8e...c249).
  The map changed since the round-1 baseline, so the whole round-1 commentary was archived first:
  analysis/round-1/commentary/ (diff-identical copy), then commentary/ was re-prepared (741 regions, byte-identical).
- Fresh checkpoint: round2-commentary-001 (maps/round2-commentary-001.json, generated/round2-commentary-001,
  analysis/round2-commentary-001-verification.json: ok, byte_identical true).
- Commented source: commentary/source/game.asm (sha256 1c94d713e0a33193d2654cc65361310d76278a786f5bf369515d1debc1e8e1b4);
  commentary/verification.json byte_identical true (fresh at handoff).
- Reading copy: commentary/reading-after.asm (refreshed at handoff).
- Reproduction: `python3 commentary/tools/annotate.py` (before/game.asm + tools/ann/*.txt -> source/game.asm),
  then `python3 commentary/tools/review.py`.  New this round: ann/60_round2.txt, ann/61_branches.txt.

## Scope / readability assessment
- Classification unchanged: 100.00% (40976/40976), Code 19329 / Data 13583 / Image 8064; map not modified.
- All classified source covered.  Round-1 commentary was carried by address onto the new layout and re-verified; carried
  edits were checked against the new region starts (one tool defect fixed: operands at a split point had resolved to the
  previous table's end, e.g. "BuildingRowAddrByFloor+64" instead of FloorScrollY).
- New sub-regions: all 153 split data regions plus BulletAnimSeqs have names and notes (proven counts, record formats,
  index domains, unreferenced tails).  The AnimSeq_XXXX names became descriptive (IdleAnimRight, EnemyKilledAnimLeft, ...).
  16 more sequences that are started through shared jump tails were found and labelled.  LampDarkPalettes is named from
  its task $18 consumer.  Remaining Data_XXXX labels (6) are explained unreferenced fragments.
- Branch labels: 0 mechanical @loop/@skip labels remain (378 replaced).  Most names come from the test before the branch or
  from the action at the target, with manual names in EnemyDecide, the jump phases and the scroll helpers.
  Action-derived names (e.g. @ReadObjCounter) are mechanical.
- Operands: 0 raw RAM/ROM operands; 116 more immediate pointer pairs are now symbolic (#<Name / #>Name).
- review.json: 741 entries reviewed (509 carried round-1 spans, 232 new/changed; field review_round), 924 units;
  editorial_audit intentionally pending (final gate).
- Gate: readable explanations and consistent symbols across all currently classified source: MET.

## R2-L7 consumed (wording)
- StairTowardPlayer $F0C0: the code compares player flags with the enemy floor, probably an original slip.  The equal
  branch is never taken while the player is active.  In natural round-2 play it was executed once during a life loss,
  and the state that matched is not established (R3-L1 stays ready).
- BottomFloorSequence: both the sent-back outcome and the full-clear BONUS outcome were observed (patched runs).
  PlayLife: the level clear increments BuildingNum without a bound, so there is no ending and the buildings loop.
  The difficulty seed wraps at building 17.  The end-scene tasks are marked as observed.

## Unresolved
- Adjacency-only extents: JumpArc/CarBobTable/Rider masks, enemy tables $F1E3-$F27D, FloorShaftTable block, ShaftTileData,
  ends of BuildingRowIndex/BuildingAttrRows; FloorScrollY/FloorNametableBit 8-entry tail.
- Game meanings stay tentative: documents, lamps, getaway car, Alt animation bit.  Sequence visuals were not inspected.

## Leads
- Consumed: R2-L7.  Ready: R3-L1 (runtime replay of the $F0CC hit), new R3-L2 (structure: split the 16 shared-tail
  animation sequences and LampDarkPalettes out of generic data; recipe in analysis/leads.json).
- Toolkit: no new issues (analysis/toolkit-issues.md unchanged, TI-001..TI-007).  The annotate.py fix is a workspace tool, not the toolkit.
