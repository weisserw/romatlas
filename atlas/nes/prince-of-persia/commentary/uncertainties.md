# Commentary uncertainties

## Round 2, pass-002

[UnresolvedExitByte](source/game.asm#L8419) is generic Manual Data by explicit user exception at physical 83743 only. Structural confidence remains zero. The name describes its position after the stage exit. No known consumer establishes its purpose or execution. The [pass decision](../analysis/progress.md#round-2-disassembly--pass-002-manual-exception) changes the inventory only. R1-870F remains blocked and R1-AF07 rejected.

The [redirect results](../analysis/redirect/r1/results.md) update the initial questions below.

## Round 1, pass-001

- [CheckStageWrap and UnresolvedExitByte](source/game.asm#L8398). Physical [0x1471f,0x14720) in slots [10,11,14,15] lies beyond a tail jump to StartStageDisplay. Compare direct entry at $86f3 from $d03e and $d0c7, and $8710 from DamagePrimaryActor. [Redirect review](../analysis/redirect/r1/results.md) found no selection by the three indirect dispatch tables or supported stack-generated return for the intervening $870f. The stage transfer resets the stack during room entry. An isolated RTS value has no demonstrated caller. Unlike the return at $a4ff under selection two, it lacks an explicit jump across the preceding path.
- [PaintCellIndicator](source/game.asm#L3065). Physical 0xaf09 branches to 0xaf17 in slots [4,5,14,15]. Taking it requires StripReady zero, TriggerCount nonzero and SceneVariant nonzero in the interrupt. [ScanRoomTriggers](source/game.asm#L11001) rejects nonzero SceneVariant before either path to the increment. A locked scan can retain a prior count, but [room setup](source/game.asm#L8465) clears it while ScreenBusy suppresses video work. No supported carryover into a nonzero variant was found. The indexed table and control constraints support the existing data boundary.
- [TruncatedCopy](source/game.asm#L625). Compared 0x9250 and 0x1d250 directly. Eight bytes match through the JSR opcode. The next two bytes of DrawVictoryStory would imply $25a2, unlike $d4a2 in fixed code. This corroborates the fragment interpretation without establishing a linker history.
- The mode, pose, terrain, timing and audio parameter names describe local effects. Character identities, natural late-stage selection, the purposes of some packed subsequences and individual tile subjects remain uncertain. Several RAM cells are reused as scratch, notably the command area, password and saved-strip buffers and the zero-page pointer pairs. Constants for switchable addresses must be read with the bank selection active at use.

## Round 1 editorial findings

[Stage exit](source/game.asm#L8374) uses the two art pointer cells as an elapsed counter after a transition. [StartScriptMusic](source/game.asm#L16026) stores the nonzero index left by tune setup as the gate. Its precise timing under every possible interrupt remains untested.

[Level 13 combat](source/game.asm#L15821) was seen after artificial room, facing and encounter setup. Room zero selected cell seven. The opponent resembles Jaffar, but natural progression and opponent identity remain unverified. [Time expiry](source/game.asm#L5894) was confirmed by starting just before the borrow past 00. [Digit editing](source/game.asm#L4017) was reached by normal controller input. The password rejection flag is set on an all-zero code or check-digit mismatch.
