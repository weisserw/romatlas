# Pass 002 open questions

The five physical one-byte gaps remain unknown. The [pass notes](../analysis/p2/handoff.md) identify the neighboring transfers and comparable direct returns. The source retains each byte in the local binary.

|Offset|PRG and CPU view|Source line|Open question|
|---:|---|---:|---|
|25947|3 $A54B|6466|Return after another return, or literal?|
|99287|12 $A3C7|8902|A $64 opcode would consume the first byte of the player entry. Is there any separate data or overlapping consumer?|
|101886|12 $ADEE|10356|Return skipped by a jump to EnterIdle or separator?|
|246115|30 $8153|14369|Return skipped by an unconditional transfer or literal?|
|260844|31 $FADC|22474|Return after the frame-service tail jump or separator?|

Redirect can inspect the split initialization and update vectors used by CreateSpawn and DispatchObject, and the saved player vectors in PRG12. Compare any hits against actual bank selection and stack expectations. A nearby legal return alone does not identify a role.

The PRG0 DAC loop now explains sample playback. The PRG1 rule tables select transitions from a three-by-three sample set. Their precise actor identities remain open. CountVariantCells and PopulateRoom constrain room tail layouts, with some packed fields still unidentified. Frame runs between handlers and the exact visible effect of each sound preset remain partly interpreted. Static names describe the mechanics without establishing natural reachability.
