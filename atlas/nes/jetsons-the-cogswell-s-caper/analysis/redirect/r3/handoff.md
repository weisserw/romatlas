# Round 3 redirect closure

[Pass-003 verification](../../pass-003-verification.json) and [commentary](../../c3/handoff.md) complete. Map and state SHA-256 `6b15119c9710ab084bb5e19e9cc0b9388afb7fcc3600eb8431cd5e1a9c717305`. [Bank counts and exception](../../d3/handoff.md) cover 393,232 bytes with 61,654 code, 331,578 non-code and zero unknown.

Only the user's exception accounts for the five one-byte Manual Data records 3226–3230. [R2 boundaries](../r2/results) pair file offsets with CPU addresses in effective 8 KiB banks, listed in slot order.

|Banks (decimal)|File → CPU (hex)|
|---|---|
|2,3,14,15|05EE8 → 9ED8 and 0790C → B8FC|
|8,9,14,15|13027 → B017 and 13B80 → BB70|
|10,11,14,15|17A81 → BA71|

The [R2 review](../r2/handoff.md) still applies. Each $60 follows a JMP and precedes a separately entered instruction. No independent entry or boundary contract distinguishes residual RTS from separator. Roles and reachability remain unresolved.

[Leads](../../leads.json) R1-flow, R1-data and R1-veneers remain verified. Zero added, updated or ready. No unknown ranges or new evidence to reopen research. No new trials, source or map changes. Final editorial audit pending.
