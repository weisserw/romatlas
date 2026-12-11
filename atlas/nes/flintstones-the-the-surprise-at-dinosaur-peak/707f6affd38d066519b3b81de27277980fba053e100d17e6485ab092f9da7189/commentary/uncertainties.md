# Commentary uncertainties — round 003

All currently classified code has been read or carried from the prior valid review,
with affected consumers and physical boundaries rechecked. These are investigated
limits, not unread source ranges. CPU addresses require their effective bank view;
physical offsets include the sixteen-byte header.

- Sound: period/sequence/envelope tables and descriptor extents are now established
  by their consumers and independent boundaries. Source explains timing/delta pairs,
  counted channel assignments and shared suffixes. Song names, individual encoded
  stream splits and the exact game meaning of some deferred fields remain unresolved.
  The remaining small opaque sound-command spans stay opaque.
- Player and actors: separate arrays hold position, velocity, fractions, animation,
  contact partners and local state. Source describes projectile/support behavior,
  collectible effects, damage/death continuations and scene controllers mechanically.
  Specific enemy/boss identities, narrative phases and some shared state flags remain
  uncertain. SceneStateFlags/ScenePhaseSelector describe reused storage, not a single
  universal schema across all actor families. Unknown state-table targets remain
  unknown even when the dispatch mechanics are clear.
- Sports: initialized StageId $23/$24 selects index zero/one. The adjacent third
  dispatch records point to CPU $af9b metadata, not a third supported executable mode.
  Sports aliases describe reuse of ordinary actor arrays for planar motion, height,
  possession and animation state. Static routines and finite dispatch domains do not
  claim every selector occurs naturally.
- Stage/graphics assets: retain prior full-bank/reference/format inspection in
  analysis/round-001/asset-bank-inspection.json and round002 easy-data review. Music,
  coordinate/tile triples, map grids, scripts and encoded text have plausible families,
  while many exact subresource splits remain generic. A specific fill/padding purpose
  is not inferred merely from constant values. CHR remains independent pattern backing;
  individual tile identities and animation frames are incompletely mapped.
- Dispatch and banking: ordinary/extended/script/scheduler tables now have explicit
  bounds and bank contracts where supported. Address-minus-one presentation/scheduler
  RTS transfers are distinguished from ordinary pointers. Stack-return wrappers assume
  initialized bank-stack/game state, nonoverlapping hardware stack and bounded actor
  indices; no arbitrary X/SP safety claim follows. Fixed-bank calls into switchable
  windows use the supported entry view, including DF40 in banks12/13 rather than a
  banks10/11 cache decode.
- Display: source explains MSB-first controls, circular 256-byte OAM/history buffer,
  literals, backward copies, preset repeats and incrementing runs. Three newly delimited
  compressed containers and one direct display record have consumer-based notes.
  Original resource names, compressor implementation and all neighboring stream splits
  remain unresolved; no named compression family is inferred.
- RAM $01fd remains a CPU-constructed IRQ JMP trampoline: reset writes $4c and NMI
  writes its target from prepared raster state. No ROM upload origin follows. Raster
  timing loops and PPU/mapper write order are preserved.
- Text and progression: EB85's global prepared selector domain remains unresolved.
  The narrow command-zero pointer at EB88 and its two-choice EB8A routine are now
  supported with valid initialized text inputs in effective physical banks6/7.
  The selected presentation streams, including fixed empty stream E88A, contain no
  prepared F5 command; that limited parse does not prove a global domain.
  Static scene completion/presentation paths
  do not prove naturally reached boss depletion, credits or final terminal screen.
  Stage-slot order is not narrative order and no full game/hardware compatibility is
  claimed. Continue existing R002-LOCAL-CONTRACTS and R002-TEXT-TERMINAL rather than
  treating unknown game meaning as skipped commentary.

Round003 adds finite scene phase/position/velocity arrays, all ten sports animation
handlers and their small sprite sequences, grid progression selection and paired
metadata/material/text/metasprite return contracts. Names describe mechanics; exact
scene/actor identities and original data generation remain unresolved. D129 now
clarifies that B1CB is initial sprite and B257 initial vertical velocity. Its transient
reads use physical banks10/11 after raw3A. Recursive metasprite handling requires
finite terminated lists, bounded nesting and sufficient stack space. Start in the
83D9 polling helper removes the caller return; only no-new-Start returns normally.
These assumptions are also explained beside the relevant source.

Exact unknown inventory: analysis/round-003/unknown.json, 730 bytes in44 ranges. Every opaque
source span retains a local boundary note. Classification was not changed for
readability. Final editorial/archive acceptance remains pending; no audit run.
Historical pass001 uncertainties and all prior source/assets/reviews remain intact
at analysis/round-002/commentary-history-pass001/.

All prior round002 source/assets/reviews/uncertainties are preserved intact at
analysis/round-003/commentary-history-pass002/. R003-RESIDUAL-CONTRACTS remains open
for exact predecessor, selector, stack, bank and source-origin questions. No map
annotations or structural changes were made during commentary.

## Round004 superseding scope
Historical counts above belong to their named rounds. Current unknown inventory is four isolated one-byte returns (analysis/round-004/unknown.json); no new classification follows from commentary. All651 new code/75 data bytes are explained. Generic sparse-id data fragments retain unresolved complete domains. StageCodeByteCursor reads code alias $8E76, StagePostInitFlag $0310's game meaning is unresolved, and companion $9389 pointer is not a validated stream. CBA2 requires the actual CB7D saved source-pointer stack; arbitrary entry is unsupported. Native callback return and prepared text opcode-zero contracts remain narrow. Actor identities, resource subdivisions, some shared flags and natural terminal behavior remain unresolved. Final audit reserved; R004-ISOLATED-RETURNS continues through redirect.


## Round005 superseding scope
The four former unknown bytes at physical 99892, 102891, 107194 and 107883 are now user-authorized Manual generic Data, with unknown meaning and no structural proof. Current unknown count is zero under that fallback; prior evidence-backed count remains 393228. Historical uncertainty and rejection records remain valid about their unresolved roles. No new semantic investigation was requested or performed. Source boundary notes explicitly preserve no-op entry/redundant return/literal alternatives; other round004 limitations remain unchanged.
