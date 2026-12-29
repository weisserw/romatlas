# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Disassembly pass-001 · incomplete
ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

18460 code bytes and 243699 data bytes including images and padding. 582 regions with evidence and 63 labels. 5678 unique instruction bytes from 2846 contextualized physical starts across sampled routes including artificial states. Editorial review pending.

| Physical 8 KiB bank | Code | Data | Unknown | Observed code |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 0 | 0 |
| PRG 1 | 0 | 8192 | 0 | 0 |
| PRG 2 | 0 | 8192 | 0 | 0 |
| PRG 3 | 924 | 7268 | 0 | 43 |
| PRG 4 | 0 | 8192 | 0 | 0 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 0 | 8192 | 0 | 0 |
| PRG 9 | 0 | 8192 | 0 | 0 |
| PRG 10 | 0 | 8192 | 0 | 0 |
| PRG 11 | 0 | 8192 | 0 | 0 |
| PRG 12 | 488 | 7703 | 1 | 197 |
| PRG 13 | 4639 | 3553 | 0 | 945 |
| PRG 14 | 7337 | 855 | 0 | 1634 |
| PRG 15 | 5072 | 3120 | 0 | 2859 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |

Only unknown is file $1806C (PRG 12, CPU $805C with [12,13,14,15]). See [flow review](pass1/check.log) and [scenarios](scenarios.json). No incoming leads. Title and file play verified naturally. RAM and PC shortcuts confirmed late rooms, death, final battle, royal victory and terminal loop. Artificial execution establishes no natural progression.

Internal validation and current export succeeded. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both rebuilt byte-identically. [Frozen map](../maps/pass-001.json) SHA-256 a6d7ce131171bcf0506ed00ca7088936b4eb16aca09c741cfd6e9280709ccaef. [Local source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Structure and handoff

[Vector discovery](pass1/vectors.json) gave 39 candidates before conservative stops. Reset clears RAM, E8A4 selects consecutive banks with R6/R7, E908 preserves mode and EAD9/EAF3 nest pair changes. Fixed code uses null lower slots when unasserted. [Flow](pass1/flow.py) uses bounded toolkit decode batches, merges instruction roots by physical identity and checks the effective aliases in saved aggregate contexts. Zero retained detail intentionally drops detail events. All cited summaries had zero aggregate losses. An initial 10-frame timing probe exceeded the one-second default and was discarded. Replays used explicit longer budgets.

[Control review](pass1/check.log) examined residual pattern hits and checked instruction overlaps. B079 and B23A have constant flags excluding fallthrough. E91F resumes after eight selectors, E9DE consumes the inline screen and returns to the outer caller. EBEF and FAAD pull the stacked address, double the selector and jump through the inline words. D097 holds 94 script targets before D153. The service arrays at $8000/$8020/$8040 and $B000 feed EC9C via EC0C/30/54/78. Handler bodies, stack exits, neighboring boundaries and shared data references support these static roots independently of which commands naturally fire. [Side entries](pass1/side.py) give extra routine contracts, including C488 matching C439's loop and B9D6 restoring the B8B8 saves after the terminal loop. CD63 transfers directly to the matching CD5E register restore. No live callers claimed for isolated tails.

[Region rationale](pass1/map1.py) records strict tiling checks for 76+56 scenes and FF section boundaries. CA9A and C424 consume message pointers and packed bits, CFE8 selects scripts, F416 selects sound. Low-frequency code-like signatures in the packed banks fell inside streams or repeated tile and mask rows. Generic data remains where exact subdivisions are uncertain, including repeated coordinate-like groups at A7D1, A874 and A9A2. Instruction coverage is sampled only. All map offsets include the header.

**Redirect question.** $1806C is byte 60 between the 14th $8040 service word BB93 and the pointed $805D sprite routine. It has no matched direct LE $805C reference in the inspected code pairs or accepted fetch. Index 14 of the same dispatch would mix 60 with A9 of the next routine and would not itself target $805C. Investigate whether any other consumer uses that byte, including split addresses or a service entry convention. A spare RTS and a single data byte are both plausible. Do not force PC there as proof. Review isolated static tails at commentary. Preserve pass-001 and do not rerun its map builder against later work.

## Round 2 · pass-002

[Round 2 counts, bank delta and checkpoint](progress.md#round-2--disassembly-pass-002--complete-under-the-user-exception). The [r1-service review](redirect/r1-service/handoff.md) remains unchanged. No lead IDs, new experiments or reachability findings. The user authorized Manual generic Data only for file [$1806C,$1806D), PRG 12 CPU $805C under [12,13,14,15]. Meaning and RTS versus data remain unresolved. This closes the map by exception with no additional structural evidence. [Verification](pass-002-verification.json) passed.
