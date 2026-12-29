## Round 3 disassembly • pass-003 complete under the one-byte exception

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Pass-002](../../maps/pass-002.json), state and export matched before the edit. Their sole uncovered interval was exactly the user-authorized batch exception [[118986,1]], physical [118986,118987) or [0x1D0CA,0x1D0CB) including header. PRG 14, CPU $D0BA in effective [*,*,14,15]. [API procedure](apply.py) restored state and added only unlabeled generic Data #982 via map.annotate with Manual provenance and unknown meaning. The toolkit advanced next_id to 983. All prior records are unchanged.

[R1-TITLE review](../redirect/r2-title/review.md) still leaves $60 ambiguous between a redundant RTS and a literal. JMP bypasses it, the palette begins at $D0BB, and neither an independent entry nor a layout establishes its role. The user waived structural proof for this byte alone. The [lead](../leads.json) remains unresolved on evidence, with no remaining mapping gap. R1-TEXT and R1-RASTER remain verified. No new investigation or gameplay. [Counts](counts.md) show 24,926 code and 368,306 data including the exception. [Recount](count.py) confirms prior 4,718 sampled ROM starts in Code, 4,262 natural.

Internal validation and checkpoint validation passed. State, current export and [pass-003](../../maps/pass-003.json) match SHA-256 947d4b8b6baf83fb657c1c809bb45edcd59752a0a21f3ae2d24dcd1b5dd69ba5. [Rebuild](../pass-003-verification.json) byte-identical to unchanged input e29f1cb84391e799275059f3620cafe4ed40768e0eedfbaca08936ce9dce3008. [Report](../toolkit-issues.md) lists no toolkit issues found. Next phase should refresh commentary against [pass-003 source](../../generated/pass-003/game.asm), preserving this uncertainty.
