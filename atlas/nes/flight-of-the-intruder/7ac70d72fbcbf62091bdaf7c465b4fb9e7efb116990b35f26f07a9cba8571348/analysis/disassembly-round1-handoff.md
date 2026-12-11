# Round 1 disassembly handoff

Scope: exactly one bounded disassembly pass; no commentary/redirect work performed. Status incomplete.

ROM classification: 40.00% (52441 / 131088 bytes classified; 78647 bytes unknown).

Checkpoint `pass-001-audited`: internal `analysis/state.json`, current/frozen maps `maps/current.json` / `maps/pass-001-audited.json`; `analysis/pass-001-audited-verification.json` confirms byte-identical source in `generated/pass-001-audited/`. Configured release binary used; ROM hash unchanged. Counts/per-bank and unknown complement: `analysis/pass-001/counts.json`, `unknown-ranges.json`.

Findings: 21,765 code bytes, 30,676 data/text bytes. Validated fixed-bank vectors; bank-aware observed roots and static branch closure. Mode interface requested RAM $44 / transition $35 bit0; C007 five 8-byte records, C02F five bank selectors. Natural title→map→takeoff→F-4 weapons/steering. Artificial mode2→A-6 combat verified. Static direct-call extension added 1,803 bytes net; no call-return/mapper propagation. Four hypothetical NMI $81F9 contexts rejected (12 bytes removed) after body audit; only observed bank8 target retained. Primary `call-audit.json` scopes that rejection.

Open: R1-ASSETS (inspect upload/graphics consumers and bound irregular asset blocks); R1-PROGRESSION (complete campaign/waypoint/landing/ending entry contracts); R1-STATIC-CALLS (bank-preservation and indirect dispatch contracts). See `analysis/leads.json` for exact recipes and evidence. No ready leads inherited at start. R1-MODES verified. No terminal exhaustion assessment; productive redirect research remains.

Gameplay shortcuts are attempts unless checklist says visited. Mission6/12 map variants did not prove full campaign state; landing variants stayed on deck; ending map recipe selected licensing, direct renderer attempt black. Avoid repeating these unchanged. All exact patches, restores, releases, frame budgets, trace-disabled intervals and local evidence links are in `analysis/scenarios.json` and `analysis/pass-001/replay/`. Snapshot replay uses same configured build and reasserted inputs.

Next: complete current-source commentary/readability, then redirect. Full-ROM classification/readability/editorial completion are separate; only classification/fidelity work completed here. No toolkit issues found; persistent report `analysis/toolkit-issues.md`.
