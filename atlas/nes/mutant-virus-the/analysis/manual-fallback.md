# Manual structural exception

## Round 2 disassembly handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a structural exception for the exact residual of at most ten bytes. Before writing, I verified the ROM hash, identical pass-001, current and state files, and the complete physical complement including the header. The eight [offset, length] pairs in decimal were `[[63,1],[16447,1],[32831,1],[49215,1],[65599,1],[81983,1],[98367,1],[114751,1]]`. These are file $003F, $403F, $803F, $C03F, $1003F, $1403F, $1803F and $1C03F, one byte each.

Each $40 after JMP $C030 could be an isolated RTI or an alignment byte. The [prior review](redirect/r1-reset/review.md) found neither an independent interrupt entry nor a distinguishing layout rule. R1-return and R1-layout remain blocked. No new tracing or reachability inference. Only these eight bytes received generic Data via map.annotate, Manual provenance, unknown meaning, no labels, confidence 0.5 to preserve uncertainty. The other 632 regions are unchanged.

Header 16/16 classified. PRG 0–15 and CHR 0–15 each 8192/8192 classified, zero unknown in every bank. Relative to pass-001, add one non-code byte to each even PRG bank. Code remains 26292 bytes including 9408 Observed. Non-code totals 235868 including eight by exception.

Internal map.validate and portable validation passed. State, current and [pass-002](../maps/pass-002.json) share SHA-256 913878ded854be9e2ba2d46d48391d6e576e68b3f882a19dfdc6ccc05702251a. [Checkpoint verification](pass-002-verification.json) confirms a byte-identical rebuild of the unchanged ROM. [NES-001](toolkit-issues.md) remains nonblocking. Carry the ambiguity forward into commentary and audit against pass-002.
