# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 | Lunar Pool, NES

The local title credits FCI and Nintendo of America, 1985/1987. NTSC debugger, exact retail revision unverified. The [NES Lunar Pool run commentary](https://tasvideos.org/2676S) suggested 60 selectable boards and the wraparound completion screen. Tested locally via [routes](scenarios.json). The options screen accepts Select for player modes, Up from 1 to 60, Right to raise friction and Start to begin. A fires after the introductory sounds. E322 suppresses input while channel 3 plays sound 1. $0187 stores the current round, $01CC the original. F3D2 increments with wrap and compares the new number to that starting round, except in computer mode. A debugger-assisted cycle completion produced the congratulations and credit screen, Start returned to the title. No boss sequence apparent in this billiards game.

The [NES release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=8) and [US release record](https://gamefaqs.gamespot.com/nes/587424-lunar-pool/data) both list FCI's Lunar Pool in October 1987. The [manual transcription](https://www.world-of-nintendo.com/manuals/nes/lunar_pool.shtml) describes friction adjustment, consistent with the options test above.

### Round 1 source review

Two additional input paths inferred from code await any runtime confirmation. At friction 58 and rounds 1–16, the options screen treats a newly pressed A as a sound request using the round number, and B stops playback. In board play, Select advances the round if the warm reset count is 58. See the bounded checks in [commentary notes](../commentary/uncertainties.md). The active counters are reserve $01C3, scoring multiplier $01C4 and remaining misses $01C5. The last two are reset to one and three respectively at different points in the turn loop.

### Round 1 redirect

[Artificial checks](redirect/r1-contracts/handoff.md) confirmed menu A queues the selected request and B silences playback for round 1 with friction patched to 58. With warm resets patched to 58, Select advanced the active board to round 2. Neither test establishes a natural reset sequence.
