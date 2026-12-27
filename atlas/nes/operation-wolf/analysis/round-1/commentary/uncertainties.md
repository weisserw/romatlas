# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* Light timing at [MeasureRow](source/game.asm#L15377) in fixed PRG 14. The calculation at physical 1C5A7 adds X:Y to C82D, so the FF run [1CE5E,1CF39) could reject late reads. The largest four nominal indices reach [1CF39,1CF3D), already the mode dispatcher. A bounded check for redirect is to count poll cycles against the last illuminated scanline under NTSC timing. No evidence shows that these late samples occur or that any code boundary should change. The alternate extended input signature also lacks confirmed peripheral identity.
* Actor class names distinguish quota pairs and separate attack and escort behavior. Exact character identities and unseen spawn combinations remain tentative. [LateReadPath](source/game.asm#L2850) decodes script marks and [UploadStrip](source/game.asm#L11028) consumes prepared columns. The physical actor and scenery payloads still contain interleaved lists whose interior endpoints are uncertain. Picture and audio data have similar limits. Table words, tuple sizes, indexed references, repeated layouts and uniform runs were checked alongside the [structural evidence](../analysis/r1-evidence.md). The eighteen established sound commands do not certify the full theoretical command range.
* CHR pages preserve their physical identities. No attempt to infer unique asset names or displayed status for every tile. Light sensor, manual selection and static entries are interpretations from code. Only the saved [routes](../analysis/scenarios.json) establish observed execution.
