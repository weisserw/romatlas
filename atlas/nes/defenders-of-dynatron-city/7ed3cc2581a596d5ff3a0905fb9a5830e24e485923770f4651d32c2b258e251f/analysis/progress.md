# Disassembly progress

Coordinator log (goal.md). Workers: one phase at a time via separate agent contexts.

## Round 1
- Phase: disassembly (started 2026-12-02). Input checkpoint: none (fresh workspace; baseline not yet run).
- Environment note: disk free ~1.8G at start (94% used) — keep scratch bounded.

### Round 1 disassembly - result (2026-12-02)
- Baseline established (maps/baseline.json, generated/baseline, verified byte-identical).
- Checkpoint: pass-001 (maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json):
  map validate ok, generate ok, verify ok=true byte_identical=true, map sha256 e8a22320...6266.
- ROM classification: 94.91% (248806 / 262160 bytes classified; 13354 bytes unknown).
- By kind: CHR Image 131072 (Static), Data 92207 (Static: header 16, vectors 6, 8 labeled jump-table halves, generic blocks),
  Code 25527 (Observed 10953, Static 14574). Per-bank table in analysis/investigation.md.
- Execution coverage (separate metric): 5058 unique observed instruction starts in PRG across 4 traced segments.
- Leads consumed: none (fresh). Produced: L-001..L-007 (analysis/leads.json).
- Scenarios: boot/title, hero select, newspaper, chapter 1 card, chapter 1 streets to Mega Mall, pause menu, hero switch
  (analysis/scenarios.json). Later chapters/ending not reached (L-005).
- Toolkit: 2 findings (TK-001 confirmed bug: NES emulator.input ignores button/pressed; TK-002 missing feature:
  NES discovery stops at JSR/indexed stores, `budget` key ignored) - analysis/toolkit-issues.md. Not blocking.
- Outcome: incomplete; pass ended because easy gains ended (last traced segment added no bytes; chapter-1 progress blocked).
- Handoff: analysis/handoffs/round1-disassembly.md
- Coordinator: percentage 94.91% reported to user. Next phase: round 1 commentary (input checkpoint pass-001).

### Round 1 commentary - result (2026-12-02)
- Prepared commentary/ from pass-001; all classified source commented (513 code regions, 441 data
  blocks, all unknown blocks noted); review.json entries reviewed, editorial audit pending.
- Verify: ok=true byte_identical=true (commentary/verification.json, game.asm sha256 96a21813...b296);
  reading copy commentary/reading-after.asm refreshed.
- Redirect questions: 9 (handoff). Toolkit: TK-003 (missing feature) added.
- Handoff: analysis/handoffs/round1-commentary.md
- Coordinator: commentary gate accepted (complete, verified). Next phase: round 1 redirect.

### Round 1 redirect - result (2026-12-02)
- Attempt dir analysis/redirect/r1-redirect-a; input checkpoint pass-001 (map, ROM, source unchanged).
- Progression RAM contract found (CurrentLevel $80, story page $07F6, StageValueA/B $F4/$F5); 11 traced
  artificial scenarios reached city map, interiors, sewer/factory platform levels, blimp message and split
  scene, ending credits, hero select; later streets visited untraced (scenarios.json S9-S17).
- 2457 unknown bytes executed (+20 B of a Data region executed: phase-1 misclassification at bank 8/9 seam).
- Leads produced: L-008..L-016 (ready); updated L-001 (superseded), L-002, L-003, L-005 (verified-partial).
  Ready-lead ranges cover 5542 unknown bytes.
- Handoff: analysis/handoffs/round1-redirect.md. Next: disassembly pass consuming L-008..L-016.
- Coordinator: redirect produced ready leads L-008..L-016 (handoff analysis/handoffs/round1-redirect.md). Repeat cycle justified.

## Round 2
- Phase: disassembly (input checkpoint pass-001; consume L-008..L-016).

### Round 2 disassembly - result (2026-12-02)
- Input pass-001; checkpoint pass-002 (maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json):
  map validate ok, generate ok, verify ok=true byte_identical=true, map sha256 fa857cc2...fb66.
