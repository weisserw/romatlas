# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log (goal.md orchestration)

- Round 1 / phase: disassembly (prompts/disassembly.txt) — STARTED 2026-12-01.
  Input checkpoint: none (baseline absent). Disk free at start: ~1.9 GB (tight; keep scratch small).

## Round 1 disassembly

- Baseline: created this pass (`python3 run.py baseline`, verified byte-identical, maps/baseline.json, generated/baseline).
- Game: Day Dreamin' Davey (HAL America 1990, USA), MMC1 PRG mode 3 (fixed banks 30/31 at $C000).
- Checkpoints: pass-001 (46.24%, intermediate), **pass-002** (final for this pass): maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json — `ok:true, byte_identical:true`, map sha256 28fab8e95d5c8f35ceb75b565040e9b67500aadc2b06e150df196fd5a3da0f72. map.validate ok; state saved to analysis/state.json; exported maps/current.json.

ROM classification: 50.41% (198244 / 393232 bytes classified; 194988 bytes unknown).

- By kind: Code 29,151 (Observed 20,312 / Static 8,839), Data 26,393, Padding 11,628, Image (CHR ROM) 131,072, header 16 (in Data).
- Per-bank counts: analysis/round1-stats.txt (8K PRG banks 0-31 classified/code/non-code/unknown; CHR 131072/0). Highlights: bank 30 unknown 37, bank 31 unknown 946, bank 29 unknown 886; banks 0,4,6,8,14,16,18 fully unknown (8192 each).
- Execution coverage (separate metric): 9,421 unique observed instruction addresses (traces/obs-round1.json).
- Scenarios: boot, title, menu, password, stages 1-10, final, credits all visited (analysis/scenarios.json); bosses/stage clear/death deferred.
- Leads produced: L001-L007 (analysis/leads.json). Lead outcomes: no pre-existing leads.
- Toolkit: 4 findings (analysis/toolkit-issues.md): TK-001 confirmed bug (NES emulator.input ignores documented button/pressed), TK-002 missing feature (trace slowdown), TK-003 missing feature (static discovery stops at every JSR on MMC1), TK-004 suspected doc mismatch (discover params). None blocking.
- Status: INCOMPLETE (194,988 unknown bytes). Handoff: analysis/handoffs/round-1-disassembly.md.
- Round 1 / disassembly — DONE. Output checkpoint pass-002 (verified byte-identical; pass-001 intermediate).
  ROM classification: 50.41% (198244 / 393232 bytes classified; 194988 bytes unknown). (printed to user)
  Leads produced: L001–L007. Handoff: analysis/handoffs/round-1-disassembly.md
- Round 1 / phase: commentary (prompts/commentary.txt) — STARTED. Input checkpoint: pass-002.
- Round 1 / commentary — DONE (completed). Input checkpoint pass-002. All classified source
  named/commented; review.json 1338/1338 reviewed (1780 units); commentary verify
  byte_identical=true; reading copy commentary/reading-after.asm refreshed.
  Handoff: analysis/handoffs/round-1-commentary.md. No new toolkit issues.
- Round 1 / commentary — DONE (completed per gate). Verified byte-identical (commentary/verification.json);
  reading copy commentary/reading-after.asm; review.json 1338/1338 reviewed; editorial audit pending (final).
  Handoff: analysis/handoffs/round-1-commentary.md (6 structural questions for redirect).
- Round 1 / phase: redirect (prompts/redirect.txt) — STARTED. Input checkpoint: pass-002; leads L001–L007.
- Round 1 / redirect — DONE (attempt analysis/redirect/r1-a1/). Ready leads produced: L008–L019 (~189.8K of 194,988 unknown
  claimed by proposals; ~5.2K residual ledger). Milestones: death, boss, boss defeat reached via RAM patches; stage clear not yet.
  Handoff: analysis/handoffs/round-1-redirect.md. Recommendation: new round.
- Round 2 / phase: disassembly — STARTED. Input checkpoint: pass-002; leads to consume: L008–L019 (+ open L001–L007).

## Round 2 disassembly

