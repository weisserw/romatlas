# Editorial acceptance · pass-003

Reused the reviewed baseline and checked the full inventory against the
[redirect findings](../analysis/redirect/r3-closure/review.md). The 1,503 units
partition their 1,054 scaffold regions, including coverage splits within
routines. Every unit has a summary, context and current source location.
Code contexts agree with the phase-1 views. All code unit names resolve.
Checked for address tokens and attached numeric suffixes, unnamed memory
operands, stale aliases and misleading comments. Preset and result numbers
are selector values. Short return paths and fixed jump entries share their
caller's or table's explanation where appropriate.

## Changes

- [Screen descriptors](source/game.asm#L2652) cover file $082D6–08384.
  The 35 records identify 31 pictures. [Scoring](source/game.asm#L27008)
  supplies three additional streams directly through ScreenStream and
  ScreenStreamHigh with banks 4, 5, 14 and 15 active. The destination
  table therefore has 38 entries.
- All 34 pictures in $08385–0B203 have separate labels and output sizes.
  Preset 23 crosses the physical bank boundary. The [decoder](source/game.asm#L2324)
  fetches a count before seeing the end opcode, so the discarded byte
  belongs to the following object. Its exit tests whether a final flush
  is needed. This exit previously shared a review unit with the descriptor
  loader. [Decoder checks](../analysis/redirect/r3-closure/check.txt)
  establish stream bounds without assuming execution of every preset.
- [Palette targets](source/game.asm#L2762) start at file $0B204. Checked
  all 28 pointers. Selector 26 points past the two sixteen-byte trophy
  rows into a separate background target. [Staging](source/game.asm#L2493)
  now names both pointer halves according to their use.
- [Throw height](source/game.asm#L7748) has 255 bytes before the pitcher
  routine. The pitch limits and starting ratings follow that code. Index
  255 is unproven. Kept the earlier distance and sprite divisions tentative.

[Interpretation limits](uncertainties.md) remain for game rules, some
packed assets, natural reachability and the season route to credits.
No deferred editorial work or change to structural classification.
The [acceptance result](audit.json) records the verification and inventory.
