# Round 1 uncertainties

- Physical $1C4CA (fixed bank 14, CPU $C4BA) is still unknown. [Scene exit](source/game.asm#L8080) already returns at $C4B9. [HandleTransition](source/game.asm#L8106) has its own callers. [MatchEdgeTile](source/game.asm#L10792) illustrates the contrasting case in which multiple tests explicitly target a second return. The five embedded immediate loads in controller and nametable selection also have explicit edges into another instruction. None supplies an entry here. Redirect can check whether any indirect dispatcher, synthesized return or skip convention targets this exact byte. The emitted byte remains opaque.
- Page-six actor names describe observed operations and inferred movement patterns. We have not matched every type to an enemy or every flag to a plot event. In particular, the role of some room-specific actors depends on story state. The shared working bytes have aliases by routine. The launch and recovery flags can have different implications across actor types.
- Map and attribute pools on pages zero and one have established consumers, but exact subdivisions, shared tails and unused records remain uncertain. Pattern page coverage does not prove selection of each tile. The last page-five data after the strings has a zero run and possible planar rows without a secure first tile.
- The second group of profile text tiles, full dialogue content, identities of individual music and sound IDs, and precise frame-stream subdivisions remain partly unresolved. These affect interpretation, not the mapped code boundaries. No new gameplay reachability is claimed by the static source review.

## Final decision

The accepted [redirect review](../analysis/redirect/r1-return/review.md) checked balanced stack paths, indirect dispatch domains, bank aliases and indexed consumers at $1C4CA. Neither an extra stub nor boundary data can be selected with confidence. Retain one unknown unless independent evidence resolves its role.