- Input: pass-002 state restored (analysis/state.json); existing classifications preserved except two evidence-backed corrections (below). Baseline already present.
- Output checkpoint: **pass-003** — maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json: `ok:true, byte_identical:true`, map sha256 9d3792d30cfa5a3774d7f8db25283277290b98877105d16242dc71a9e175f255. map.validate ok; state saved; maps/current.json exported.

ROM classification: 99.91% (392887 / 393232 bytes classified; 345 bytes unknown).

- By kind: Code 37,933 (Observed 20,312 / Static 17,621), Data 212,215, Padding 11,667, Image (CHR) 131,072.
- Per-bank counts: analysis/round2-stats.txt. Unknown remaining: bank13 1, bank26 157, bank27 19, bank28 6, bank29 9, bank30 11, bank31 142 (all others 0; CHR 0). Residual list: analysis/round2-residual.txt.
- Leads consumed: L008-L019 verified and applied (data ~182K, static code ~7.7K); L001/L002/L003/L005 verified (continuations, tables $91E5 16 words, $F1F5, $F6D7, trampolines, residual data); L007 superseded; L006 attempted (boss chain + temple exit, no stage clear). New: L020 (345 bytes of unreferenced fragments), L021 (stage-clear RAM contract).
- Corrections: ObjBehaviourTable $946A (bank $0D) trimmed 168 -> 138 bytes (69 words; $94F4-$9512 code). Data region bank $0E $A2E5-$A307 split: tables $A2E5-$A2ED, code $A2ED-$A2FB (JSR target), data $A2FB-$A307.
- Gameplay: area-14 boss chain ($24, $25, Medusa $1D) defeated with RAM patches and exited to area 11 (artificial; scenarios.json boss-chain-area14). Stage clear not reached (L021).
- Toolkit: no new toolkit issues found this pass (existing TK-001..TK-004 in analysis/toolkit-issues.md).
- Status: INCOMPLETE (345 unknown bytes). Handoff: analysis/handoffs/round-2-disassembly.md.
- Round 2 / disassembly — DONE. Output checkpoint pass-003 (verified byte-identical).
  ROM classification: 99.91% (392887 / 393232 bytes classified; 345 bytes unknown). (printed to user)
  Consumed L001–L003, L005, L008–L019 (verified, with corrections to L015/L019 and two round-1 data overruns); L007 superseded; L006 attempted.
  Produced L020 (345 residual code-like bytes, no caller), L021 (stage-clear RAM contract). Handoff: analysis/handoffs/round-2-disassembly.md
- Round 2 / phase: commentary — STARTED. Input checkpoint: pass-003 (map changed vs round-1 commentary baseline -> preserve round-1 commentary under analysis/round-1/ per prompt).
- Round 2 / commentary — DONE (completed per gate). Round-1 commentary preserved in analysis/round-1/. Fresh baseline from pass-003;
  review.json 1567/1567 reviewed; verify byte-identical; reading copy commentary/reading-after.asm. Handoff: analysis/handoffs/round-2-commentary.md
- Round 2 / phase: redirect — STARTED. Input checkpoint pass-003; open leads L020 (345 residual bytes), L021 (stage-clear contract).
- Round 2 / redirect — DONE (attempt analysis/redirect/r2-a1/). L020 superseded, L021 verified (stage clear is script-driven; stage 1->2 reached via script $08 / item $10).
  Ready leads: L022 (137 B fixed-bank NMI-installed screen handlers), L023 (197 B static code), L024 (3 B palette table), L025 (8 B low-confidence lone RTS/JMP).
  Handoff: analysis/handoffs/round-2-redirect.md. Recommendation: new round.
- Round 3 / phase: disassembly — STARTED. Input checkpoint pass-003; leads L022–L025.

## Round 3 disassembly

- Input: pass-003 state restored (analysis/state.json, pre-edit copy analysis/round3/state.pass-003.json); all existing classifications preserved. Baseline already present.
- Output checkpoint: **pass-004** — maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json: `ok:true, byte_identical:true`, map sha256 252c0aed5eb6cb55ab911ee347d3376d8df91cfe5d1c088d5d53d793fceec5e6. map.validate ok; state saved; maps/current.json exported (identical to pass-004.json).

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

