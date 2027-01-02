# Editorial acceptance for pass-002

I compared every [review entry](review.json) with the current map by physical range, region ID and kind. The unit fragments cover each region exactly as a union. All 871 prior annotations survived. The five new entries explain the [Manual Data exception](uncertainties.md) at their individual boundaries. I checked the source changes against the [prior review](../analysis/round-1/commentary/editorial-audit.md) and retained review credit for unchanged work.

## Reading checks

In the [reading copy](reading-after.asm), EmitSpriteGroup at line 560 rotates the sign back into the Y offset and uses carry to select cached attributes. The overflow branches consume the placement without advancing the output cursor. SpawnWaveActor at 4677 adds two pages for the first shift carry and one for the second, then skips the leading placement field before reading X. The placement base occupies just two bytes.

SelectOpeningRange at 7521 distinguishes the initial motion, three oscillation ranges and exit. DecodeNoteLength at 8762 shows how the low nibble extends the base duration and the high nibble selects a rest. The pitched path uses the low product byte and counts successful subtractions of ten through carry. BufferPpuRuns at 13194 reserves a length field and checks the entire run before consuming the tag. DeferBufferedRun advances only by accepted output so the rejected tag remains available.

I checked numeric suffixes for embedded addresses and reviewed the five isolated includes against their neighboring branches and data. No outstanding naming or explanation gaps remain. The user authorized generic Data for these bytes without structural proof. Their original roles remain open. See the [strict audit](audit.json) and [verification](verification.json) for mechanical checks.
