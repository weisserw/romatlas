# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 · pass-002 · current source reviewed

The [prior commentary](../analysis/round-1/commentary/progress.md) is preserved in full. Both frozen files differed from the current map and state. The new baseline rebuilt identically before editing. Only three physical intervals changed in the generated assembly. The [carry check](work/carry.py) compares all prior map records, verifies source identity, checks effect parsing and rebuilds source references for all 822 review entries. It is specific to these two passes.

The [source](source/game.asm) and [inventory](review.json) cover 717 code regions, 102 data regions and three explained unknown bytes. All 613 units in 1,133 physical fragments are reviewed, including the earlier CHR and RAM overlay work. No classified source is pending. TallyEffectSeed now ends at the stop before SeedHistory. JumpToDefaultTailPair explains the stack and face state, and JumpToSegmentWaveTest enters CheckSegmentWave after the owner gate. The growth selection note explains the carried bit. EffectPointers uses 41 symbolic words, with two RAM destinations and a shared first stream. The interpreter consumes 38 distinct PRG streams, with three five-byte templates at SceneSettings.

[Verification](verification.json) rebuilt the final assembly byte-identically, source SHA-256 beginning 7dbbe9caedf4edda. The [reading copy](reading-after.asm) was refreshed. [Limits](uncertainties.md) carry forward to redirect. Editorial acceptance remains pending.

## Final acceptance

[Editorial review](editorial-audit.md) and [audit](audit.json) passed for pass-002. All 822 entries and 1,133 unit fragments reviewed. Final verification matched the original and refreshed the reading copy. Three isolated bytes remain structurally unknown.