- By kind: Code 38,275 (Observed 20,312 / Static 17,963), Data 212,218, Padding 11,667, Image (CHR) 131,072. Per-bank counts: analysis/round3-stats.txt (every 8K PRG bank and CHR: 0 unknown).
- Leads: L022 verified (137 B fixed-bank NMI handlers, Static; executed only in artificial r2-a1 scenarios), L023 verified (197 B static code, reachability unknown), L024 verified (3 B palette-cycle data), L025 verified low confidence (8 B duplicated terminators as Static code; review in investigation.md). Script: analysis/round3/apply_r3.py.
- Gameplay: none run this pass (no remaining bytes needed new runtime evidence; scenarios.json unchanged).
- Toolkit: no new toolkit issues found (existing TK-001..TK-004 in analysis/toolkit-issues.md). Note: NES map.annotate needs `id:0` for new regions and Data regions must omit views.
- Status: all bytes structurally classified; commentary for the 19 new regions (suggested labels already in map) and editorial gates remain. Handoff: analysis/handoffs/round-3-disassembly.md.
- Round 3 / disassembly — DONE. Output checkpoint pass-004 (verified byte-identical).
  ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown). (printed to user)
- Round 3 / disassembly — DONE. Output checkpoint pass-004 (verified byte-identical).
  ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown). (printed to user)
  L022–L024 verified; L025 verified at low confidence (0.5) as dead end-of-routine code. Handoff: analysis/handoffs/round-3-disassembly.md
- Round 3 / phase: commentary — STARTED. Input checkpoint pass-004 (19 new regions ids 1550–1568).
- Round 3 / commentary — DONE (completed per gate). Round-2 commentary preserved in analysis/round-2/. review.json 1568/1568; verify byte-identical; reading copy refreshed. Handoff: analysis/handoffs/round-3-commentary.md
- Round 3 / phase: redirect — STARTED. Input checkpoint pass-004 (0 unknown).
- Round 3 / redirect — DONE (attempt analysis/redirect/r3-a1/). Whole-map consistency checks; correction leads L026 (bank 27 shop purchase handlers, 204 B data->code, high) and L027 (bank 29 sprite-table draw routine, 133 B data->code, medium). L023/L025 stand. Handoff: analysis/handoffs/round-3-redirect.md. Recommendation: new round.
- Round 4 / phase: disassembly — STARTED. Input checkpoint pass-004; leads L026, L027.

## Round 4 disassembly

- Input pass-004 state restored; leads L026/L027 independently verified (analysis/round4/verify.py) and applied (analysis/round4/apply_r4.py). All other classifications preserved.
- Changes (data -> code reclassification, 337 B): region 1514 trimmed to Data $374E7-$3755A (bank 27 $B4D7-$B54A, ShopTables); new Code 1569 $3755B-$37626 ($B54B-$B616, ShopItemHandlers, Static 0.9); region 1539 trimmed to Data $3B98D-$3BA0C (bank 29 $B97D-$B9FC, SpritePictureTable); new Code 1570 $3BA0D-$3BA91 ($B9FD-$BA81, DrawSpritePicture, Static 0.8, reachability unknown).
- By kind: Code 38,612 (Observed 20,312 / Static 18,300), Data 211,881, Padding 11,667, Image 131,072. Per-bank: analysis/round4-stats.txt (every bank 0 unknown).
- Verification: map.validate ok; state saved; maps/current.json exported (identical to maps/pass-005.json); checkpoint **pass-005** ok:true byte_identical:true, map sha256 aac23449fedea787fdfe746b27d13e275226c8c49dbda2f3b01aacb55f9d8bd6.
- Gameplay: none this pass (scenarios.json unchanged). Toolkit: no new toolkit issues found (TK-001..TK-004 in analysis/toolkit-issues.md; note analysis.conflicts is unsupported on NES and analysis.decode needs bank context - both expected/documented behaviour).
- Status: all bytes classified; commentary for regions 1514/1539/1569/1570 remains. Handoff: analysis/handoffs/round-4-disassembly.md.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
- Round 4 / disassembly — DONE. Output checkpoint pass-005 (verified byte-identical). (printed to user)
- Round 4 / disassembly — DONE. Output checkpoint pass-005 (verified byte-identical).
  ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown). (printed to user)
  L026, L027 verified (337 B data->code; regions 1514/1569, 1539/1570). Handoff: analysis/handoffs/round-4-disassembly.md
