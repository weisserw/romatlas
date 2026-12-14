# Manual fallback disassembly handoff

Phase complete: explicit user-authorized batch fallback only; next phase commentary. Input checkpoint `maps/pass-006-classified.json`; output fresh `maps/pass-007-manual-fallback.json`; state `analysis/state.json`; map `maps/current.json`.

ROM map designation coverage: 100.00% (524304 / 524304 bytes classified by map kind; 0 bytes unknown). Of these, 524300 retain evidence-backed Static classification and 4 are explicit Manual Data fallback; original code-versus-data ambiguity and meaning remain unresolved. Code17242, Data244918, Image262144. PRG30 now835 Code/7357 Data/0unknown; PRG31 now6169 Code/2023 Data/0unknown; all other bank counts unchanged.

Exact changes: singleton half-open physical ranges [253770,253771), [260431,260432), [260775,260776), [261828,261829), new region IDs2937–2940. Data/Manual, no label/view; comments explicitly retain ambiguity and user-directed status. `analysis/manual-fallback.md` explains authorization and ambiguity. Every previous entry is unchanged; prior terminal/audit/checkpoint records remain historical.

Verification: exact complement assertion before mutation; supported map.annotate×4 → map.validate → map.save → map.export succeeded. Commands/API transcript and reproducible script in `analysis/manual-fallback-evidence/`. `python3 run.py checkpoint pass-007-manual-fallback` returned ok:true, byte_identical:true; report `analysis/pass-007-manual-fallback-verification.json`. Configured binary and ROM unchanged. No toolkit issues beyond existing NES-001.

Commentary scope: reconcile only four inserted Data ranges and changed coverage/status metadata; preserve/reuse sound prior review (2940 prior inventory entries/2517 units/5472 references and final editorial acceptance) where boundaries and dependencies remain unchanged. Original four uncertainties remain explicit. Refresh source/reading copy and byte-identical check under commentary requirements. No redirect research, archive, deletion, or publication performed or authorized by this phase.
