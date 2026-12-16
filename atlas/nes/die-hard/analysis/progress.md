# Disassembly progress

## Coordinator log (goal.md orchestration)

- 2026-12-06: Coordinator started. Round 1, phase: disassembly (prompts/disassembly.txt) — launched as separate worker agent.

## Round 1 disassembly pass (2026-12-06)

- Baseline: maps/baseline.json, generated/baseline, analysis/baseline-verification.json (byte_identical true).
- Checkpoints: pass-001 (83.00%, verified byte-identical) and pass-002 (current; maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json, byte_identical true, map sha256 017176ea...ca3).
- Internal store analysis/state.json saved; maps/current.json exported and validated.

ROM classification: 99.76% (261527 / 262160 bytes classified; 633 bytes unknown).

Per bank (code / data / unknown bytes):
| Range | Code | Data | Unknown |
|---|---|---|---|
| iNES header | 0 | 16 | 0 |
| PRG 16K bank 0 | 9 | 16375 | 0 |
| PRG 16K bank 1 | 9 | 16375 | 0 |
| PRG 16K bank 2 | 10560 | 5513 | 311 |
| PRG 16K bank 3 | 6490 | 9873 | 21 |
| PRG 16K bank 4 | 4173 | 12148 | 63 |
| PRG 16K bank 5 | 12153 | 4212 | 19 |
| PRG 16K bank 6 | 6298 | 10042 | 44 |
| PRG 16K bank 7 (fixed) | 15116 | 1093 | 175 |
| CHR ROM | 0 | 131072 | 0 |

Code provenance: Observed 16,743 bytes; Static 38,065 bytes (incl. 72 stub bytes). Execution coverage (separate metric): 7,832 unique instruction starts observed.
Data confidence: banks 0-1 0.9; gap pieces 0.8 (heuristic, lead L1-004); jump tables 1.0 except $80F6 0.8.
Scenarios: startup/attract/title/intro, first-floor play, death/game over (analysis/scenarios.json). Later floors/ending deferred (L1-006).
Status: INCOMPLETE — 633 unknown bytes; heuristic data pieces need review; commentary not done.
Toolkit: 4 findings (1 suspected bug, 3 missing features), no blockers — see analysis/toolkit-issues.md.
Details: analysis/investigation.md, analysis/handoffs/round1-disassembly.md.
- Round 1 disassembly DONE: checkpoint pass-002 (verified byte-identical). ROM classification: 99.76% (261527 / 262160 bytes classified; 633 bytes unknown). Leads produced L1-001..L1-006. Handoff: analysis/handoffs/round1-disassembly.md. Coordinator printed % to user.
- Round 1, phase: commentary (prompts/commentary.txt) — launched as separate worker.
- Round 1 commentary: INCOMPLETE (2026-12-06). commentary/ prepared from pass-002; source
  regenerated via commentary/annotation/annotate.py; verify ok, byte_identical true
  (game.asm sha256 8f309b56...); reading copy refreshed. All 748 routine entries have
  headers; fixed bank reviewed (268 units); banks 2-6 first-pass only (480 units pending).
  Backlog + leads L1-007..L1-009: analysis/handoffs/round1-commentary.md. Toolkit TK-005 added.
- Round 1 commentary part 1: gate INCOMPLETE (bank 7 fully reviewed; banks 2-6 first-pass, data formats pending). Handoff analysis/handoffs/round1-commentary.md. Resuming same phase (commentary part 2) per gate.
- Round 1 commentary part 2: COMPLETE (2026-12-06) for current-source readability. Banks 2-6
  bodies reviewed (descriptive labels, ~700 branch notes, flow summaries), no raw RAM operand
  left, SFX_/MUS_/MS_ constants, descriptive data labels with format notes; review.json
  1055/1055 rows and 796 units reviewed (editorial_audit pending for final cleanup).
  verify ok, byte_identical true (game.asm sha256 b014280a...); reading copy refreshed.
  Handoff: analysis/handoffs/round1-commentary.md (part 2). Open meanings:
  commentary/uncertainties.md. Classification unchanged (99.76%, 633 unknown bytes).