- ROM classification: 99.37% (260508 / 262160 bytes classified; 1652 bytes unknown).
- By kind: Image 131072, Data 97732, Code 31704 (Observed 13428, Static 18276). Per-bank table in analysis/investigation.md.
- Leads: L-008..L-016 verified; L-002 superseded; L-003/L-007 verified-partial; new L-017, L-018.
- L-009: instruction split across banks 8/9 represented in one Code region; generator byte-identical; no toolkit issue.
- Scenarios S18-S24 traced (0 new executed bytes). Toolkit: no new issues (TK-001..TK-003; analysis/toolkit-issues.md).
- Outcome: incomplete (1652 unknown). Pass ended: leads consumed, gameplay and static tests at fixed point.
- Handoff: analysis/handoffs/round2-disassembly.md
- Coordinator: percentage 99.37% reported to user. Note for redirect: ~2.1 KB 'no-execution/no-reference leftover' data calls (conf 0.7-0.85) must be reviewed under evidence-policy (lack of execution alone does not prove data). Next: round 2 commentary (input pass-002).

### Round 2 commentary - result (2026-12-02)
- Input checkpoint pass-002 (map changed vs pass-001): previous commentary preserved under
  analysis/round-1/commentary/; commentary/ re-prepared from pass-002 and round-1 annotations carried.
- Complete for all classified source: 2078 code labels (0 address-only), 385 block comments, 243 symbols,
  380 review units; 1069 review entries carry round-1 credit, 498 reviewed this round; editorial audit pending.
- Verification: commentary.py verify ok=true byte_identical=true (game.asm sha256 b5193081...8a38);
  reading copy commentary/reading-after.asm refreshed.
- Redirect questions: 5 (incl. bank 9 $A09B-$A09E = MapLevelList entries 16-19). Toolkit: no new issues.
- Handoff: analysis/handoffs/round2-commentary.md
- Coordinator: round 2 commentary accepted (complete, verified). Next: round 2 redirect (review low-confidence leftover-data calls; L-017/L-018; remaining 1652 unknown; blimp/boss/ending milestones).

### Round 2 redirect - result (2026-12-02)
- Attempt analysis/redirect/r2-redirect-a (input checkpoint pass-002; map/ROM/source/toolkit unchanged).
- Audit of round-2 generic-data calls (audit.py, evidence/audit-generic.json; tests independent of execution/
  references, calibrated on Observed code): island2 2703 B and zone/leftover 2065 B confirmed non-code (positive
  pattern or decode-negative or manual record continuity; no counterexample); dref2 511 B: one counterexample,
  bank 8 $9C54-$9C71 (30 B) is code -> L-019.
- Exact unknown complement dispositioned (unknown-dispositions.json): L-017 435 B code (strict check), L-020 12 B,
  L-021 24 B, L-022 23 B (observed), L-023 1158 B data candidates. L-018 superseded.
- Gameplay S25-S27: level $12 scripted sequence to LEVEL CLEAR, blimp split scene rebuilt, interior $15 boss
  spawn; level change via CurrentLevel write during play. 23 unknown bytes executed (L-022).
- Ready: L-017, L-019, L-020, L-021, L-022, L-023. Handoff: analysis/handoffs/round2-redirect.md.
- Coordinator: round 2 redirect -> ready leads L-017, L-019..L-023 (handoff analysis/handoffs/round2-redirect.md); leftover-data audit upheld except L-019. Cycle repeats.

## Round 3
- Phase: disassembly (input checkpoint pass-002; consume L-017, L-019..L-023).

### Round 3 disassembly - result (2026-12-02)
- Input pass-002; checkpoint pass-003 (maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json):
  map validate ok, generate ok, verify ok=true byte_identical=true, map sha256 e2cdf2a3...9d57.
- ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).
- By kind: Image 131072, Data 98869, Code 32209 (Observed 14363, Static 17846). Per-bank table in analysis/investigation.md.
- Leads: L-019, L-020, L-021, L-022 verified; L-017 (428/435 B) and L-023 (1155/1158 B) verified-partial; L-004/L-006 superseded.
- Residual 10 B in 7 runs (b12 $98FC; b13 $B81E-$B81F; b14 $C8D1, $CA64, $D042; b15 $E764-$E765, $E7F9-$E7FA): 1-2 byte
  tails whose code-vs-data role stays materially ambiguous (no reference/consumer/execution).
