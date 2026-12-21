# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete on pass-001

Reviewed all 897 code, 28 data and 14 image ranges. Explained all 282 gaps without changing the map. [Inventory](review.json) contains 1,105 split unit records for 561 named routines or structures with local source references. [Assembly](source/game.asm) and [roles](source/roles.inc) cover sound priority, intro and ending, menu backdrop capture, layout decoding, player input and movement, collision queues, sprite clipping, entity allocation, scene dispatch, raster effects and bank management. The map still contains a suspect instruction view in the station collision table. See [redirect questions](uncertainties.md) for evidence and other open meanings.

[Fresh verification](verification.json) rebuilt all 262160 bytes identically to b71d4744a72eeba23c8d1e614b89ea13d21e0bdef922ec8e427c6cd191dfa699. [Reading copy](reading-after.asm) refreshed. No current-source ranges deferred. Editorial audit remains pending for final acceptance. The round-one analysis scripts describe this first baseline only and must not be rerun over later commentary.
