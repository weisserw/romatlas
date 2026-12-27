# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

- [Packed sample path](source/game.asm#L1604), physical $C010–$C06B inclusive in pair three. The delay, counts, pointer carry, balanced nibble writes and loop termination support the routine interpretation. The first mapper call replaces the low window with pair five. The final call also remaps it. Neither establishes a local continuation. The 75-byte prefix before the source words includes the count data, but no separate boundary for all selector bytes is assumed. If a trace ever reaches this code, inspect the physical return fetch and DAC writes within that interval before inferring playback. No upload or live sample bank is assumed.
- [Screen prefix](source/game.asm#L86). The alternate nametable copy starts sixteen bytes into the block. The color-like prefix resembles the preceding palette, but no separate copy was identified. [CHR pages](source/game.asm#L14119) are characterized by tile layout and distinct counts. Known CHR selectors identify several screen uses. Individual artwork assignments and the purpose of the solid page remain open.
- [Sound and sprite tables](source/game.asm#L3529). The 22-byte stride continues past the apparent register area. The channel-mask reader and the sprite width, height and piece readers support their respective formats without establishing every late index or internal list boundary. A late sound selector would need a concrete caller before assigning the overlapping reads a playback role.
- [Route event words](source/game.asm#L3588). Cross-checks cover the known rally indices 0–50 and their physical event pairs. Extra words do not establish additional playable routes. Distinct event handlers can share the same spawn behavior. Labels for the objects describe their actions and do not identify every pictured vehicle.
- [Ranking exit](source/game.asm#L225) and [fade setup](source/game.asm#L11958) retain surprising paths. Exiting without insertion can still reach the letters store, and palette seeding uses incoming Y until it reaches sixteen. Their intended behavior is unresolved. No source repair was made.

None of these qualifications changes the existing code/data partition. No structural lead or unknown interval was found during commentary.
