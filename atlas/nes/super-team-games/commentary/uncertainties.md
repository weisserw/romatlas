# Round 3 open meanings

RET-01 is closed for mapping under the user exception. [BypassedDriverByte](source/game.asm#L10129) at physical $7708, CPU $F6F8 in PRG 3, is generic Manual Data with confidence zero. A separate RTS or a literal both fit. Neither driver path consumes it. The [prior review](../analysis/redirect/r2/review.md) explains why the apparent address in the sprite record supplies no independent entry contract.

STRIDE-01 remains static code. [StrideKeepMotion](source/game.asm#L4387) takes the current racer in X and supplies the first lookup index without clearing bit 6. Its caller and the use of the trailing zero after the two speed profiles remain unknown.

[Earlier uncertainties](../analysis/round-1/commentary/uncertainties.md) about individual event, pose and sound meanings, short tags and display prefix remain. [NES-01](../analysis/toolkit-issues.md) limits mat testing.
