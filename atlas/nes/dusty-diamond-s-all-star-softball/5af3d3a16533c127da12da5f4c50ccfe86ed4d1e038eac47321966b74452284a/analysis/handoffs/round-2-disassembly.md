# Round 2 disassembly handoff (pass-002)

- Scope: independent review and application of redirect leads L-007..L-014
  (analysis/redirect/r1-a7/proposal.json) on state restored from pass-001; one artificial
  gameplay experiment (E-HR home run) for bank-13 sequence-1 execution evidence.
- Checkpoint: pass-002 -> maps/pass-002.json (sha256 1ea23a1406299c81...aaf5 = maps/current.json),
  generated/pass-002. Verification analysis/pass-002-verification.json: ok=true,
  byte_identical=true. map.validate ok; analysis/state.json saved. Server stopped. ROM unchanged.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Composition: Code 55,401 (Observed 37,378 / Static 18,023), Data 70,041, Padding 5,630,
  Text 16, Image 131,072; 1,700 regions. Per-bank table: analysis/progress.md, analysis/pass-002/stats.txt.

## Lead outcomes (all verified and applied; details analysis/investigation.md "Round 2")
| Lead | Result |
|---|---|
| L-007 | 265 code + 5 data; $D91B/$D93B Observed (natural), $D86A split Observed/Static, $DAD0/$DAD1 Static |
| L-008 | 309 Static code (fixed bank, no caller, reachability unknown) |
| L-009 | 1,060 code + 201 data + 0x1BEC8+14 Data->Code; handler 0/9 + helpers Observed (artificial E-HR) |
| L-010 | 196 Static code + 349 data |
| L-011 | 630 code + 108 data + 0x3F76+7 correction; reopened $9B2F/$9B95 accepted (beq $9B99->$9B2E anomaly emitted byte-identically) |
| L-012 | 617 data |
| L-013 | 9 trailing RTS bytes accepted as Static code, confidence 0.6 (combined constraints; revisit if a reader appears) |
| L-014 | 98 B Data->Code far-call trampolines (targets re-resolved via $8059 jump tables) |

- Review checks: independent decode (official, exact end, terminal, targets on instruction
  starts), no control flow into Data anywhere except the known anomaly, trampoline-shape rescan
  of all Data (no more instances). Tools: analysis/pass-002/{review,rts_idiom,apply_r1a7,upgrade_obs,e_hr,stats}.py.
- E-HR (artificial): snapshot game1_start, Random(1) batting, patch $DC=1 per frame in flight ->
  home run -> FieldSequence 1; 1,745 B Static->Observed (coverage context artificial=true).
  Recorded in analysis/scenarios.json (home_run_sequence1, visited artificial).

## Residual unknown ranges
None (0 bytes).

## Unresolved questions (non-blocking)
- Natural reachability: home run never produced naturally; Seq1 handlers 1-8, FormationStep9/
  Handler9, scene $0F ($DAD0/$DAD1), L-008 fixed routines and L-011/L-010 "_Unref" routines have
  no known caller (Static, reachability unknown - not claimed dead).
- L-013 lone RTS bytes rest on idiom evidence (confidence 0.6).
- L-005 semantic review of generic data; L-006 optional milestones (loss path, passwords, games 3-5).
- Commentary must cover ~2.5 KB new code/data and the region splits from provenance upgrades;
  editorial backlog (generic branch labels, numeric RAM) remains before final acceptance.

## Toolkit issues
No new issues this pass. Existing (analysis/toolkit-issues.md): TI-001, TI-002 confirmed bugs;
TI-003 missing feature; TI-004 suspected performance issue. None blocking.
