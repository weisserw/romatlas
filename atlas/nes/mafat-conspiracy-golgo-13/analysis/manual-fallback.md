# Pass-003 manual classification record

The user explicitly authorized generic Data for this batch alone if at most ten physical bytes remained unclassified. The input hash matched the workspace. Independent coverage checks on the saved state, exported map and pass-002 checkpoint found exactly the four singletons below and no overlaps. Offsets count from the start of the file, including the 16-byte header. The fixed CPU slots use physical PRG banks 14 and 15. The two switchable slots are unspecified.

| Region | File offset | Length | Bank | CPU | Why the original role is unresolved |
|---|---|---:|---:|---|---|
| 743 | 116909 ($1C8AD) | 1 | 14 | $C89D | The branch skips a possible PLA. Known paths supply no corresponding saved byte. |
| 744 | 123911 ($1E407) | 1 | 15 | $E3F7 | A further raster record would cross into IRQ. No known callback selects the possible RTS. |
| 745 | 124400 ($1E5F0) | 1 | 15 | $E5E0 | The road routine already returns. NMI enters just past the possible RTI. |
| 746 | 126815 ($1EF5F) | 1 | 15 | $EF4F | The preceding tail jump already transfers control. Similar following bytes elsewhere can be instructions or table contents. |

The [rejection review](redirect/r02-returns/review.md) still applies. An isolated literal and an independent instruction remain possible at each offset. No new execution, consumer, format or structural inference justifies choosing between them. The user authorized the mapping decision directly. All four map.annotate entries use Data, Manual provenance, confidence 0, empty evidence and no label or execution view. Their meanings remain unknown.

The original 742 regions are unchanged. Static accounts for 252,815 bytes and Observed for 9,341. The four Manual bytes bring mapped coverage to 262,160 bytes in 746 regions. Observed provenance counts reflect the saved map. The broader [scenario history](scenarios.json) also includes later traces over previously classified code.

The [current map](../maps/current.json) has SHA-256 `7e589ed4bf99ed50c76e9843558ddcc08abe4edb08a9a1ea7004f13382765286`. The pass-003 rebuild matches the original SHA-256 `780f055427d9fb57e0a2e12f4eadc60f59ab66c87f3b2a6b0412f42c6fd07059`. Byte identity verifies preservation of the bytes. It cannot resolve their original role.
