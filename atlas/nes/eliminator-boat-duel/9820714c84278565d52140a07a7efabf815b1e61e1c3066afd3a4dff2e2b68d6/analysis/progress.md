# Disassembly progress

## Coordinator state (goal.md orchestration)

- Round: 4 (batch-only final acceptance under explicit user exception; see "User-directed manual fallback" below)
- Current phase: FINAL HANDOFF reached 2026-12-09 (round 4 final commentary acceptance done; audit passed: ok, byte_identical, 641 regions / 860 units reviewed, editorial_audit=true; coordinator re-run confirmed). Final handoff: analysis/handoffs/final-coordinator-round-004.md. archive-options.json updated (includes fallback_record); archive NOT executed.
- Current checkpoint: **pass-004** (maps/pass-004.json == maps/current.json; generated/pass-004; analysis/pass-004-verification.json ok, byte_identical)
- Map coverage: 262160 / 262160 bytes carry a non-Unknown region kind. Evidence-backed (Observed/Static): 262158 bytes.
  User-directed Manual fallback (NOT evidence-backed): 2 bytes, phys 115156-115157 (fixed $C1C4-$C1C5).
- Prior terminal state (preserved, superseded only by the user exception): round 3 TERMINAL INCOMPLETE at pass-003
  (2 unknown bytes, L-013); analysis/handoffs/final-coordinator.md.
- Phase handoffs: analysis/handoffs/round-NNN-<phase>.md (written by each worker)

### Previous coordinator state (round 3, preserved)

- Round: 3
- Current phase: TERMINAL INCOMPLETE handoff reached 2026-12-09 (justified, after rejection review of L-013). NOT whole-ROM completion.
- Final checkpoint: pass-003; ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown) — unknown fixed $C1C4-$C1C5 (phys 115156-115157)
- Final handoff: analysis/handoffs/final-coordinator.md; archive-options.json written (documents: 9 phase handoffs + final-coordinator.md; omitted: superseded round-1/2 commentary copies under analysis/round-00N/commentary/ — tool-generated instructions and superseded progress/uncertainties, retained in workspace). Archive not executed.
- Resume rule: do not relaunch rounds on the unchanged sound L-013 review; reopen only on new evidence listed in the final handoff.
- Input checkpoint (last round): pass-003 (maps/pass-003.json)
- Phase handoffs: analysis/handoffs/round-NNN-<phase>.md (written by each worker)

## Round log

| Round | Phase | Status | In checkpoint | Out checkpoint | Classification | Leads consumed/produced | Handoff |
|---|---|---|---|---|---|---|---|
| 1 | disassembly | done | none | pass-001-final (byte-identical ok) | 100.00% rounded (262156/262160; 4 unknown) | consumed: none; produced L-001..L-007 | analysis/handoffs/round-001-disassembly.md |
| 1 | commentary | COMPLETE (readability; audit pending) | pass-001-final | commentary/source/game.asm verify byte-identical; reading copy commentary/reading-after.asm | unchanged | produced L-008..L-010 | analysis/handoffs/round-001-commentary.md |
| 1 | redirect | done, non-terminal | pass-001-final | (no map change) | unchanged | consumed L-001,L-003..L-006,L-008..L-010; produced L-011 (+TI-007); ready P-1 (L-009), P-3 (L-001+L-011), P-2 optional (L-006) | analysis/handoffs/round-001-redirect.md |
| 2 | disassembly | done | pass-001-final | pass-002 (byte-identical ok) | 100.00% rounded (262153/262160; 7 unknown) | consumed L-009 (verified), L-011 (verified), L-006 (verified), L-001 (blocked); produced none | analysis/handoffs/round-002-disassembly.md |
| 2 | commentary | COMPLETE (readability; audit pending) | pass-002 | verify byte-identical; reading copy commentary/reading-after.asm; round-1 commentary preserved at analysis/round-001/commentary/ | unchanged | none | analysis/handoffs/round-002-commentary.md |
| 2 | redirect | done, non-terminal (coordinator reopened L-001 with dead-code-residue model) | pass-002 | (no map change) | unchanged | consumed L-001 (reopened); produced P-4 (4 fragments, +5 B), L-013 ($C1C4-$C1C5, blocked) | analysis/handoffs/round-002-redirect.md |
| 3 | disassembly | done | pass-002 | pass-003 (byte-identical ok) | 100.00% rounded (262158/262160; 2 unknown: fixed $C1C4-$C1C5) | consumed P-4/L-001 (verified, 4 fragments accepted); produced none | analysis/handoffs/round-003-disassembly.md |
| 3 | commentary | COMPLETE (readability; audit pending) | pass-003 | verify byte-identical; reading copy commentary/reading-after.asm; round-2 commentary preserved at analysis/round-002/commentary/ | unchanged | none | analysis/handoffs/round-003-commentary.md |
| 3 | redirect | done, TERMINAL (rejection review accepted by coordinator) | pass-003 | (no map change) | unchanged | consumed L-013 checks (blocked); produced none | analysis/handoffs/round-003-redirect.md |
| 4 | manual fallback (user exception) | done | pass-003 | pass-004 (byte-identical ok) | 100.00% map coverage (262160/262160); evidence-backed 262158, Manual fallback 2 B | L-013 closed as user-directed fallback (not resolved) | this file, section below |
| 4 | final commentary + editorial audit | COMPLETE (audit passed) | pass-004 | verify/audit byte-identical; reading copy refreshed; round-3 commentary preserved at analysis/round-003/commentary/ | unchanged | none | analysis/handoffs/round-004-final-commentary.md |

