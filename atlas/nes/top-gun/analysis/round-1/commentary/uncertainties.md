# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1, pass-001

[D1-Returns](../analysis/investigation.md) remains the sole structural question. Physical offsets include the header. Each byte is $60. The source records the surrounding consumers and possible return or data role. For redirect compare the tail jumps with matched live return and stack contracts and inspect indexed consumers or alternate entries at each boundary. A shared pattern alone leaves the roles uncertain.

|File offset|16 KiB page|CPU|Source line in game.asm|Adjacent contract|
|---|---|---|---|---|
|14E83|5|8E73|3813|Last preset pair jumps to LoadTargetRecords|
|156B9|5|96A9|4792|Two-byte placement pointer then separate transfer handler|
|19CC0|6|9CB0|8523|Sweep-write tail then data decoder|
|19E4D|6|9E3D|8798|Rest writes volume, pitched notes branch beyond|
|19F01|6|9EF1|8931|Period-write tail before big-endian note table|

Other limits concern meaning. Five identical ObjectFramePointers address executable bytes at UpdateTargetTiles. LookupTargetSprite has a coherent read contract but the intended reuse remains uncertain. The permutation preceding TurnTowardPlayer and last four bytes after the target indicator preset lack a specific consumer. The directory points, tags and indexed fields of grouped sprite, wave, panel, collision and sound data have stronger support than the boundaries of individual shared records. Text rows include apparent credit names, with only the restart message confirmed in the sampled ending. Scene aliases and inferred flight labels describe mechanical behavior. Exact original variable names, physical units, artificial-route reachability in ordinary play and full coverage of every cue or actor variant are not claimed.