- Round 1 commentary part 2: gate COMPLETE (all 796 units reviewed; fresh byte-identical verify; reading copy refreshed). editorial_audit deferred to final acceptance.
- Round 1, phase: redirect (prompts/redirect.txt) — launched as separate worker.
- Round 1 redirect (attempt r1-a1, 2026-12-06): READY LEADS. Input checkpoint pass-002 (633 unknown).
  All 633 unknown bytes have evidence-linked proposals (analysis/redirect/r1-a1/unknown-ledger.json:
  427 data, 206 code); L1-004 audit found 17 bytes of bank-6 code inside heuristic data ($845B, $879B);
  IRQ RTI split (L1-007). Ready: L1-001, L1-002, L1-003, L1-004, L1-007, L1-009 (optional), R1-010
  (commentary). Gameplay: real-game input form fixed (TK-006; round-1 play0 was the attract demo);
  floors 4/31/33/34/35, roof finale, blasts, cut-scene, four endings and game over visited via RAM
  patches (scenarios.json). Map/state/ROM unchanged. Handoff: analysis/handoffs/round1-redirect.md.
- Round 1 redirect DONE (attempt analysis/redirect/r1-a1/): ready leads L1-001, L1-002, L1-003, L1-004 (17 B sound code bank 6), L1-007, L1-009 (optional), R1-010 (commentary). Gameplay: floors 4/31/33-35, roof, endings, Hans game-over reached via RAM patches; TK-006 input form. Handoff analysis/handoffs/round1-redirect.md. New cycle warranted.
- Round 2, phase: disassembly — launched as separate worker.
- Round 2 disassembly (2026-12-06): checkpoint pass-003 (maps/pass-003.json, generated/pass-003,
  analysis/pass-003-verification.json: ok, byte_identical true, map sha256 b9306eca...9731). Applied
  L1-001 (123 B code), L1-002 (302 B data), L1-003 (125 B data + 82 B code), L1-004 (17 B data->code),
  L1-007 (1 B IRQ rti); rejected $C7D0 lone rts (kept unknown); L1-009 deferred. Floor 30 reached
  artificially (card + map render, death on arrival). Status: INCOMPLETE (1 unknown byte).

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Per bank (code / data / unknown): header 0/16/0; b0 9/16375/0; b1 9/16375/0; b2 10569/5815/0;
b3 6511/9873/0; b4 4173/12211/0; b5 12172/4212/0; b6 6318/10066/0; b7 15270/1113/1; CHR 0/131072/0.
Toolkit: TK-007 added (7 findings, no blockers) - analysis/toolkit-issues.md.
Handoff: analysis/handoffs/round2-disassembly.md; details analysis/investigation.md.
- Round 2 disassembly DONE: checkpoint pass-003 verified byte-identical. ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown) — unknown = file 0x1C7E0 ($C7D0 lone rts). Leads L1-001/002/003(part)/004/007 accepted; $C7D0 rejected/kept unknown; L1-009 deferred. Floor 30 reached by patch. Handoff analysis/handoffs/round2-disassembly.md. Coordinator printed % to user.
- Round 2, phase: commentary — launched as separate worker.
- Round 2 commentary (2026-12-06): gate COMPLETE on pass-003. Prior commentary preserved at
  analysis/round-1/commentary/; fresh baseline prepared from pass-003; database carried
  (annotation/names_r2.py new). New regions named/commented (IrqHandler, UnusedLevelCellPointer,
  SndNoiseSkipArgs, SndCmdSkip1, 27 dead jmp slivers, $C7D0 note, level blocks LvlN* in banks 0-2,
  enemy route data, overlay records, music/sfx stream data, fill). review.json 1056/1056 rows,
  860 units reviewed; verify ok byte_identical (game.asm sha256 e22c862c7928e358...); reading copy refreshed.
  Handoff: analysis/handoffs/round2-commentary.md. Classification unchanged (1 unknown byte $C7D0).
