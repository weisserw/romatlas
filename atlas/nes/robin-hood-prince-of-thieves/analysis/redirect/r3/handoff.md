# Round 3 terminal redirect

[Pass-003](../../../maps/pass-003.json), [state](../../state.json) and [current export](../../../maps/current.json) match SHA-256 c25d0782ba9ae1bb16560882ac2353da2ca6d2fd0cafc974194db3ffd1910dae. Counting physical intervals once and checking for overlap confirmed the pass-002 complement `[[245908,1]]` and current complement `[]`. All 262160 bytes are mapped, 34227 code and 227933 other. [Disassembly](../../d3/handoff.md) accepted the single user-authorized Manual Data exception in region 1055, confidence zero. [Commentary](../../c3/handoff.md) reports complete review and byte-identical verification.

The [R1-06 rejection](../r2/handoff.md) stands on [unchanged evidence](../r2/results.txt). At physical [$3C094,$3C095), CPU $C084 in [unknown, unknown, 30, 31], the preceding RTS and independent $C085 entry fix the bounds. Neither the interrupt layout nor the data references distinguish a spare RTI from incidental residue. The exception supplies no structural or reachability evidence.

[Leads](../../leads.json) R1-01 through R1-05 remain verified. R1-06 remains blocked as an RTI hypothesis. No ready, added or revised leads, zero bytes proposed or accepted in redirect. No research reopened. Scratch 7 MiB, 21 GiB free.
