# Current commentary uncertainties and redirect questions — pass-002

Current-source readability covers all 226983 classified bytes and all 118 explained
Unknown intervals. The ROM remains incomplete: 35177 bytes have unresolved structural
role. The entire pass-001 commentary, including its older questions, is preserved in
analysis/round-002/prior-commentary-pass001; the resolved questions below supersede
those older pending premises. Mechanical names do not establish natural reachability.

- Guardian type $28 now has an explained 20-state graph, directional sweeps, health
  threshold and terminal projectile/reset sequence (physical $005017..$0053c3).
  Shared type $29/$2a spawning, initializers and movement are explained. The saved
  artificial guardian scenario visits substates 0/1/2; a natural full defeat and
  complete scene fidelity remain unclaimed. Further actor types need their own
  initializer/substate/index contracts, rather than extrapolation from this graph.
- Fixed allocator/initializer $e74c..$ea18 now explains the seven default columns,
  three child-position contracts and six-byte stream advancement. All allocator
  variants compare the global active count with a type-specific limit. Preserve the
  full-pool fallthrough into index 24; no source-level safety correction is made.
  Investigate caller guarantees that keep the pool/active count consistent.
- Bank1/2/3 type directories are 64 words and default columns are 64 bytes, but many
  handler destinations/selector domains remain Unknown. Follow a specific produced
  type and its initialization before extending a state graph. Bank context remains
  part of the contract; CPU aliases alone do not identify physical storage.
- Palette directory/payload bounds, sound descriptor directories/headers, the two
  nibble command directories, counted sprite sequences and stage world-page
  descriptors are resolved structurally. Sound tune/effect names, complete score
  grammar and per-frame sprite-container layouts are not. Opaque non-code payload
  comments reuse the primary pattern/consumer review in the redirect evidence;
  complete grammar is not a prerequisite for generic Data.
- Sound descriptor at CPU $8ed0 has a consumed two-byte mask-zero header followed
  by two unconsumed bytes (physical $000ee2..$000ee4). Do not invent a third field.
  Unusual `ldy z:$07` in the decay-underflow path and the $f1 release clamp remain
  preserved. Unknown sound holes, including the delayed-attack continuation, still
  need exact callback/cursor/field contracts if investigated.
- The independent bank6 sprite variant uses the same counted-sequence mechanics
  and fixed-point clipping/OAM allocation schema as bank4, but frame/displacement
  directories are $8510/$9776 and natural callers remain unresolved. It is not a
  whole-bank duplicate. Its full source mechanics are explained without asserting
  that every record or exported selector is naturally selected.
- Bank5 screen exports, title-like input/secret handling, retry selection, sound
  test and ending/credits transitions are explained where classified. Attract/title
  names are coherent static interpretations, not a claim every screen was visited.
  Remaining inline selector/figure-stream completion holes need bounded contracts;
  do not decode arbitrary pointer targets. Sprite-zero waits require the installed
  hit sprite and rendered background. Timer, credit-pointer and sound-selection
  aliases deliberately distinguish uses of shared RAM bytes $6c/$6d.
- Stage map grids and five-byte tile/metatile storage have source schema notes;
  prior uniform slices retain review credit and now identify their containing
  structure. Final two page-descriptor arrays have 25 records, but this does not
  establish 25 map pages. Exact naturally used indices and scene ownership remain
  research questions, separate from their supported non-code storage role.
- MMC1 writers and wrappers retain physical 8 KiB context and conditional return
  contracts. Investigate fixed-bank indirect destinations and mapper post-call
  state only with an explicit incoming-bank contract. Existing stopped paths and
  accepted/rejected evidence remain in analysis/redirect/r001-static-contracts.
- Player collision, signed-magnitude entity velocity, knockback and camera-borrow
  continuations are named by their mechanics. Exact resource/item terminology and
  some state flags remain uncertain. No full hardware/game compatibility or
  natural full-clear claim follows from byte-identical rebuilding.

Unknown gaps retain exact physical boundaries in source. There are no deferred
readability ranges. Final editorial/archive acceptance remains pending; no terminal
audit was run. Source, assets, traces and internal state remain local.
