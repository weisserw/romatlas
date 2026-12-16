# Final Manual fallback record

The user explicitly authorized a batch-only exception for at most ten residual physical ROM bytes, directing generic Data annotations with Manual provenance and unknown meaning. This authorization overrides further structural-proof requirements for these residual bytes only. The exact pre-edit complement was verified as three one-byte ranges: [6037,6038), [11105,11106), [124076,124077). No broader exception was used.

These bytes remain ambiguous between isolated instruction encodings and literal values: physical6037 ($EA, PRG0 CPU$9785),11105 ($60, PRG1 CPU$8B51),124076 ($60, fixed PRG15 CPU$E49C). Historical evidence and rejection reasoning remain at analysis/redirect/round3-attempt01/rejection-review.md and analysis/coordinator-rejection-review.md. No new observation or static proof resolved those alternatives. Unknown meaning does not mean an Unknown map region: each is now one-byte generic Data with Manual provenance and confidence0.

The supported annotation API saved/exported the map and produced fresh byte-identical checkpoint pass-004-manual-fallback. All prior regions were preserved exactly, and input/game.nes remains unchanged. The classified total is262160/262160 (100.00%), zero unclassified bytes:262157 evidence-backed bytes plus3 user-directed fallback bytes. Whole-ROM evidence-backed structural proof is not claimed. See disassembly-handoff.md, supported-api.json, classification-counts.json and analysis/pass-004-manual-fallback-verification.json.

Retain this record with final conclusions. No archive execution, deletion, publication or toolkit modification is authorized or performed.