- No new gameplay (no entry to residual tails; S1-S27 executed none). Toolkit: no new issues (analysis/toolkit-issues.md).
- Outcome: incomplete (10 unknown). Handoff: analysis/handoffs/round3-disassembly.md
- Coordinator: percentage 100.00% (262150/262160; 10 unknown, 99.996%) reported to user. Next: round 3 commentary (input pass-003).

### Round 3 commentary - result (2026-12-02)
- Input checkpoint pass-003 (map changed vs pass-002): round-2 commentary preserved under
  analysis/round-2/commentary/; commentary/ re-prepared from pass-003 and round-2 annotations carried.
- Complete for all classified source: 2131 code labels (0 address-only), 412 block comments, 243 symbols,
  406 review units; 1436 entries carry round-2 credit, 137 reviewed this round; 10 unknown bytes noted;
  editorial audit pending.
- Verification: commentary.py verify ok=true byte_identical=true (game.asm sha256 01bbdee4...d216);
  reading copy commentary/reading-after.asm refreshed.  Toolkit: no new issues.
- Handoff: analysis/handoffs/round3-commentary.md
- Coordinator: round 3 commentary accepted (complete, verified). Next: round 3 redirect (10 residual bytes; blimp/boss/ending milestones).

## Round 3 redirect (analysis/redirect/r3-redirect-a/)
- Input pass-003 (10 unknown bytes / 7 runs). Ready: L-024 ($C8D1 = table $C8C0 entry $11 via constant-index path
  $C8AA, 1 B), L-025 ($E764-$E765 record-2 tail parallel to Data $E5F2-$E665, 2 B). Blocked with rejection review:
  L-026 (7 B: $98FC, $B81E-$B81F, $CA64, $D042, $E7F9-$E7FA). No gameplay run (status recorded). Handoff
  analysis/handoffs/round3-redirect.md.
- Coordinator: inspected round-3 rejection review (handoffs/round3-redirect.md, L-026) against evidence-policy.md lines 77-78 and 96-115: sound. Each residual is an isolated unreferenced RTS/stub; the cited $AC7E precedent is the RTS that ends a multi-instruction caller-less routine (L-017), which is a different, structured case and not an inconsistency. Accept L-026 as blocked pending new evidence.

## Round 4
- Phase: disassembly (input pass-003; consume L-024, L-025).

### Round 4 disassembly - result (2026-12-02)
- Input pass-003; checkpoint pass-004 (maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json):
  map validate ok, generate ok, verify ok=true byte_identical=true, map sha256 ac3a71b1...d036ea.
- ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).
- By kind: Image 131072, Data 98872, Code 32209. Per-bank unknown: b12 1, b13 2, b14 2, b15 2, all others 0
  (table in analysis/investigation.md).
- Leads: L-024 verified (table $C8C0-$C8D1, 18 entries, +1 B); L-025 verified (generic data $E754-$E765, +2 B);
  L-026 left blocked (accepted rejection review, not reattempted).
- Residual 7 B in 5 runs (b12 $98FC; b13 $B81E-$B81F; b14 $CA64, $D042; b15 $E7F9-$E7FA): unreferenced RTS/stub
  tails, code vs data materially ambiguous.
- No gameplay run (R4-gameplay-status). Toolkit unchanged; no new toolkit issues (analysis/toolkit-issues.md, TK-001 standing).
- Outcome: incomplete (7 unknown). Handoff: analysis/handoffs/round4-disassembly.md
- Coordinator: percentage 100.00% (262153/262160; 7 unknown, L-026) reported to user. Next: round 4 commentary (input pass-004).

### Round 4 commentary - result (2026-12-02)
- Input checkpoint pass-004 (map changed vs pass-003): round-3 commentary preserved under
  analysis/round-3/commentary/; commentary/ re-prepared from pass-004 and round-3 annotations carried.
- Complete for all classified source: 1567 entries carry round-3 credit, 4 reviewed this round
  (BonusMessageTable 18 entries + PickBonusMessage head; bank-15 record $E6F2-$E765); stale $C8D1/$E764
  unknown notes removed; 7 unknown bytes noted; editorial audit pending.
- Verification: commentary.py verify ok=true byte_identical=true (game.asm sha256 982ddf67...e3b6);
  reading copy commentary/reading-after.asm refreshed.  Toolkit: no new issues.
