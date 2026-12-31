# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round two questions for redirect

[Pass 002](../analysis/d2/notes.md) resolves the structural questions about the held callback, fallback award, two duty entries, selector prefixes, four retained exits and the two small ordinals. The [previous comparisons](../analysis/redirect/r1/report.md) remain useful for the [14 residual intervals](../analysis/d2/unknown.json). All contain $60, which can represent RTS or spare storage.

- Compare [the first tail](source/game.asm#L9396) and [its counterpart](source/game.asm#L14520) after the jump to CPU $ed92. Does any variant of that flag clear and transfer have a branch targeting the trailing byte or matching the arm length exactly? Compare [the two](source/game.asm#L5494) [other tails](source/game.asm#L12657) after the call to $f54b against the version with a single RTS. A shared copy alone leaves the extra byte ambiguous.
- Compare [the four-byte run](source/game.asm#L27041) to known adjacent actor returns for evidence of per-slot indexing or a consistent placement convention. The fifth award destination ends earlier. [The floor gap](source/game.asm#L2998) lies outside the seven-entry copy. Check any alternate consumer independently. Prior raw word matches and artificially executing an RTS do not establish its use.

[TransitionOrdinals](source/game.asm#L4279) remains generic data. Neighboring readers use later bases and the matched ordinal sequence has no confirmed consumer here. The added selector depths do not establish natural spawns or enlarge position tables. Actor identities, some transient flags, resource splits and the victory timing lookup that reaches code retain the [prior limitations](../analysis/round-1/commentary/uncertainties.md).

## Final disposition

The [second comparison](../analysis/redirect/r2/report.md) addressed both questions above. Neither acceleration suffix requires its trailing byte. The backdrop branches target the earlier exit. No matching slot or alternate floor reader establishes the other bytes. The stored predecessor for CountPickup reaches the first instruction after the four-byte run. All 14 gaps retain their unknown status. Reconsider only with independent evidence of use or a layout that distinguishes an exit from spare storage.
