# Shadow of the Ninja — terminal incomplete classification

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

Rounding accounts for the displayed percentage. Pass-002 has 48,469 code bytes (14,226 Observed, 34,243 Static) and 213,681 non-code bytes. The nine gaps below are excluded. Physical offsets are hexadecimal and include the 16-byte header. CPU addresses use the indicated 8 KiB bank. PRG 0 runs with [14,0,1,15], 4, 8 and 12 occupy the second slot with 14 and 15 fixed, and bank 14 needs no particular middle slots.

|File bytes, inclusive|PRG|CPU|Open question|
|---|---:|---|---|
|004B1|0|A4A1|Return or literal before eight link frames|
|01E87–01E88|0|BE77–BE78|Two possible returns or skipped bytes before the segment track|
|0859C|4|A58C|Extra return after the row increment and exit|
|08CE0|4|ACD0|Possible return between effect handlers|
|0935F|4|B34F|Possible return between drawing and the down-right probe path|
|09B21|4|BB11|Possible return after the shared weapon exit|
|112D6|8|B2C6|Possible separate event return|
|186D2|12|A6C2|NOP prefix or padding before template reset|
|1D643|14|9633|Possible return between pose and supply handling|

## Coordinator rejection decision

I accept the [round 2 rejection review](redirect/r2/review.md). I checked its [producer and comparison tests](redirect/r2/check.py), [results](redirect/r2/out.txt), [earlier operand scan](redirect/r1/scan.txt) and the [annotated source](../commentary/source/game.asm) at the gaps, dispatchers and pose analogues. Short dispatch increments Y twice after doubling the selector, including wrap to the return address for the high byte. The wide path adjusts the pointer high byte. Neither search found a candidate. The indexed segment delay read would need indices 162 or 163 while its loop runs from five to zero. These exclusions apply to the tested producers only.

The ground pose case is the strongest resemblance to a retained exit. ClimbDown calls the same pose helper and returns, but the ground path jumps. Hang and climb also jump to the pose helper, with the supply check immediately following each jump. This rules out a required extra exit, while leaving an abandoned return plausible. The nine apparent returns recur at skipped boundaries. The two tables beginning with 60 demonstrate ambiguity for longer objects only. The adjacent pair could be code or a two-byte separator even when tested one byte at a time. None has the independent selector of the bank 12 wrapper or the repeated extended epilogue of the alternate contact test. No instruction or data consumer explains the extra EA before the seven calls' common destination. A separator is plausible throughout, but no consistent padding requirement identifies these as non-code. Neither forcing entry nor observing more ordinary play would distinguish these interpretations on present evidence.

All seven [round 1 proposals](redirect/r1/findings.md) were [independently verified](d2/review.md). No new lead remains ready in the [local record](leads.json). Reopen only with a discriminating producer, parallel sequence or packing constraint. [Scenarios](scenarios.json) include normal play, edited later stages, the final encounter logic on stale room graphics and the staff display after a nametable correction. No ordinary victory or full credit roll is established. See [progress](progress.md) for bank totals and checkpoint identity, [commentary](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md) for reading notes. The local toolkit report records NES-01, a controller syntax mismatch worked around by sending complete button lists.
