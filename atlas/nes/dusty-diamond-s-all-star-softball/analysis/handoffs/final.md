# Final coordinator handoff (goal.md orchestration)

Date: 2026-12-08. Game: Dusty Diamond's All-Star Softball (NA), MMC1, 128 KiB PRG + 128 KiB CHR.

## Outcome
- Workflow reached its terminal handoff after 4 rounds (disassembly -> commentary -> redirect each).
  Round-4 redirect proposed 0 bytes and no ready leads; its compact rejection review
  (analysis/handoffs/round-4-redirect.md section (c)) was inspected by the coordinator against
  evidence-policy.md and found sound (decisive artifacts in analysis/redirect/r4-d9/; no corrected
  inference or discriminating test remains for any classification question).
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
  By kind (maps/current.json): Code 55,462; Data 69,980; Image (CHR) 131,072; Padding 5,630; Text 16 (header).
- Final checkpoint: pass-004 (maps/pass-004.json == maps/current.json, sha256 534c5b67...33d6;
  generated/pass-004; analysis/pass-004-verification.json ok/byte_identical).
- Final acceptance checks run by the coordinator (2026-12-08): `map validate maps/current.json` ok;
  `store validate analysis/state.json` ok; `commentary.py verify` ok/byte_identical;
  `commentary.py audit` ok, byte_identical, 1,710/1,710 regions, 2,370 units, editorial_audit true
  (commentary/audit.json, commentary/verification.json). input/game.nes sha256 unchanged.
- Readability: commentary/source/*.asm (buildable, byte-identical) and reading copy
  commentary/reading-after.asm. All routines named and commented; 0 numeric RAM operands; 0 plain @skip.
  Known residual editorial limits (documented, mechanical with stated loader/consumer): 139 `*_PtrN`
  data labels; record-level labels inside pose/sprite data; semantic limits in commentary/uncertainties.md.

## Residual open items (not classification gaps)
- Reachability-only unknowns: Seq1Handler5/7 (random selector), Seq1Handler8, FormationStep9/Handler9,
  InitScene_0F/SceneFrame_0F (no natural producer found), `*_Unref` routines, bank-5 $AE62 fragment,
  9 lone RTS bytes (L-013, Static confidence 0.6, weakest accepted code). None claimed dead.
- Semantic-only: terrain property values, player rating meanings, sound command set, AI formulas (L-005 deferred).
- Optional L-022 (artificial-run provenance upgrade + commentary notes), deferred; L-018 $9B99 quirk rejected.
- Several milestones were reached only via RAM patches (wins, ending, loss path); natural reachability
  not claimed. See analysis/scenarios.json.

## Toolkit
analysis/toolkit-issues.md: TI-001 (confirmed bug, NES emulator.input button/pressed form ignored),
TI-002 (confirmed bug, discovery budget ignored), TI-003 (missing feature, MMC1 static discovery stops at JSR),
TI-004 (suspected perf, tracing ~10x slowdown). None blocking.

## Archive readiness
archive-options.json lists additional final documents and omitted scratch copies per
/root/romatlas/scripts/archive.py. No archive, cleanup or publication was performed.

## Round handoffs
analysis/handoffs/round-{1,2,3,4}-{disassembly,commentary,redirect}.md; prior commentary preserved in
analysis/round-{1,2,3}/commentary/; redirect attempts analysis/redirect/{r1-a7,r2-b3,r3-c5,r4-d9}/.
