# Disassembly progress

Coordinator log (goal.md). Workers append phase results below; coordinator keeps summaries only.

## Coordinator state
- Round: 2 + final acceptance (batch fallback)
- Current phase: FINAL ACCEPTANCE DONE (user-authorized manual fallback at pass-004; commentary reconciled,
  final review + strict editorial audit PASSED; archive-options.json ready; no archive executed)
- Latest checkpoint: pass-004 (maps/pass-004.json = maps/current.json = analysis/state.json, sha256 f44500c7...7113;
  analysis/pass-004-verification.json ok, byte_identical). ROM 0 unknown bytes: 262159 B evidence-backed
  (Observed/Static) + 1 B USER-DIRECTED MANUAL FALLBACK (phys 0x14254, see below). Not 'all evidence-backed'.
- Earlier (superseded) state, kept for history:
- Final checkpoint: pass-003 (maps/pass-003.json = maps/current.json = analysis/state.json; analysis/pass-003-verification.json ok, byte_identical)
- ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown) -- residual bank 5 phys 0x14254 ($8244), lead L-013 blocked
- Commentary: round 2 FINISHED on pass-003, commentary/verification.json byte_identical true, reading copy commentary/reading-after.asm; editorial audit pending (final acceptance)
- Handoff location: analysis/handoffs/round-<N>-<phase>.md; archive options: archive-options.json (no archive executed)

## Round history
- Round 1 / disassembly (2026-12-14): finished. Checkpoint pass-002 (maps/pass-002.json =
  maps/current.json, generated/pass-002, analysis/pass-002-verification.json: ok, byte_identical).
  ROM classification: 99.54% (260954 / 262160 bytes classified; 1206 bytes unknown).
  Per 16K PRG bank unknown: b0 0, b1 0, b2 0, b3 307, b4 313, b5 1, b6 517, b7 68; header and
  CHR fully classified. Code 22732 B (8520 Observed / 14212 Static), Data 104436, Padding 2714,
  Image 131072. Evidence: static recursive descent (tools/sdis.py) + traced windows
  (traces/contexts-A1..A3.json, analysis/scenarios.json); gap rule in analysis/investigation.md.
  Leads produced L-001..L-007. Toolkit: TK-001 bug, TK-002/TK-003 missing features
  (analysis/toolkit-issues.md). Handoff: analysis/handoffs/round-1-disassembly.md.
- Round 1 / commentary (2026-12-14): FINISHED. Input pass-002 (unchanged); all classified source
  commented (0 fallback labels, 200 routines, 231 RAM symbols, 674/674 review rows); commentary.py
  verify byte_identical true; reading copy commentary/reading-after.asm. Leads L-008..L-011.
  Handoff: analysis/handoffs/round-1-commentary.md.
- Round 1 / redirect (2026-12-14): FINISHED. Input pass-002; attempt analysis/redirect/r1-a1/. sdis.py treated
  bank-preserving $D1C3/$C18A as bank changers -> 6 bank-6 code continuations (464 B, also fetched in artificial
  spawns); bank-4 unreferenced routine (264 B); sound stream walk covers bank-3 pieces (307 B); consumer extents for
  the remaining data pieces. Ready: L-001..L-005, L-008..L-010, L-012 (1,205 B); $8244 (1 B) deferred. Bosses 1-5
  visited (artificial). Next: disassembly cycle. Handoff: analysis/handoffs/round-1-redirect.md.
- Round 1 / redirect: FINISHED (coordinator check); ready leads cover 1205/1206 unknown bytes; handoff analysis/handoffs/round-1-redirect.md.
- Round 2 / disassembly (2026-12-14): finished (incomplete: 1 byte unknown). Checkpoint pass-003 (maps/pass-003.json =
  maps/current.json = analysis/state.json, generated/pass-003, analysis/pass-003-verification.json: ok, byte_identical;
  re-checked with map validate + verify). Leads L-001..L-005, L-008..L-010, L-012 applied and verified (1,205 B).
  ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).
  Per 16K PRG bank unknown: b0 0, b1 0, b2 0, b3 0, b4 0, b5 1 (0x14254, $8244), b6 0, b7 0; header and CHR 0.
  Code 23482 B (8520 Observed / 14962 Static), Data 104891, Padding 2714, Image 131072.
  Gameplay: building maze 0 (3D hallway) entered artificially via UseKey (analysis/captures/round2/). Toolkit: no new
  toolkit issues (TK-001..TK-003 unchanged, analysis/toolkit-issues.md). Handoff: analysis/handoffs/round-2-disassembly.md.
