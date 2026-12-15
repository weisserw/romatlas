# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-001 · questions for redirect

All intervals are physical hex and half-open. [Source](source/game.asm) retains each gap as its own binary span.

- [3E20,3E22) and [3E48,3E4A) follow packed digit conversion and shadow OAM insertion (lines 8052 and 8080). [CAFD,CAFE) and [1CAFD,1CAFE) follow the duplicated audio reset (lines 14077 and 18963). Check whether any service directory, address construction or repeated stub convention identifies specific alternate returns. The adjacent terminating RTS alone cannot distinguish optional no-op entries from separators.
- [CDD3,CDDC) and [1CDD3,1CDDC) at lines 14552 and 19438 read like a final debug-mask test. Both outcomes point at DMC parameters. SoundDebugLabels and SoundDebugNumbers pass a string or value and screen coordinates to $F024 and $F027. The actual fixed jumps at lines 19562 and 19566 enter player setup and CPU planning. Check whether the incompatible interface and the alternate debug entries jointly support a bounded leftover fragment despite no coherent runtime exit, versus an incidental instruction reading. Compare what each target requires and whether removing the last jump or changing the assumed boundary would be independently justified. A hypothetical older build is not direct evidence of this ROM's layout.
- Exact original names, the fictional significance of some moving-object and character effects, individual packed picture and audio boundaries, and which debug or copied services were ever selectable remain open. Their observed or static mechanics are documented independently. The eight-byte instrument stride follows the shifts and eight consecutive fields in LoadInstrument. The two envelope pointers concern distinct volume and pitch streams.
