# Round 2 open questions

STRIDE-01 is now static code. [StrideKeepMotion](source/game.asm#L4387) takes the current racer in X and supplies the first lookup index without clearing bit 6. The caller remains unknown. The final zero following the two speed profiles has no established use.

RET-01 at physical $7708, CPU $F6F8 in PRG 3 remains unknown. [Driver boundary](source/game.asm#L10132) and [prior tests](../analysis/redirect/r1/review.md) explain the adjacent exit, branch target and false pointer in a sprite tuple. No new structural lead. If a split target producer emerges, check its consumer and stack convention against both paths before promoting this byte.

[Earlier uncertainties](../analysis/round-1/commentary/uncertainties.md) about individual event, pose and sound meanings, short tags and display prefix remain. Later artificial tournament runs supplement static analysis. [NES-01](../analysis/toolkit-issues.md) still limits mat testing.
