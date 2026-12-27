# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-001 observations for redirect

Each window w maps PRG slots [4w, 4w+1, 4w+2, 4w+3]. File offsets include the sixteen-byte header. These are open questions, with the structural evidence unchanged.

* [SelectFrameTransfer](source/game.asm#L17173) uses the rotating driver's VehicleShape to choose a pointer, then indexes a size and matching entry in a descending copy. Check the 26-byte interval [$1030F–$10328](source/game.asm#L17613) against the source of VehicleShape and the complete neighboring pointer planes. In w2, $82EE + $11..$2A maps to the fragment. The corresponding $8389..$83A2 high bytes are all zero. The low bytes match an interior portion of [BuildAttributeRow](source/game.asm#L15496) in w1 and w3, and the same step in w6. Test whether the independent storage layout and the missing last operand support generic data despite stale code contents. The selector domain is a separate question.
* The nineteen isolated $60 bytes have individual notes in source. For paired branch layouts, compare the nonreflected and reflected sprite exits at [$2C19E](source/game.asm#L28380) and [$2C24F](source/game.asm#L28502), and the steering tails at [$2DF55](source/game.asm#L32810) and [$2DF83](source/game.asm#L32847). Check whether any entry path or distinct static exit contract covers the byte rather than only the following branch destination. Inspect [SeedRaceTemplate](source/game.asm#L2561) separately. Its twenty-two-byte copy excludes [$7D36](source/game.asm#L14919), and the subsequent writes replace the last six copied bytes. Neither observation alone identifies the following byte.
* Test table boundaries with the actual index origin. Several loads start before their storage because mode, rank or component count starts at one. For example the one-based driver search in [DrawRankedCar](source/game.asm#L19611) has no bound. The place array must contain the requested rank. Reuse [pass-001 inputs](../analysis/scenarios.json) if observing these paths.

Exact item names, meanings of some steering variants and shape IDs, chronology of any overwritten content, and boundaries between individual graphics or audio payloads are uncertain. The labels describe their most evident use. Several zero-page and stack-page fields have unrelated roles during a different display mode. The shared register and work names do not imply one game object for all callers. No natural execution claim follows from a service pointer or a RAM-assisted test.