## Worker notes (appended by phase workers below)

Workspace initialized. Baseline and classification have not run.

### Round 1 - disassembly worker (2026-12-09)

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

(Exact ratio 99.9985%; rounding to 100.00% does NOT mean completion: 4 bytes remain unknown. Status: incomplete.)

- Baseline: maps/baseline.json, generated/baseline (verified byte-identical).
- Checkpoints: pass-001 (first annotation set; data regions carried Observed provenance) and
  **pass-001-final** (current; data regions Static provenance with observed-read counts in evidence).
  Map maps/pass-001-final.json, source generated/pass-001-final, report analysis/pass-001-final-verification.json
  (ok=true, byte_identical=true). Internal store analysis/state.json; export maps/current.json (validated).
- Per bank (16 KiB PRG banks; classified / unknown bytes):
  - header: 16 / 0 (Data)
  - PRG bank 0: 16384 / 0 (Code 568 Observed + 146 Static; Data 15670)
  - PRG bank 1: 16384 / 0 (Code 696 Obs + 464 Static; Data 15224)
  - PRG bank 2: 16381 / 3 (Code 2337 Obs + 1452 Static; Data 12592)
  - PRG bank 3: 16384 / 0 (Code 641 Obs + 293 Static; Data 15450)
  - PRG bank 4: 16384 / 0 (Code 1521 Obs + 123 Static; Data 14740)
  - PRG bank 5: 16384 / 0 (Code 62 Static; Data 16322)
  - PRG bank 6: 16384 / 0 (Code 1512 Obs + 612 Static; Data 14260)
  - PRG bank 7 (fixed): 16383 / 1 (Code 8038 Obs + 1341 Static; Data 7004)
  - CHR: 131072 / 0 (Image, 32 x 4 KiB)
  - Totals: Code 19806, Data 111278 (incl. header), Image 131072, Unknown 4.
- Evidence and method: analysis/investigation.md; scenarios: analysis/scenarios.json; leads: analysis/leads.json
  (L-001..L-007); gameplay: analysis/gameplay.md; tools/traces/snapshots: analysis/round-001/.
- Toolkit findings: analysis/toolkit-issues.md (TI-001 input form no-op bug; TI-002 MMC1 discovery stops
  at JSR; TI-003 doc parameter mismatch; TI-004 tracing cost / trace.clear wipes aggregates; TI-005 note).
- Handoff: analysis/handoffs/round-001-disassembly.md

### Round 1 - commentary worker (2026-12-09)

- COMPLETE: all classified source commented/labelled in commentary/source/game.asm (built by
  commentary/tools/apply.py from notes); review.json 639 entries reviewed, 565 units; editorial audit pending.