- Round 2 commentary DONE: gate COMPLETE on pass-003 (860 units reviewed; byte-identical verify; reading copy refreshed). Handoff analysis/handoffs/round2-commentary.md.
- Round 2, phase: redirect — launched as separate worker.
- Round 2 redirect (attempt r2-a1, 2026-12-06): ONE READY LEAD (low priority). Input pass-003
  (1 unknown byte, $C7D0 / 0x1C7E0). L2-001 reopens the $C7D0 rts with newly combined constraints
  (ROM-wide rts;$60 census: all other cases are referenced null handlers or a consumer-read table;
  no pointer/immediate/indexed reader; not fill/alignment; dead-sliver precedent) -> propose Code
  Static, reachability not claimed; rejection review recorded for a terminal stop if review rejects.
  Floor 30 visited with live gameplay via elevator A stop contract ($0788<-4, $0789<-$FF,
  $049A<-2; snapshot analysis/redirect/r2-a1/snap_floor30.json; 0 Data/unknown fetches).
  L1-009 still deferred; R1-010 marked verified. Map/state/ROM unchanged.
  Handoff: analysis/handoffs/round2-redirect.md.
- Round 2 redirect DONE (analysis/redirect/r2-a1/): ready lead L2-001 ($C7D0 unreachable rts, static code; rtspairs.py recipe). Floor 30 visited alive via elevator stop-mask patch. L1-009 deferred (no classification gain). Fallback rejection review in analysis/handoffs/round2-redirect.md.
- Round 3, phase: disassembly — launched as separate worker.
- Round 3 disassembly (2026-12-06): L2-001 ($C7D0 lone rts, 0x1C7E0) independently reviewed and REJECTED -
  recipe facts reproduced, but constraints are symmetric exclusions / non-transferable precedents; remaining evidence is
  an unreferenced return opcode (insufficient per evidence-policy). Byte kept Unknown (not data). Map unchanged;
  checkpoint pass-004 (maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json: ok,
  byte_identical true, map sha256 b9306eca...9731 = pass-003). No gameplay runs needed. Toolkit: no new issues.
  Status: INCOMPLETE (terminal, 1 unknown byte). Handoff analysis/handoffs/round3-disassembly.md.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Per bank (code / data / unknown): header 0/16/0; b0 9/16375/0; b1 9/16375/0; b2 10569/5815/0;
b3 6511/9873/0; b4 4173/12211/0; b5 12172/4212/0; b6 6318/10066/0; b7 15270/1113/1; CHR 0/131072/0.
- Round 3 disassembly DONE: L2-001 rejected; checkpoint pass-004 (= pass-003 map) verified byte-identical. ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown). Handoff analysis/handoffs/round3-disassembly.md. Coordinator printed % to user.
- Round 3, phase: commentary — launched as separate worker.
- Round 3 commentary DONE (2026-12-06): gate COMPLETE on pass-004 (same map as pass-003, no rebase).
  $C7D0 note updated with L2-001 rejection rationale; elevator stop mask/direction ($0788/$0789,
  TransitionStateA, UpdateTransitionMask comments) folded in from round-2 redirect. review.json
  1056/1056 rows, 860 units reviewed; verify ok byte_identical (game.asm sha256 8bf5906c...832d);
  reading copy refreshed. Handoff analysis/handoffs/round3-commentary.md.
- Round 3 commentary DONE: COMPLETE on pass-004 (no rebase; $C7D0 note + elevator facts updated; byte-identical verify). Handoff analysis/handoffs/round3-commentary.md.
- Round 3, phase: redirect — launched as separate worker.
- Round 3 redirect DONE (2026-12-06, analysis/redirect/r3-a1/): NO READY LEADS. $C7D0 new angles
  (Far-stub group boundary convention, (zp),y-base pointer scan) are symmetric/non-credible; L2-001
  stays rejected. Gap-data soundness: longcode.py found 0 code-like runs in 42537 B of gap data
  (control: 918 in Code). ROM/map/state unchanged. Status: TERMINAL INCOMPLETE (1 unknown byte,
  0x1C7E0); rejection review analysis/handoffs/round3-redirect.md. Next: final editorial audit.
