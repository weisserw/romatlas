# Disassembly 003 → commentary

Incomplete. ROM classification: 99.99% (262139 / 262160 bytes classified; 21 bytes unknown).

[pass-003](../maps/pass-003.json), [verified](pass-003-verification.json), [source](../generated/pass-003/game.asm), [ledger and gaps](investigation.md). Both R2 leads verified, +2 Code, none pending. Full current-source review needed. Preserve natural branch labels NoiseSelectPeriod = NoiseAttackFallthrough+1 and NoiseWriteTimer = NoiseAttackFallthrough+4 and explain both load instructions, artificial SLO/DEC and BMI. Explain terminal KIL, eight unknown following bytes and unresolved FX. [NES-001](toolkit-issues.md) missing alternate starts. Prior gameplay reused. Free 21 GiB, scratch absent.
