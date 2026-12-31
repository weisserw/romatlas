# Commentary progress

## Round 1 · pass-001

ROM classification: 97.72% (256185 / 262160 bytes classified; 5975 bytes unknown).

The [verified disassembly](../analysis/disassembly-1.md) and [frozen identities](manifest.json) agree. [Source](source/game.asm) covers 12,153 instructions in 24,983 code bytes, 231,202 classified non-code bytes and five explained unknown intervals. The [review inventory](review.json) has 799 reviewed scaffold entries and 1,562 units. No classified readability backlog remains. Final editorial acceptance is pending.

[Fresh verification](verification.json) passed byte-identically against the original. Source SHA-256 is 2dbfc04589ecab8dac55d4ee6235fd5362d631a6385de1ae3ebbfc6526dfbe0b. The [refreshed reading copy](reading-after.asm) adds two opening lines to the following source locations. Historical draft scripts in this directory are pass-specific. Maintain the assembly directly.

* [Password fields](source/game.asm#L2961) and [symbol packing](source/game.asm#L3120) track the descriptor widths, five-bit cursor, check byte and unused duplicate bits.
* [Action loop](source/game.asm#L5578), [motion decoding](source/game.asm#L9019), [damage](source/game.asm#L9502) and [aiming](source/game.asm#L9846) distinguish actor offsets, sign-magnitude zero, defeat latch and unusual vertical sign handling.
* [Column lookup](source/game.asm#L12827) carries X through two banked directories and splits metatile words into tile pairs and attributes. [Sprite grids](source/game.asm#L13734) explain nibble dimensions, transparency and the OAM stride.
* [Room edges](source/game.asm#L16406) can compare one byte into the next routine. [Screen expansion](source/game.asm#L17751) writes all 1,024 bytes to the PPU but mirrors only output bytes 961 through 1023. [Note startup](source/game.asm#L19554) separates rests, pitch, octave bias and timer conversion.

No ready leads consumed or produced. [D1-remnant, D1-OAM, D1-tail and D1-return](uncertainties.md) remain for redirect. Natural reachability of detached routines, exact actor identities and finer table boundaries remain open. No structural or gameplay claims were promoted. [No toolkit issues found](../analysis/toolkit-issues.md). Handoff disk check showed 20 GiB free and 115 MiB scratch.