- Round 3 redirect DONE (analysis/redirect/r3-a1/): no ready leads; compact rejection review in analysis/handoffs/round3-redirect.md.

## Coordinator terminal handoff (2026-12-06) — JUSTIFIED TERMINAL INCOMPLETE (orchestration workflow finished; ROM classification NOT complete)

- Coordinator rejection-review assessment: inspected round3-redirect.md review, round3-disassembly.md rejection and the $C7CF-$C7D1 source note against evidence-policy.md ("legal decoding alone still does not prove code"; "retain unknown where code versus data remains materially ambiguous"). The candidate claims (unreachable rts vs generic data) are each supported only by symmetric constraints: no references of any kind (words, immediates, indexed/indirect bases, pushes), never fetched in any scenario, no fill/alignment pattern, and the Far-stub group layout is equally anomalous under both readings. The rejection's scope is narrow (rejects code claim, does not assert data), its premises match the accepted standards (the rts;rts and dead-jmp precedents rest on reference/operand evidence that is absent here), and no corrected inference or discriminating test is exposed. Accepted; no further cycle (no unchanged-lead cycling).
- Final checkpoint: pass-004 (maps/pass-004.json == maps/current.json, map sha256 b9306eca...9731), verified byte-identical.
- ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown). Exact residual: file 0x1C7E0 (1 B), CPU $C7D0, fixed bank 7 — ambiguous unreachable rts vs stray byte.
- Commentary: current-source readability COMPLETE on pass-004 (commentary/source/game.asm sha256 8bf5906c...832d; commentary/verification.json ok + byte_identical; reading copy commentary/reading-after.asm refreshed). Leads: analysis/leads.json (all consumed/rejected/deferred; L1-009 deferred, no classification gain). Gameplay checklist: analysis/scenarios.json (all milestones visited, incl. floors 4/30-35, roof, endings, game over; mostly via RAM patches).
- Pending for final acceptance (not done here, by workflow): commentary editorial_audit pending; toolkit editorial_status also reports 646 Code scaffold regions without attached review units (regions themselves are all reviewed with summaries) — reconcile units at final audit.
- Toolkit issues: analysis/toolkit-issues.md (TK-001..TK-007, none blocking).
- archive-options.json written (handoffs + round-1 commentary history selected; instruction copies and pre-edit snapshot omitted; all analysis/commentary Markdown accounted for). Archive NOT executed.

## Batch exception: user-directed manual fallback for residual byte (2026-12-06)

- Authorization: the user explicitly authorized (batch-only exception, applies when <=10 physical bytes remain
  unclassified) marking the remaining bytes as generic Data with unknown meaning using Manual provenance. This
  is a user-directed fallback, NOT an observed or statically proven data role. It overrides further structural
  proof requirements for these residual bytes only; no open-ended redirect research on them is to resume.
- Verified complement before edit (analysis/state.json, pass-004 map): exactly 1 unknown byte, physical
  [{"offset": 116704, "length": 1}] = file 0x1C7E0, CPU $C7D0, fixed PRG bank 7 (8K banks 14/15), between
  Code regions id 738 (ends 0x1C7E0) and id 739 (starts 0x1C7E1). No overlaps.
- Prior ambiguity (preserved, unchanged): unreferenced lone `rts` vs stray byte. L2-001 (Code Static) was
  rejected in round 3 disassembly (symmetric exclusions/non-transferable precedent); round 3 redirect found no
  new discriminating evidence; coordinator accepted the justified terminal-incomplete rejection review. No data
  role was ever proven either. See analysis/handoffs/round2-redirect.md, round3-disassembly.md, round3-redirect.md.
