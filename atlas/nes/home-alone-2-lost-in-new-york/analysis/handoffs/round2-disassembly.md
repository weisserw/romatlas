# Round 2 disassembly · incomplete

[Input pass-001a](../../maps/pass-001a.json) → [pass-002](../../maps/pass-002.json) SHA-256 aa9b428918101a7632aa2aaa2c533d31fc019a690dddf460a81bd9e2c66618f0. [Verification](../pass-002-verification.json) byte-identical. [Decisions and counts](../investigation.md#round-2--pass-002-disassembly-handoff--incomplete), [audit output](../pass2/check.txt). No toolkit issues found in [report](../toolkit-issues.md).

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

R1-roof-trigger, R1-motion-vectors, R1-coverage verified. No new leads. 1,361 annotated regions, 17,397 instructions, 6,757 starts observed. Preserve previous commentary while refreshing current source. Update $AC91/$AC92 to RoofTriggerIdle4D/7D, update $B148 directory including $B154 rows and $B1B4 lists (see audit output for exact bounds and two extra FFs). Keep MotionSweepVectors. Incorporate artificial house contact retries and tree ending from [redirect](../redirect/r1-returns/results.md). Four blocked offsets 0x0AF18, 0x18605, 0x1D8A9, 0x1F98A. Full current-source commentary then redirect pending.
