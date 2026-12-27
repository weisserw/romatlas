# Commentary uncertainties

## Round 2 structural boundary

Physical $13D9B at $BD8B in [8,9,14,15] remains unknown. See [CheckBossBlasts and BlastSettings](source/game.asm#L6278) and the [rejection review](../analysis/redirect/r01-contracts/review.md). The scan returns through $BD8A and both seven-entry groups begin later. The isolated $60 could be another return or a separator. Reopen R002 if an independent stack path, pointer construction or separator convention distinguishes them.

R001 resolves the four sprite skips as static code. The [frame check](../analysis/pass-002/verify.py) supports the three-byte stride. No entry to the first skip is established.
## Meaning and scope

* The stage names for boss behavior, shop, dark area, travel and ending describe the mechanics seen in code. Sprite IDs, exact enemy species, effect names and natural routes for each item and scene are not all known. Several zero-page and object arrays are reused between states. The symbols give the main local role. In particular, stage and boss timers can alias positions, counters and work pointers in different phases.
* MusicCommandVectors (line 6873) supports eighteen commands. The $ED case would read into code. PlayPitchRun can also read one byte past its twelve-byte pitch series. Neither edge justifies moving a structural boundary. StoreDemoPad looks like an input recorder, but targeting the switchable PRG window does not establish writable cartridge storage.
* The first-pass evidence for panel strides, pattern transfers and table consumers was reused and checked against the actual access forms. A directory's arithmetic continuation does not guarantee valid panel data. Tiles past the transfer spans, extra audio parameters, the small unreferenced direction group and uniform tails lack confirmed consumers. Their limits are marked in source. The direct and synthetic stack targets are interpreted statically. No new execution or unedited progression claim follows from this review.
