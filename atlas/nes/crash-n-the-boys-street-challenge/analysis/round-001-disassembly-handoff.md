# Round 001 disassembly handoff

ROM classification: 62.44% (163698 / 262160 bytes classified; 98462 bytes unknown).

Incomplete; ordinary easy-gain handoff to commentary/redirect.

- Final verified checkpoint: `maps/pass-001.json`, `generated/pass-001`, `analysis/pass-001-verification.json`; byte-identical true. Current internal state `analysis/state.json`, portable map `maps/current.json`.
- Annotated header, separate CHR graphics, hardware vectors, accepted observed/static code, exact uniform $FF generic data and encoded dialogue/directory in PRG10/11. Every classified region has evidence. See `analysis/round-001/final-metrics.json` for code/data/unknown per bank and separate observed-byte count.
- Full instruction review: `analysis/round-001/instruction-audit.json`; traversal pages `extended-static.json`, `static-initial.json`. Only one unofficial encoding found (`nop #$ea`) adjacent to bank-management/reset routine; source generator preserves exact bytes. No candidate overlaps rejected.
- All five Practice event systems naturally visited with representative movement/swing/swim/jump/fight. Normal-mode shop prompt visited; interior not confirmed. Routes, snapshots, inputs and bounded budgets: `analysis/scenarios.json`, `analysis/round-001/`. Ending/credits unvisited. Early timeout-interrupted route prefixes are not exact full replay histories; durable snapshots plus final cycle-delta recipes are the authoritative continuation starts.
- Failed RAM patches $009F menu and $009C/$009D post-announcement did not initialize alternate events; retained as negative evidence. Never reuse unchanged as progression shortcuts. All classified observed fetch samples are from natural inputs, not those corrupted patch states.
- Concrete next tasks: full-source commentary; redirect R001-SEASON (score/result/ending transition), R001-PRG-DATA (music/metasprite/tile-like unknown intervals), R001-DISPATCH (indirect dispatch/call contracts). Do not treat this as terminal exhaustion. `analysis/leads.json` and `analysis/investigation.md` retain outcomes.
- Exact residual complement: `analysis/round-001/unknown-complement.json`. Last shop continuation added no static candidates. No whole-ROM completion/readability/compatibility claim.
- Toolkit: **no toolkit issues found**; `analysis/toolkit-issues.md`. ROM SHA-256 unchanged. Final free disk ~2.3 GiB, scratch 4 KiB; no cleanup/deletions/publishing/toolkit changes performed.
