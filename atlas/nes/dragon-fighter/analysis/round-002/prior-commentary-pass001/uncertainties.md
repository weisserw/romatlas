# Commentary uncertainties and redirect questions

Current-source readability is complete for the pass-001 map, independently of
whole-ROM classification (97140 bytes remain Unknown). Mechanical symbols describe
established operations; game-specific names remain tentative where noted nearby.

- Sound bank 0: the six-channel engine, nibble command families, duration units,
  envelope phases, loop/substream slots and APU priority suppression are explained.
  Request identities and exact command/table extents in raw gaps remain unresolved.
  Preserve unusual `ldy z:$07` in the decay-underflow fragment and `$f1` release
  clamp; no source correction is justified by commentary.
- Entity dispatch banks 2/3, 4/5 and 6/7: status/type/substate selection is clear,
  but most bank-local handlers and pointer-directory bounds remain Unknown.
  Their fixed-bank special callback at $dd06 has only a classified prefix.
- Fixed bank $c3dc: two palette halves copy 16 bytes from pointers at $c3f6 after
  bank-4 animation results. A bounded consumer/index-domain inspection can establish
  directory roles/extents. Current comments describe the mechanism without promoting
  any raw backing to data.
- Stage pointers $22..$29: map consumers support a hierarchy of five-byte metatile
  records (four quadrant indices plus attribute) and five-byte tile definitions
  (four tile bytes plus collision metadata). Exact table extents and stage-specific
  ownership remain redirect work; source documents the consumers and caller bank
  contracts. $f3e0 contains an effectively immediate branch to direct lookup; retain
  the classified alternate edge-cache code without claiming natural reachability.
- Player flags, fixed-point coordinates and attack/terrain rectangles are named by
  their visible mechanics. Resource drain/form transition likely concerns dragon
  flight; exact item/resource terminology is not asserted. No natural full-clear
  or complete animation fidelity claim follows from artificial scene visits.
- Entity spawn prefix $e9cd searches slots 8..23, but full-pool fallthrough can reach
  index 24 in the preserved code. Remaining initialization and stream advancement
  are Unknown. Boss-page patches alone previously failed to spawn a guardian; inspect
  this stream/cursor contract rather than repeating a camera-page edit.
- MMC1 register selectors are not physical 8 KiB bank indices. PRG writer $c38e
  verifies a visible bank tag; palette/sprite/cinematic wrappers have differing exit
  bank contracts. A static caller-return bank analysis remains useful for redirect.
- Cinematic stream completion and several substate transitions retain Unknown
  holes. Sprite-zero split waits require the installed hit sprite and a suitable
  rendered background; these are caller contracts, not independently bounded waits.
- 88 generic Data runs reuse the bounded prior neighbor/reference/conflict review
  in analysis/round-001/uniform-reviewed.json. Repeated-byte role is sufficient;
  padding/fill purpose and consumers are not established. CHR banks have documented
  NES planar format, with tile/game semantics unresolved.

Evidence and next tests stay local. No structural map edits or toolkit changes were
made in commentary. Final editorial acceptance audit is reserved for final acceptance.
