# Commentary uncertainties

## Pass-002

The [isolated byte](source/game.asm#L9864) is now Manual generic Data under the user exception for physical [115850,115851) alone. The previous investigation still applies. No new evidence establishes either an RTS entry or a data consumer.

## Round 1

* [Palette selection tail](source/game.asm#L9864), physical [0x1C48A,0x1C48B), fixed bank 14 CPU $C47A. An unconditional jump ends the last color path. Sixteen stage modes start one byte later and the next sixteen values feed the pattern selector. No instruction path reviewed here consumes the gap. [Redirect checked](../analysis/redirect/r1-palette/review.md) possible indirect entries, return encodings, mapper aliases and array bounds. No loader returns to a shared selector epilogue. A lone $60 is insufficient.
* Stage names describe environments inferred from [local gameplay](../analysis/gameplay.md). Attack, jump, contact and climbing terminology summarizes the controller and collision paths. Exact player pose names, identities of several enemies, special marker events and original design names remain uncertain. The same slot fields can be counters, movement or handler-local cursors. Camera and contact boxes give a mechanical interpretation without identifying every object.
* Stage pointers at CPU $851E–$863D in bank 12 identify initial map, block, tile property and spawn consumers. Repeated indices and sprite grids support the bulk resource notes. Some map extents and individual tile assignments remain uncertain. The audio format notes describe the interpreted command paths, without claiming every stored pattern or effect is used.

## Redirect findings incorporated

[The meter](source/game.asm#L7315) edits RAM. First-family poses $8C and $8D select the reset copies at $012E and $0146. This conclusion covers those presets. [Column arithmetic](source/game.asm#L14446) accounts for all forty low bytes and all forty high bytes. The six $FF bytes before the vectors lie outside the arrays and their separate purpose is uncertain. See the [layout scan](../analysis/redirect/r1-palette/results.txt#L72) and [offset check](../analysis/redirect/r1-palette/results.txt#L84).

The stage-16 lookup reaches card ID 7 through the first byte of CardTracks. The following song lookup uses the eighth byte, which is zero. This corrects the track number in the redirect narrative. The origin of this table overlap in the original source is unknown.
