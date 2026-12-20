# Round 2 commentary

Pass-002 covers 262,157 of 262,160 bytes. Compared both frozen inputs against the new map and state. Preserved [round 1](../analysis/round-1/commentary/progress.md) before preparation. Checked generated boundaries and prior evidence for all 1,146 entries. Carried review for matching ranges and replaced all ten formerly unknown reviews. All 40,305 code bytes have unit coverage. Reviewed 792 named units including 653 code units across 1,517 records. All 370 distinct direct calls land on named units. No readability gaps deferred. Editorial audit pending.

BusyAudioEntry now jumps to TickSound. Four static return stubs distinguish the satellite, steering, leaper and pursuer paths. Two spacers explain the synthetic returns. Resolved 118 raw absolute operands with consumer names and offsets including TravelCullMasks and SceneCuePalette. Indexed bases may precede the accessed bytes. See [uncertainties](uncertainties.md).

The [fresh rebuild](verification.json) matched SHA-256 fc9a9d84147840282842105777a15a9be540c6343098b3a92700320c2ad6c791 and reading-after.asm was refreshed. The local r2 helpers are historical intermediate edits and omit the final name refinements.
