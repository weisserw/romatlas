# Round 3 disassembly · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This map count includes one explicitly user-authorized exception to structural proof. Evidence alone covers 262159 of 262160 bytes. Before editing, the internal store and current map matched pass-002. Their entire physical unknown complement was `[[126764,1]]` (decimal offset and length), file [$1EF2C,$1EF2D), fixed PRG 15 at CPU $EF1C. After annotation the complement is `[]`.

Only that byte received generic Data of unknown meaning via map.annotate, Manual provenance, ID 2213, confidence 0. R2-return remains unresolved. Prior split-reference, stack, paired-return and layout checks could not distinguish a return stub or redundant RTS after SEI/RTS from a spacer before controller sampling. The exception supplies no new evidence for either role or reachability. All 2212 prior regions are unchanged. No gameplay, research or lead retries. Observed coverage remains 22085 bytes including artificial samples.

Code 63286, data including text 198874. PRG 15 now has 7329 code, 863 data and 0 unknown. All other counts match the pass-002 table. Each PRG and CHR bank has 8192 classified and 0 unknown, the header 16 classified and 0 unknown. Internal and portable validation passed. State, export and checkpoint map agree. The rebuild was byte-identical and the input hash unchanged. Current-source commentary review follows separately.

See [prior review](../redirect/r2/report.md), [validation](../r3/validation.log), [verification](../pass-003-verification.json) and [bank counts](../progress.md). [Toolkit report](../toolkit-issues.md) — no toolkit issues found.