- Action: map.annotate region id 1056 offset 116704 length 1 kind Data provenance Manual confidence 1.0, no
  label, comment "Generic data, meaning unknown. Manual fallback ..." and evidence text stating the user-directed
  fallback. ROM bytes unchanged (sha256 verified). Pre-edit store copy: scratch/fallback/state.pre-fallback.json
  (scratch; pass-004 map is the durable pre-edit record). Script: scratch/fallback/apply.py.
- map.validate ok; analysis/state.json saved; maps/current.json exported and validated.
- Checkpoint pass-005: maps/pass-005.json (== maps/current.json), generated/pass-005,
  analysis/pass-005-verification.json: ok, byte_identical true, map sha256 1a3b783c...e28d.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown) — of which 262159 bytes
evidence-backed (Observed/Static) and 1 byte (0x1C7E0) classified only by the user-directed Manual fallback.
Per bank (code / data / unknown): header 0/16/0; b0 9/16375/0; b1 9/16375/0; b2 10569/5815/0;
b3 6511/9873/0; b4 4173/12211/0; b5 12172/4212/0; b6 6318/10066/0; b7 15270/1114/0 (1 Data byte manual fallback); CHR 0/131072/0.

- Next: final commentary phase (rebase to pass-005, reconcile inventory, final review + strict editorial audit,
  fresh byte-identical verification) — launched as separate worker. Handoff target: analysis/handoffs/final-commentary.md.

## Final commentary / editorial acceptance (2026-12-06, pass-005)
- Round-3 commentary preserved at analysis/round-3/commentary/ (original moved to scratch/r4-commentary-preprepare/);
  fresh baseline prepared from pass-005; names/comments/review carried by physical range (1055 rows carried, 1 invalidated: 0x1C7E0).
- $C7D0 note: generic Data by user-authorized manual fallback only; code vs data still unresolved by evidence.
- Inventory reconciled (646 Code rows given part/stub units; stale row sources fixed); 551 local labels named @Loop/@Return.
- `commentary.py audit` PASSED: byte_identical true, 1056 rows / 1506 units reviewed, editorial_audit reviewed;
  game.asm sha256 36941ad03636e8e6e61ca93213b66e24485cf35870e7669e34a3eb44bb98c20f; reading copy refreshed.
  Handoff: analysis/handoffs/final-commentary.md. TK-008 recorded.

## Coordinator final handoff (2026-12-06, after user-authorized batch exception)

- Final checkpoint: pass-005 (maps/pass-005.json == maps/current.json, map sha256 1a3b783c...e28d), verified
  byte-identical (analysis/pass-005-verification.json).
- ROM classification (map coverage): 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
  - Evidence-backed (Observed/Static): 262159 bytes.
  - Manual fallback, user-directed and NOT evidence-backed: 1 byte, physical [{"offset":116704,"length":1}]
    (0x1C7E0, $C7D0), generic Data with unknown meaning. Record: analysis/handoffs/final-fallback.md.
  - Under goal.md's definition, evidence-backed whole-ROM completion is therefore not claimed for 0x1C7E0.
- Commentary: final review and strict editorial audit PASSED (commentary/audit.json; 1056 rows / 1506 units
  reviewed; editorial_audit reviewed). Coordinator re-ran commentary.py verify: ok, byte_identical true,
  game.asm sha256 36941ad0...c20f. Reading copy refreshed. Handoff analysis/handoffs/final-commentary.md.
- Remaining readability note: 1645 forward-target local labels keep address-style @LXXXX names (documented in
  source header); open meanings in commentary/uncertainties.md.
- Toolkit issues: analysis/toolkit-issues.md TK-001..TK-008, none blocking; toolkit not modified.
- archive-options.json updated (all handoffs incl. final-commentary.md and final-fallback.md, round-1/round-3
  commentary history selected; instruction copies and pre-edit snapshot omitted; every analysis/commentary
  Markdown accounted for, checked against scripts/archive.py contract). Archive NOT executed; nothing deleted/published.
