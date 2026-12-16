# Round 1 disassembly handoff

- Scope: one disassembly pass from a fresh workspace (baseline created). Game: Die Hard (NES, MMC1, 128K PRG/128K CHR).
- Checkpoint: pass-002 — maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json (ok, byte_identical). Earlier pass-001 (83.00%) also verified.
- ROM classification: 99.76% (261527 / 262160 bytes classified; 633 bytes unknown).
- Per-bank counts: analysis/progress.md table.
- Findings: MMC1 mode 3, fixed 16K bank 7; bank switch $C469/$C495 (A=16K bank); main state jump table $C05D indexed by $049A; script/bytecode interpreters at $E4DD/$E771/$EB8A with 20-op tables; level bank var $0490, level index $0497 -> bank5 pointer table $AB9B -> jmp ($049C). Banks 0-1 are level data; bank 4 contains ASCII text near $AFF4.
- Method/evidence: analysis/investigation.md; scripts + plan/datagaps/coverage in analysis/evidence/round1/.
- Leads consumed: none (fresh). Leads produced: L1-001..L1-006 in analysis/leads.json.
- Unresolved: 633 residue bytes (code-like spans in bank 2 start, $EF32 routine, short slivers); generic data pieces are heuristic (conf 0.8) and should be challenged; RAM contract for progression.
- Deferred: later floors/ending gameplay; commentary/labels (only structural labels added); Text-kind refinement.
- Toolkit: analysis/toolkit-issues.md (TK-001..TK-004, no blockers).
- Resume notes: scratch/tools daemon.py/rpc.py relay serve over /tmp/ra8afa.sock; snapshot of first-floor start: analysis/evidence/round1/snap_play0.json (same-build format).
