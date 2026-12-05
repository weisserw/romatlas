# Round 1 disassembly handoff

Phase complete; whole workflow incomplete pending independent full-source commentary and final review. No further disassembly phase started.

ROM classification: 100.00% (49168 / 49168 bytes classified; 0 bytes unknown).

State/map: analysis/state.json, maps/current.json. Final frozen checkpoint maps/pass-001-reviewed.json, source generated/pass-001-reviewed, verification analysis/pass-001-reviewed-verification.json. map.validate and byte-identical ca65/ld65 rebuild passed; input hash unchanged. Counts Code25004/Data7780/Image16384; all35 regions have structural evidence and21 code regions explicit fixed PRG views. Per-bank counts in progress.md.

Evidence and independent-review priorities:

- `analysis/static-vector-graph.json`: 12027 aligned starts, references and diagnostics after sound-data barrier. Static discovery rooted at NMI=$EE3F, reset=$EDB7, IRQ=$EE8C, effective PRG[0,1,2,3]. Coherent direct paths/calls; no overlap. Sound file$75D7..$75F1 is protected because LDX#$41/BNE always jumps past it.
- `analysis/investigation.md` accepted-data paragraph: exact generic data pools, adjacent boundaries, indexed PPU/object/sound consumers, no conflicting fetch. These classify mixed non-code pools, not one recovered schema. `analysis/scratch/code.txt` and graph provide concise consumer evidence; immutable input contains bytes. Independent commentary should scrutinize them as usual.
- Final file$7481..$7484 `ConfigurePulseAndPitch`: JSR$F46A invokes independently established register writer, balanced return falls into established$F474 period setter. A preserved note index and X/Y control/sweep contract supplies static role without a natural caller. Initial caller-based reservation was narrowed and corrected under evidence-policy; see region evidence. Other statically identified orphan helper contracts recorded in investigation.md.
- `analysis/scenarios.json`: all three playable DK and four Jr stage systems visited; natural initial modes, artificial later initialized transitions with movement/jump/climb, both rescue/next-loop scenes confirmed. Exact patches/releases/budgets and reusable snapshots retained. Failed DK selector2 and premature direct rescue patches retained; do not repeat unchanged.
- `analysis/representative-coverage-audit.json`, `analysis/execution-summary.json`: seven one-frame audits,3033 unique ROM starts/5987 unique bytes; no non-code fetch conflicts. Natural/artificial distinguished. This is separate from classification and not full natural coverage.

No structural unknown complement remains. Semantics, branch/routine/RAM names and coarse data subobjects remain for full-source commentary. Do not claim final readability or whole-ROM editorial completion from this pass. No toolkit issues found; `analysis/toolkit-issues.md`. No blockers. Scratch retained (about15MiB; about29GiB free). No toolkit edits, deletion, archive or publish.
