# Final editorial review · pass 002

The frozen baseline matches the current map and state. Checked the 336-region inventory and each unit reference against the defining source label. The 623 unit records represent 475 distinct physical units because some routines cross scaffold boundaries. Retained previous reviews for unchanged material. Reviewed numeric names for embedded addresses. Pose and profile indices, pattern banks and tile coordinates refer to their respective formats.

[Movement](source/game.asm#L4157) now explains the unequal descent timers and [CPU landing](source/game.asm#L5442) behavior. ShortMoveTicks consistently marks ten-tick comparisons on MoveTimer. JumpPhaseTicks marks the four sixteen-tick transitions. SecondY records indirect use via an indexed object slot.

[Audio](source/game.asm#L9011) now identifies the possible register destinations when the nonzero triangle case leaves X at six. Hardware effects remain unclear. Corrected the shared [command table](source/game.asm#L9237) explanation to distinguish return destinations and described the suppressed sweep write in RawEvent. The null slot remains static code without an established caller.

[BetweenEvents](source/game.asm#L8992) remains one unknown byte at file $3C7E. [Rejection review](../analysis/redirect/r02-parser/review.md) explains why neither the stream walk nor BRK behavior determines its role. [Semantic limits](uncertainties.md) remain documented. Editorial acceptance is independent of whole-ROM classification.

The [toolkit audit](audit.json) passed all 336 regions and 623 records. It rebuilt [byte-identically](verification.json) and refreshed [the reading copy](reading-after.asm).
