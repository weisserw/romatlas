# Commentary uncertainties

## Round 2 · PRG 14 at file $1CD71

[Region 194](../analysis/fallback.md) uses Manual Data by explicit request. The byte remains opaque in [source](source/game.asm#L8343). FinishWalkerRise discards the movement return and jumps to drawing. The obstruction branch enters BlockWalkerRight at $CD62. The [prior comparison](../analysis/redirect/r1-cd61/handoff.md) explains why the mirror and other stack exits establish neither an extra return nor a spacer at $CD61. No new execution view or structural evidence.

## Interpretation limits

- The stage resources have a common directory, compressed column decoder and terrain overlay. The boundary between a final sentinel and uniform FF tail is uncertain. Bank twelve also interleaves sprite, terrain and parameter data. Table operands identify the consumers without guessing every intervening split.
- The eight audio voices have a stable record layout and event parser. The precise musical purpose of each cue, undocumented command combinations and track boundaries remain open.
- The actor arrays change roles for ground motion, flight, item reactions and score display. Names such as balloon, swing and patrol describe the apparent mechanics. Exact cast identities, artistic intent, some timer uses and which reactions occur naturally remain uncertain.
- The fallback column at CPU $B66A is referenced by immediate low/high pairs in the player and enemy terrain probes. Its final nibble is seven. This refines the local explanation of already classified data without changing the map.

The expiry marker uses the first tile and attribute pair. The next two zero bytes have no established purpose. The item placement table has five slots despite the eight update selectors. Placement for the additional selectors remains unconfirmed.