- Handoff: analysis/handoffs/round4-commentary.md
- Coordinator: round 4 commentary accepted (complete, verified, game.asm 982ddf67...e3b6). Next: round 4 redirect (terminal check; reuse L-026 review unless premises changed).

### Round 4 redirect - result (2026-12-02)
- Input/final checkpoint pass-004 (262153/262160; 7 unknown, L-026). Attempt analysis/redirect/r4-redirect-a/.
- Terminal: no ready leads. Round-3 L-026 rejection review reused; premises re-checked (pass-004 L-024/L-025 not
  adjacent to residuals; residual complement re-verified, evidence/residual-complement.txt). No new reference scans.
- Gameplay shortcut: blimp destroyed via ObjVelA[4] $0324:=$20 in the blimp scene, player touch -> page $87 ->
  "CHAPTER TWO MALL OF TERROR" -> chapter-2 street $02 (scenarios S28/S29). Trace: 0 unknown bytes executed,
  0 Data-region instruction starts. Boss defeat / natural ending not reached (deferred).
- Map/state/commentary/ROM/toolkit unchanged. Handoff: analysis/handoffs/round4-redirect.md
- Coordinator: round 4 redirect TERMINAL (no ready leads; L-026 review reused, premises rechecked; S28/S29 blimp
  destruction -> chapter 2 with 0 unknown/Data execution). Terminal review inspected and accepted.

## Terminal handoff (2026-12-02)
- Justified terminal INCOMPLETE: 262153/262160 classified (100.00% rounded; 7 unknown, L-026). Not ROM completion.
- Final checkpoint pass-004 (byte-identical); commentary complete for pass-004 and verified; editorial audit pending
  for final acceptance/archive.
- Final handoff: analysis/handoffs/final-coordinator.md. archive-options.json written (19 documents selected,
  9 duplicate toolkit-instruction copies omitted; all analysis/commentary Markdown accounted for). Archive not run.

## Final acceptance — user-authorized residual fallback (2026-12-02)
- Explicit user authorization (batch-only exception): if at most 10 physical bytes remain unknown, mark them as
  generic Data with UNKNOWN MEANING, Manual provenance. This is a user-directed fallback, NOT observed or statically
  proven data; it does not reopen redirect research. Listed ranges (physical): 104716+1, 112686+2, 117364+1,
  118866+1, 124937+2 (= L-026; 7 bytes). Prior ambiguity (L-026 rejection review, round3/round4 redirect handoffs)
  remains the evidence record; the classification is not evidence-backed.
- Phase F1 (fallback annotation + checkpoint pass-005): started, separate worker.
- Phase F1 result: complement verified exactly 7 B in the 5 listed ranges; annotated Data/Manual (ids 3454-3458),
  map.validate ok, state saved, exported. Checkpoint pass-005 (maps/pass-005.json sha256 253b9938...5f2f,
  generated/pass-005, analysis/pass-005-verification.json ok=true byte_identical=true). Counts: Code 32209,
  Data 98879 (7 Manual fallback), Image 131072; unknown 0. Evidence-backed 262153; user-directed fallback 7.
  L-026 -> resolved-by-user-fallback (history preserved). TK-004 (protocol.md vs NES annotate params) recorded.
  Handoff analysis/handoffs/final-fallback.md.
- Phase F2 (commentary re-prepare from pass-005, full readability, final review + strict editorial audit): started.
- Phase F2 result: round-4 commentary preserved at analysis/round-4/commentary/; commentary re-prepared from pass-005
  with carry-over (1517 entries kept credit, 54 re-reviewed incl. 5 fallback entries); final editorial review recorded
  (commentary/editorial-audit.md); strict audit PASSED (ok, byte_identical, 1571 regions, 840 units, editorial_audit=true);
  coordinator re-ran verify: ok=true byte_identical=true, game.asm sha256 bdf6757d...6a23. Handoff analysis/handoffs/final-commentary.md.
- Final state: 262153 B evidence-backed + 7 B user-directed Manual fallback (generic Data, meaning unknown) = 262160; 0 unknown.
  Not claimed as fully evidence-backed ROM completion. Final handoff: analysis/handoffs/final-coordinator.md (final acceptance
  update section). archive-options.json updated (final_fallback record; round-4 docs selected/omitted). Archive not run.
