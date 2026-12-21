# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary — pass-001

All 1,432 scaffold entries reviewed over [0,262160), including the four explained gaps. The 2,090 unit records partition the same physical bytes. A routine can span several records where the baseline splits its code. The fixed pair leaves lower banks unspecified. Review covers 22,726 instructions, the header, banked structures and all 16 CHR groups. No deferred readability ranges. Editorial acceptance remains pending.

See [game.asm](source/game.asm) with [memory.inc](source/memory.inc) for pair selectors, controller, mapper, video and sound roles, actor and balloon records, state transitions and data consumers. Examples include PlayStaffRoll at line 7566, ReadMotionCommand at 9374, TestRuleResult at 10297, RunPhysicsPhases at 18189, DecodeNametable at 28031, NonMaskableInterrupt at 29547 and LoadScoreEntry at 30313. Split pointer operands and bank call selectors use CPU addresses or selector aliases separately from the physical labels. Data includes retain the original encoding. Names describe recovered roles. Small branch names use local tests or effects, including numerical masks and comparison values. Shared scratch names reflect common uses, with local aliases for overlapping workspaces.

[Unresolved interpretations](uncertainties.md) include the two different reads of $B969. No classification edits. The six unknown bytes at physical $035EB, $18007, $18CE9 and $19A62..$19A64 have boundary notes at source lines 471, 13591, 15298 and 17294. Fresh verification after local alias corrections returned byte_identical true for SHA-256 eb4eeef5ae2e97951ef49a50666b03d673253f865f913a85ae10043face33347. The reading copy was refreshed and the frozen map and state still compare equal. Disk free 23 GiB. No audit or archival work performed.

Local analysis/c1notes, c1data, c1ram, c1joins and c0 through c7 retain the annotation inputs and compact disassembly inspection. The c1edit.py helper is historical and assumes the initial source snapshot. Do not replay it over further edits. For later rounds use the current source and review inventory.
