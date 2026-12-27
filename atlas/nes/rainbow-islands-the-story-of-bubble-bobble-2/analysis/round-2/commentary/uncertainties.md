# Round 2 open questions

Physical offsets include the header. The [earlier comparison](../analysis/redirect/r1-pairs/review.md) already tested direct edges, stacked return words, matching byte patterns and neighboring code. The [sprite pair](source/game.asm#L15397) now accounts for $1C011–$1C018. Its reader and scene remain unknown. Each remaining gap consists of a single $60.

The [final comparison](../analysis/redirect/r2-layout/review.md) found no common exit template. At [$1476F](source/game.asm#L3901) in [10,11,14,15], both vertical limits restart patrol. In fixed banks [*,*,14,15], landing takes the caller’s return before [$1C0EC](source/game.asm#L15545), and the tile jump passes over [$1C656](source/game.asm#L16422). No separate dispatch slot emerged. A spare return and a separator both fit each byte. Reopen only with independent evidence of a consumer, computed transfer or layout convention.

Natural production of some effect and actor selectors, individual cue identities, exact effects of some powers and internal boundaries in art and count/mask sequences also remain uncertain. Keep the established mechanical roles.
