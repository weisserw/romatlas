# Round 001 commentary — current-source readability complete

Input: pass-001, map/state SHA256
`d0adda9240fca0c71c0402afd94a898fbf51c91f33d68fe9997929d9e824414c`.
ROM remains incomplete: 165020/262160 classified; 97140 Unknown, unchanged.

- All 871 physical scaffold entries reviewed: 537 Code, 97 Data, 32 Image,
  1 Text and 204 explained Unknown intervals. All 614 functional units have
  physical ranges, source locations and supported bank/view context. No remaining
  current-source readability ranges. Final editorial audit remains pending.
- [Readable source](../../commentary/source/game.asm),
  [refreshed reading copy](../../commentary/reading-after.asm),
  [review ledger](../../commentary/review.json),
  [phase assessment](../round-001/commentary/assessment.json).
- Fresh [verification](../round-001/commentary/phase-verification.json): ok=true,
  byte_identical=true. Source SHA256
  `82b734ec6d4dae3b2796795626d082b42db5e2621ac3b34d87659990e0d6bff1`.
  Reading SHA256 `180cfbc1cc974d222bc8703b196900428585a2b4901046b8d7e992c87c2b9b06`.
  ROM/map/state unchanged; frozen before/baseline preserved. No map reclassification.

Source explains six-channel sound sequencing/envelopes/noise/priority, 24-slot entity
dispatch, fixed-point metasprite clipping/OAM order, cinematic fades/raster/credits,
viewer controls, reset/NMI transfer packets, MMC1 serializers, controller masks,
inline return-address dispatch, stage setup/transitions, player movement/form/resource/
attack/collision/HUD, spawning prefixes, camera/map/terrain and edit packet consumers.
351 fixed-bank aliases now propagate through call sites; RAM/field/input/register
symbols retain exact addressing widths. Corrected three internal entry boundaries
and the animation-cursor return description during consistency work. Unknown holes
and unusual preserved instructions have nearby mechanical/uncertainty explanations.
Generic non-code runs retain exact boundary/reference evidence without invented fill
purpose. CHR notes describe NES planar encoding without invented tile semantics.

Redirect should use [uncertainties](../../commentary/uncertainties.md) and the prior
[disassembly handoff](round-001-disassembly.md). Concrete connected work remains:

1. Palette consumer $c3dc/$c3f6: bank-4 animation index domains plus 16-byte copies
   can bound pointer-directory and palette payload roles.
2. Stage bases $22..$29: five-byte metatile/tile-definition hierarchy and collision
   caches/direct terrain lookup now have explicit consumer descriptions. Establish
   exact stage-specific extents/bank dependencies, retaining unknown boundaries.
3. Entity spawn/dispatch: $e9cd initialization continuation, stream cursor and
   bank-local handler contracts can clarify the missing boss initialization;
   world-page patch alone previously failed. Full-pool fallthrough is preserved.
4. MMC1/cross-bank return contracts: distinguish register values from effective
   physical 8 KiB mappings. Some wrappers restore gameplay selection; cinematic
   wrappers deliberately leave bank 5 selected. Use those static contracts rather
   than assuming every callee preserves bank state.

No deferred readability work remains. Exact game terminology, unclassified handler
continuations/table extents and natural reachability remain unresolved structural/
semantic questions, documented without blocking current-source explanations.
No final acceptance audit, archive, deletion/cleanup, publication, toolkit edits or
server start performed. No toolkit issues found; [report](../toolkit-issues.md).
Disk check: 28 GiB free; analysis about 184 MiB. Preserve commentary/source and assets,
not merely the portable map, and preserve coordinator-owned analysis/coordinator/*.md
alongside all cited history at eventual archive selection. All ROM/assets/state/
source remain local.
