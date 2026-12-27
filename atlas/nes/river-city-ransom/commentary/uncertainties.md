# Round two observations

## Collision guard

[Probe](../analysis/redirect/r1-width/probe.log) and [interpretation](../analysis/redirect/r1-width/handoff.md) resolve the former gap at file $10382 in [8,9,14,15]. With a null attack pointer and a valid body pointer, the width read uses RAM $01. Forcing that byte to $FF reached [BreakOnWidthSentinel](source/game.asm#L9731) and returned through BIT to the shared vertical-field reads. Whether ordinary play can reach it and why it leaves the previous body width intact remain open. No structural question is pending.

## Scope

Earlier references, boundary checks, traces and tile inspection are documented in ../analysis/investigation.md and ../analysis/pass1/. Text and effect roles are based on readers and state transitions. Ratings describe uses in calculations and may differ from displayed terminology. Hit masks and range classes vary with pose. Enemy and message names describe the handlers, without asserting every combination can occur.

The screen and collision banks reuse scratch, attribute and player fields. Aliases describe the local use. RAM pointers, including ApuStore, stay RAM even if their initial bytes came from an immediate constant. The driver writes an absolute store and RTS into RAM and selects the register by changing the low operand. The source of the second word used by RestoreShopFields is uncertain. SaveShopFields skips that pointer. No direct caller establishes that ReduceResistance ever reads the recovery opcode as a cost. See [editorial review](editorial-audit.md).

CHR groups are physical and can supply multiple pattern windows. Individual tile meanings and the purpose of isolated zero runs are unresolved. Packed resources have identified anchors but may also contain unused entries or unrelated material. No precise internal boundaries beyond the visible indexed structures are implied.

[EndingMessages](source/game.asm#L20796) has four bytes although ShowEnding fetches indices zero through four. An [artificial ending run](../analysis/redirect/r1-width/credits.log) confirms index four reads the first opcode of FadeEndingPage. Several table references use an operand below the actual first record because their indices start above zero. Examples include the support lift, spawn doors and bounce sounds.
