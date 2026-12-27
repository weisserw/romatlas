# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 | pass-002 current-source review complete

Both map and state changed from d85eae44 to 2901f8d5. The [previous commentary](../analysis/round-1/commentary/) was preserved in full before preparation. Compared both generated listings and matched all 846 existing classified regions including their views and evidence. Reused their reviewed text and eight unchanged unknown notes. Replaced six gap records with seven named code units and the separate one-byte gap after SuspendForDirectVideo. [Evidence](../analysis/redirect/r1/ledger.md) supports these as static structures only.

[Source](source/game.asm) explains three skipped joins, the direct video wrapper, the bypassed queue return, and the trap and restore with separate stack contracts. EndingShipSunk now connects UpdateShip to ScoreEnding and the story choice. The [review](review.json) covers all 862 entries and 1,141 units. Checked physical partition, classified unit extents, updated source locations and routine headers, including routines split over many regions. No address-like definitions or direct numeric memory or jump operands found. All nine unknown spans have boundary notes. No classified reading gaps deferred. Final audit pending.

[Fresh rebuild](verification.json) byte_identical true against 8cb487ae9be993975491be5f495e3770ad79b47956ad2d174683799ed1c6d367. Source SHA-256 aff1b6379454fa251addd802dc19cc723e32715bb755511a02537a1f9f9d0461. [Reading copy](reading-after.asm) refreshed. [Uncertainties](uncertainties.md) remain separate from classification. No changes to phase-1 state, map, gameplay or ROM.

## Round 2 | final acceptance

[Editorial review](editorial-audit.md) completed on pass-002. Unified actor, scratch and sinking constants, explained the sink timer and clarified five ambiguous boundaries. Retained all nine unknown spans. No classified reading gaps deferred. [Audit](audit.json) passed for 862 regions and 1,141 units. [Fresh rebuild](verification.json) byte_identical true, source 6a12e6181d1fab8e503d0da4c51a333a89a1f71aed686e3bda768c07d55fd326. [Reading copy](reading-after.asm) refreshed.
