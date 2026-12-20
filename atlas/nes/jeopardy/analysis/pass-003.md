# Pass-003 classification and exception

The user explicitly authorized a batch exception to structural proof for the exact pass-002 complement `[[4091,1]]` in decimal file offset and length. Region 377 covers only [0x0FFB,0x0FFC), CPU $8FEB in AxROM page 0 with PRG banks [0,1,2,3]. The annotation records generic Data with Manual provenance and zero confidence. Its meaning is unknown.

The preceding return at $8FEA ends the repeat path. Local branches land there or at $8FF1. The load at $8FEC starts a self-contained setter. The isolated $60 could be an independent return or a stray byte. Neither possibility follows from those boundaries. The [R1-RET review](redirect/r2/review.md) still applies. No new execution or packing evidence was obtained.

The [map](../maps/current.json) retains all 376 earlier regions unchanged. Evidence supports 131,087 bytes. The exception adds one byte to Data in bank 0, bringing coverage to 131,088 bytes. Observed counts are a subset of Code. The [scenarios](scenarios.json) retain 1,188 natural instruction starts and 1,205 additional starts under assisted play. Physical banks are 8 KiB each.

| Bank | Code | Data | Text | Padding | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 | 0 | 0 |
| 0 | 6449 | 1432 | 311 | 0 | 0 | 2250 |
| 1 | 4215 | 2722 | 1255 | 0 | 0 | 981 |
| 2 | 956 | 7236 | 0 | 0 | 0 | 530 |
| 3 | 428 | 7342 | 0 | 422 | 0 | 375 |
| 4 | 1038 | 7154 | 0 | 0 | 0 | 435 |
| 5 | 82 | 8110 | 0 | 0 | 0 | 0 |
| 6 | 0 | 8192 | 0 | 0 | 0 | 0 |
| 7 | 416 | 6117 | 0 | 1659 | 0 | 60 |
| 8 | 418 | 7774 | 0 | 0 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 | 0 | 0 |
| 10 | 0 | 8192 | 0 | 0 | 0 | 0 |
| 11 | 88 | 7791 | 0 | 313 | 0 | 0 |
| 12 | 1109 | 7083 | 0 | 0 | 0 | 488 |
| 13 | 0 | 8192 | 0 | 0 | 0 | 0 |
| 14 | 0 | 8192 | 0 | 0 | 0 | 0 |
| 15 | 64 | 7797 | 0 | 331 | 0 | 8 |
| Total | 15263 | 111534 | 1566 | 2725 | 0 | 5127 |
