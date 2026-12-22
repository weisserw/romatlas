# Pass 003 open questions

Four single bytes remain unknown. Each could be a spare return or a separator. See the [bank and transfer checks](../analysis/redirect/r2/handoff.md).

|Offset|PRG and CPU view|Source line|Open question|
|---:|---|---:|---|
|25947|3 $A54B|6466|Return after another return, or literal?|
|101886|12 $ADEE|10356|Return skipped by a jump to EnterIdle or separator?|
|246115|30 $8153|14369|Return skipped by an unconditional transfer or literal?|
|260844|31 $FADC|22474|Return after the frame-service tail jump or separator?|

The object and player vectors inspected so far miss all four bytes. Revisit on evidence of a separate entry or a repeated layout that constrains the role. In PRG12 the isolated $64 before RunPlayerTask is now generic data. An overlapping decode would lose the saved R6 bank on the tracked path. No reader or record format has surfaced in the [pass review](../analysis/p3/handoff.md).

The PRG0 DAC loop now explains sample playback. The PRG1 rule tables select transitions from a three-by-three sample set. Their precise actor identities remain open. CountVariantCells and PopulateRoom constrain room tail layouts, with some packed fields still unidentified. Frame runs between handlers and the exact visible effect of each sound preset remain partly interpreted. Static names describe the mechanics without establishing natural reachability.
