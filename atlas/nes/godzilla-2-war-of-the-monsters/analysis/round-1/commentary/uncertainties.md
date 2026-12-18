# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

The structural questions below retain physical file offsets including the header. See [control-flow evidence](../analysis/pass-001-notes.md) and [the reviewed listing](source/game.asm).

* At $0C004–$0C006, $10004–$10006, $14004–$14006 and $18004–$18006 (lines 4376, 4411, 4445, 4483), $AE appears three times where the other reset copies contain NOPs. Compare all eight upper-window templates and the MMC1 reset write's effect on the very next fetch. An absolute load is a possible decoding only. Separate the pre-write physical pair from the fixed pair that may supply the continuation.
* At $1D05D (line 13345) an extra $60 follows both exits of HandleMapInput. Test the two outcomes and indexed targets independently of the directional copies. At $1D144, $1D19B, $1D1F2 and $1D24C (lines 13582, 13644, 13727, 13811) the slide and scroll transfers bypass each single $60. Align the four decisions by successor and compare against MapHandlers. An identical byte could be either a redundant routine terminator or fill.
* At $1EE15–$1EE18 (line 17730), four $60 bytes separate ExitList and ReadActiveTargetType. Compare all MenuHandlers entries with the endpoint and nearby null handlers before deciding whether this is a run of spare returns or unused storage. No entry established.

The setup and turn logic support the names unitHealth, unitMovement and unitStepsLeft. The separate resource, rating, strength, target and strategy fields describe how the code uses those bytes. Exact game terminology and meanings of individual type or event numbers remain uncertain. Temporary fields are shared among modes. The listing uses aliases where that distinction affects interpretation. APU reads and the buffered PPU port are described as bus operations, without assuming register readback.

Indexed reads, directory offsets, record stride, byte patterns and surrounding exits support the data descriptions. Map and metatile groups can share a page. Individual grid dimensions, all sprite assignments, names of sound selections and the artwork in every pattern page have not been inferred. See the [pass evidence](../analysis/pass-001-notes.md) for the earlier bounded data inspection.