- Round 4 / phase: commentary — STARTED. Input checkpoint pass-005.
- Round 4 / commentary — DONE (completed per gate). Round-3 commentary preserved in analysis/round-3/. review.json 1570/1570; verify byte-identical (sha 9df189c3…); reading copy refreshed. Handoff: analysis/handoffs/round-4-commentary.md
- Round 4 / phase: redirect — STARTED. Input checkpoint pass-005.
- Round 4 / redirect — RESUMED by coordinator (session interrupted; r4-a1 has partial scans/experiments e1-e3, no handoff). Worker resumes r4-a1 from its saved frontier.
- Round 4 / redirect — DONE (attempt analysis/redirect/r4-a1/, resumed from saved frontier). Input pass-005 (0 unknown). New whole-map scans: no classification contradiction. Added L028 (commentary-only: ItemCount 50 B; ShopFlag15-18/ShopItem14Count/RedeemPacked are item slots with readers StartMiniGame/item screen and writer CollectOverlayItems). L023/L025/L027 stand. Gameplay: final duel win (Zapper simulated) -> credits -> restart observed (scenarios.json final-duel-ending). Handoff: analysis/handoffs/round-4-redirect.md. Recommendation: terminal — proceed to final acceptance (editorial audit + verification).
- Coordinator: accepted round-4 redirect terminal recommendation after inspecting its soundness review (L025/L023/L027 premises, counterexample scope, decisive artifacts r4-a1/{orphans,xyptr,dic,shopflags}.txt). All bytes classified -> phase: FINAL ACCEPTANCE (apply L028, editorial audit, commentary audit, byte-identical verification) — STARTED. Input pass-005.
- Final acceptance — DONE. L028 verified and applied (ItemCount 50 B; GunItem*/Item2CCount/PickupTally2D; MiniGameGunItems/Shots), r4 ending finding folded in, targeted editorial audit (64 address-only JT/trampoline labels renamed, 18 raw banked JMP/JSR symbolised, stale comments fixed, 6 RAM bytes named). commentary.py audit ok (1570 regions, 2310 units, editorial_audit true) and verify byte-identical (game.asm 53fc8b7f…). Map/state unchanged (pass-005, 100.00% classified). Handoff: analysis/handoffs/final-acceptance.md
- Coordinator: verified final acceptance independently — `commentary.py verify` ok byte_identical (game.asm sha256 53fc8b7f…); commentary/audit.json ok, byte_identical, editorial_audit true, 1570 regions / 2310 units.
- Coordinator: wrote archive-options.json per /root/romatlas/scripts/archive.py contract. documents: all analysis/handoffs/*.md (rounds 1–4 + final-acceptance) and analysis/redirect/r4-a1/notes.md (FINAL list already covers progress/investigation/gameplay, commentary progress/uncertainties). omitted_documents: analysis/round-{1,2,3}/ superseded commentary snapshots (instruction copies AGENTS/prompt/workflow, superseded progress/uncertainties, and round-N-commentary.md byte-identical duplicates of analysis/handoffs). Simulated check: no unrecognized Markdown. Archive NOT executed (not authorized).
- ORCHESTRATION TERMINAL HANDOFF (2026-12-01): workflow reached its documented terminal state. ROM classification 100.00% (393232/393232, 0 unknown; checkpoint pass-005, map sha256 aac23449…, byte-identical). Commentary final editorial audit passed. Residual uncertainty (semantic/reachability only): commentary/uncertainties.md; L023/L027 reachability unknown, L025 8 B conf 0.5. Handoff: analysis/handoffs/final-acceptance.md. Next (not authorized here): archive.