- Verify byte_identical=true; reading copy commentary/reading-after.asm. Classification unchanged (4 unknown bytes).
- Leads produced: L-008 (cheat/debug opponent select), L-009 (data table splits), L-010 (unread data).
  Toolkit: TI-006 (missing-feature note). Handoff: analysis/handoffs/round-001-commentary.md

### Round 1 - redirect worker r001-a (2026-12-09)

- Map/ROM unchanged (pass-001-final; 4 unknown). Evidence: analysis/redirect/r001-a/. Handoff:
  analysis/handoffs/round-001-redirect.md.
- Ready for disassembly: P-1 (L-009 split $CA7D-$CBB9, byte-neutral), P-3 (L-001 + L-011: decide the 5
  unreferenced fragments; $C1C4-$C1C5/$E058 Data evidence was only dummy reads), P-2 optional provenance (L-006).
- Verified: L-003 ending, L-005 two-player, L-008 cheat; L-012 missed-code audit negative. Toolkit: TI-007 added.

### Round 2 - disassembly worker (2026-12-09)

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

(Exact 99.9973%; incomplete: 7 bytes unknown. Down from 4 unknown because L-011 removed two Data claims supported only by dummy reads.)

- Checkpoint **pass-002**: maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json (ok=true, byte_identical=true).
  Internal store analysis/state.json saved; maps/current.json exported and validated.
- Per bank (16 KiB PRG; classified / unknown): header 16/0; bank0 16384/0; bank1 16384/0; bank2 16381/3; bank3 16384/0;
  bank4 16384/0; bank5 16384/0; bank6 16384/0; bank7 16380/4; CHR 131072/0. Totals Code 19806, Data 111275, Image 131072, Unknown 7.
- Unknown: $94C3-$94C4, $9A97 (bank 2); $C1C4-$C1C5, $E058, $EC37 (fixed bank).
- Leads: L-009 verified (P-1 split), L-011 verified (Data removed), L-006 verified (provenance), L-001 blocked (P-3 code claim not accepted). None produced.
- Handoff: analysis/handoffs/round-002-disassembly.md. Toolkit: no new issues (see analysis/toolkit-issues.md, TI-001..TI-007).

### Round 2 - commentary worker (2026-12-09)

- COMPLETE (current-source readability) on pass-002. Round-1 commentary preserved at analysis/round-001/commentary/;
  fresh baseline prepared. Notes carried by bank/address; changed ranges ($CA7D-$CBB9 split, $C1C4-$C1C5/$E058 now
  unknown, 8 provenance changes) updated. Redirect findings (ending $0F, cheat L-008) folded in. review.json 641
  reviewed / 565 units; editorial audit pending.
- Verify byte_identical=true; reading copy commentary/reading-after.asm. No new leads/toolkit issues.
  Handoff: analysis/handoffs/round-002-commentary.md
- Round 2 redirect r002-a (input pass-002, map unchanged): L-001 reopened per coordinator critique; 4 fragments
  (5 B: $94C3-$94C4, $9A97, $E058, $EC37) proposed as Static code (P-4, dead-code-residue inference with referenced
  twins + base rates); $C1C4-$C1C5 stays unknown (L-013 blocked). Handoff: analysis/handoffs/round-002-redirect.md

### Round 3 - disassembly worker (2026-12-09)

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

(Exact 99.9992%; incomplete: 2 bytes unknown, $C1C4-$C1C5 phys 115156-115157, L-013 blocked.)

- Checkpoint **pass-003**: maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json (ok=true, byte_identical=true).
  analysis/state.json saved; maps/current.json exported and validated.
- P-4 (L-001) reviewed per fragment; all four accepted as Code (Static, unreferenced, reachability unknown): $94C3-$94C4, $9A97 (bank 2),
  $E058 (weakest), $EC37 (fixed). Region ids 1276-1279.
- Per bank (classified / unknown): header 16/0; bank0-6 16384/0 each; bank7 16382/2; CHR 131072/0. Totals Code 19811, Data 111275, Image 131072, Unknown 2.
- Leads: L-001 verified; L-013 not reopened (no new evidence). None produced. Toolkit: no new issues (TI-001..TI-008).
  Handoff: analysis/handoffs/round-003-disassembly.md

