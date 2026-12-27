# Two manual classifications in pass-002

The user explicitly authorized a batch exception to structural proof for the exact physical complement of pass-001, `[[11550,1],[19881,1]]` in decimal offset and length pairs, including the iNES header. The two bytes fall within the ten-byte limit. The 233 earlier annotations remain unchanged. Both new records use generic Data with Manual provenance and confidence 0. Their meaning and execution status are unknown.

|Record|Physical byte|Fixed PRG slot|CPU|Boundary evidence|
|---|---|---|---|---|
|234|$2D1E|1|$AD0E|The wait routine has already returned. Hex formatting begins at $AD0F.|
|235|$4DA9|2|$CD99|The polling loop jumps back. A branch enters the next block at $CD9A.|

Each byte is $60. The [prior review](redirect/r1-control/review.md) found no independent entry contract or distinguishing data pattern. Both a separate RTS and an inert byte remain plausible. The exception changes how the map represents this ambiguity without resolving it.

Of 65,552 bytes, 9,991 code and 55,559 data bytes have structural support. The two manual bytes bring map coverage to 65,552, with no gaps. Only 2,136 code bytes carry Observed provenance. The [current map](../maps/current.json) has SHA-256 `14ceeab7755672263187b64afa1ed256847e49c56556c827ed0a9a872611471d`. See the [coordinator handoff](progress.md) for verification.
