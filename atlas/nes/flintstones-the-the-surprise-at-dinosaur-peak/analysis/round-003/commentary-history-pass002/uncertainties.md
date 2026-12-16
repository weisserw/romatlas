# Commentary uncertainties — round 002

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
  contact partners and local state. New source describes projectile/support behavior,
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
- Text and progression: prepared handler EB85 still has no complete finite selected
  operand domain or effective bank origins. Static scene completion/presentation paths
  do not prove naturally reached boss depletion, credits or final terminal screen.
  Stage-slot order is not narrative order and no full game/hardware compatibility is
  claimed. Continue existing R002-LOCAL-CONTRACTS and R002-TEXT-TERMINAL rather than
  treating unknown game meaning as skipped commentary.

Exact unknown inventory: analysis/round-002/unknown.json, 10663 bytes. Every opaque
source span retains a local boundary note. Classification was not changed for
readability. Final editorial/archive acceptance remains pending; no audit run.
Historical pass001 uncertainties and all prior source/assets/reviews remain intact
at analysis/round-002/commentary-history-pass001/.