- Round 2 / commentary (2026-12-15): FINISHED. Input pass-003 (changed vs round-1 baseline: round-1 commentary preserved
  at analysis/round-1/commentary/, fresh prepare, notes carried by address). All new code named/commented
  (Boss1UnusedPartAndDrop/$9272, six bank-6 continuations + MoveObjDirNoClip1/2, ReadJoypadsOnce, DelayLoopY); 44 stale
  unknown notes rewritten; $8244 honest unknown note; Obj0B_DiagonalBouncer -> Obj0B_WallBouncer (directions are straight).
  0 fallback labels, 206 routines, 0 numeric RAM/ROM operands, review.json 607/607 reviewed (1,288 units).
  commentary.py verify byte_identical true; reading copy commentary/reading-after.asm. No new leads.
  Handoff: analysis/handoffs/round-2-commentary.md.
- Round 2 / redirect (2026-12-15): INCOMPLETE (terminal). Input pass-003, attempt analysis/redirect/r2-a1/. No ready
  leads; L-013 (bank 5 0x14254 $8244, 1 B) blocked after rejection review (no reference/consumer in any static form,
  no idiom precedent for either role); L-005/L-006 updated. Building mazes 1-5 visited artificially (all fetches in
  Code). ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown). No map/source/ROM change.
  Note: a broad pkill of 'run.py serve' may have stopped another workspace's server processes (restarted by owner).
  Handoff: analysis/handoffs/round-2-redirect.md.
- Coordinator (2026-12-15): reviewed round-2 redirect rejection review (analysis/handoffs/round-2-redirect.md,
  analysis/redirect/r2-a1/). Premise sound and consistent with evidence-policy.md ("an unreferenced return opcode ...
  still lacks sufficient structure on its own"); counterexample scope covers whole PRG references/pointer forms and
  inter-routine census; no corrected inference or discriminating test identified. Accepted terminal incomplete; no
  further cycle. Reopen L-013 only with a reference/consumer for $8244 or explicit standards reassessment.
  archive-options.json written (documents/omitted_documents/game). Workflow termination is not ROM completion.

## Final acceptance: user-directed manual fallback (2026-12-15)
- Explicit user authorization (batch-only exception): when <=10 physical ROM bytes remain unclassified after
  the terminal incomplete handoff, mark them as generic Data with UNKNOWN MEANING, Manual provenance. This is a
  user-directed fallback, NOT an observed or statically proven data role; it overrides the workspace rule
  requiring further structural proof for these residual bytes only.
- Complement verified first (analysis/state.json == maps/current.json == maps/pass-003.json; gap scan and
  analysis.unknown): exactly 1 byte, physical [{offset 82516 (0x14254), length 1}] = bank 5 CPU $8244,
  PRG context [10,11,14,15]. Within the <=10 limit.
- Prior ambiguity preserved (lead L-013, analysis/handoffs/round-2-redirect.md, analysis/redirect/r2-a1/):
  the byte decodes as an RTS opcode flush between `jmp BuildingMaze_InputLoop` ($8241-$8243) and code at
  $8245; no reference, consumer or fetch found; code-vs-data materially ambiguous (Code-as-dead-RTS and
  orphan-data both unsupported). The fallback does not resolve this; the byte may well be an unreachable RTS.
- Applied via map.annotate (id 607, kind Data, provenance Manual, confidence 1, label
  b5_ManualFallbackByte_8244, evidence text states the user-directed fallback); map.validate ok; map.save
  analysis/state.json; map.export maps/current.json; `run.py checkpoint pass-004` -> ok, byte_identical
  (analysis/pass-004-verification.json). ROM bytes unchanged (sha256 3827dc6d...0260).
- Classification report: 262,160 / 262,160 bytes have a region (100.00%), of which 262,159 are
  evidence-backed and 1 is the manual fallback. No research was resumed for this byte (user instruction).
- Final commentary phase (separate worker, 2026-12-15): round-2 commentary preserved at
  analysis/round-2/commentary/ (diff-identical); fresh commentary.py prepare on pass-004; notes carried by
  physical range; $8244 note/review/uncertainty rewritten as manual fallback. Final review fixes: named
  constants for known numeric roles, palette name contradictions, stale header, 195 address-only references,
  453 bank-3 units lacking summaries. review.json 607/607 rows, 1,594/1,594 units reviewed.
  Handoff analysis/handoffs/final-commentary-audit.md; commentary/editorial-audit.md.
- Coordinator re-check: `commentary.py audit` ok (byte_identical true, editorial_audit true, audit.json);
  `romatlas store validate` and `map validate` ok; input/game.nes sha256 unchanged.
- Retained final record: analysis/final-conclusions.md (selected in archive-options.json, which also
  carries a manual_fallback object). Toolkit: no new issues (TK-001..TK-003 unchanged).
- Result: map 100% covered (0 unknown); evidence-backed 262,159 / 262,160 (99.9996%); 1 byte manual
  fallback. This is not a claim that every byte has evidence-backed classification.