### Round 3 - commentary worker (2026-12-09)

- COMPLETE (current-source readability) on pass-003. Round-2 commentary preserved at analysis/round-002/commentary/; fresh
  baseline prepared; notes carried by bank/address. Four former unknowns ($94C3, $9A97, $E058, $EC37) now commented as
  unreferenced code (reachability unknown); $C1C4-$C1C5 note kept unknown (L-013). review.json 641 reviewed / 569 units
  (637 carried credit); editorial audit pending.
- Verify byte_identical=true; reading copy commentary/reading-after.asm. No new leads/toolkit issues.
  Handoff: analysis/handoffs/round-003-commentary.md

### Round 3 - redirect worker r003-a (2026-12-09)

- Input pass-003 (unchanged; research/lead records only, no server). L-013 discriminating checks (twin search, indexed/
  indirect/stream reader reach, base rate) all negative -> $C1C4-$C1C5 stays unknown (2 B). No proposals.
  Recommendation: terminal incomplete. Handoff: analysis/handoffs/round-003-redirect.md; evidence analysis/redirect/r003-a/.

### Round 4 - coordinator: user-directed manual fallback (2026-12-09)

Explicit user authorization (batch-only exception): when at most 10 physical ROM bytes remain unclassified after
the terminal incomplete handoff, mark them as generic Data with unknown meaning, Manual provenance. This is a
user-directed fallback, NOT an observed or statically proven data role; it overrides workspace rules requiring
further structural proof for these residual bytes only.

- Complement verified first from analysis/state.json (map.load + full map.get scan): exactly one unknown range,
  physical 115156 length 2 (fixed bank $C1C4-$C1C5, CPU windows [-, -, 14, 15]). 2 <= 10, exception applies.
- Prior ambiguity (L-013, preserved in analysis/handoffs/round-003-redirect.md, analysis/redirect/r003-a/):
  bytes decode as cli; rti between SetMmc1Control's rts and LoadNametable2400; no vector, pointer, indexed/indirect
  base or stream reader reaches $C1C4; no referenced cli;rti twin; code-vs-data undecided (stale unvectored IRQ
  stub vs stray bytes). Round-1 Data evidence there was only 6502 dummy reads (withdrawn in round 2, L-011).
- Action: map.annotate region id 1280, offset 115156, length 2, kind Data, provenance Manual, confidence 1.0,
  no label, evidence/comment stating the manual fallback. ROM bytes unchanged (sha256 matches workspace.json).
- map.validate ok; map.save analysis/state.json; map.export maps/current.json; `romatlas map validate` ok;
  `romatlas store validate` ok. Checkpoint pass-004: maps/pass-004.json, generated/pass-004,
  analysis/pass-004-verification.json (ok=true, byte_identical=true). Pre-fallback copies of state/current map
  kept in scratch/final-fallback/ (pass-003 remains the authoritative pre-fallback checkpoint).
- Byte totals (pass-004): Code 19811 (Observed 15438, Static 4373), Data 111277 (Static 111275, Manual 2),
  Image 131072 (Static), Unknown 0.
- Reporting: evidence-backed classification = 262158 / 262160 (99.9992%); manual user-directed fallback = 2 bytes.
  The fallback does not resolve L-013 and asserts no format, consumer or meaning.

### Round 4 - final commentary worker (2026-12-09)

COMPLETE. Round-3 commentary preserved at analysis/round-003/commentary/; fresh baseline prepared from
pass-004. $C1C4-$C1C5 source note now states generic data of unknown meaning, classified only by the
user-directed manual fallback (not evidence; L-013 open). Strict editorial pass fixed undefined names,
one wrong mechanic note, one contradictory name, stale numeric aliases and one over-certain note; added
291 continuation units for Code entries starting mid-routine. verify byte_identical=true; audit passed
(641 regions, 860 units, editorial_audit reviewed); reading copy refreshed.
Handoff: analysis/handoffs/round-004-final-commentary.md.
