# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log

- Round 1 / phase: disassembly (prompts/disassembly.txt) — STARTED 2026-12-07. Input: none (baseline to be created). Handoff expected: analysis/handoffs/round-01-disassembly.md

## Round 1 disassembly pass (2026-12-07) — checkpoint pass-001

ROM classification: 96.63% (126674 / 131088 bytes classified; 4414 bytes unknown).

Per-bank counts (internal map analysis/state.json; physical file offsets):

| Area | File range | Code | Data | Unknown |
|---|---|---|---|---|
| iNES header | 0x00000-0x0000F | 0 | 16 | 0 |
| PRG bank 0 | 0x00010-0x0400F | 0 | 16352 | 32 |
| PRG bank 1 | 0x04010-0x0800F | 0 | 16320 | 64 |
| PRG bank 2 | 0x08010-0x0C00F | 0 | 15808 | 576 |
| PRG bank 3 (sound) | 0x0C010-0x1000F | 1551 | 13873 | 960 |
| PRG bank 4 (level events) | 0x10010-0x1400F | 9319 | 6551 | 514 |
| PRG bank 5 | 0x14010-0x1800F | 188 | 14449 | 1747 |
| PRG bank 6 | 0x18010-0x1C00F | 482 | 15424 | 478 |
| PRG bank 7 (fixed) | 0x1C010-0x2000F | 14963 | 1378 | 43 |
| Total | | 26503 | 100171 | 4414 |

- Regions: 757 (650 code: 432 Observed, 218 Static; 107 data). Baseline: maps/baseline.json
  (analysis/baseline-verification.json). Checkpoint: maps/pass-001.json, generated/pass-001,
  analysis/pass-001-verification.json (ok=true, byte_identical=true, map sha256 0b57822662a9...).
- Evidence/method: analysis/investigation.md (round 1). Execution coverage (separate metric):
  11,419 unique executed opcode addresses (traces/round-01/obs_final.json), most level coverage
  from artificial warps; natural: boot, options, level 0 start, attract demo (level 7), title/top scores.
- Scenarios: analysis/scenarios.json (S01-S08; levels 0-3,5-7, hub transition, gold bonus,
  ending, death/game over, pause, attract). Level 4 warp gives a black screen (lead L-005).
- Leads produced: L-001..L-007 (analysis/leads.json); L-001 partly consumed this pass ($EAD6 head
  of unrolled copy classified as Static code).
- Toolkit findings: 2 confirmed bugs (TK-001 emulator.input schema mismatch, TK-002 discover
  parameter naming), 3 missing features (TK-003 NES discovery stops at every JSR/indexed store,
  TK-004 ~10x tracing slowdown, TK-005 no data-read aggregate); none blocking.
  See analysis/toolkit-issues.md.
- Status: incomplete (4,414 bytes unknown; generic-data semantics largely unestablished).
- Handoff: analysis/handoffs/round-01-disassembly.md
- Round 1 / disassembly — DONE (incomplete). Output checkpoint pass-001 (analysis/pass-001-verification.json, byte_identical). ROM classification: 96.63% (126674 / 131088 bytes classified; 4414 bytes unknown). Leads produced L-001..L-007. Handoff analysis/handoffs/round-01-disassembly.md. Percentage printed to user.
- Round 1 / phase: commentary (prompts/commentary.txt) — STARTED. Input checkpoint pass-001. Handoff expected: analysis/handoffs/round-01-commentary.md
- Round 1 / commentary — DONE (incomplete-phase). Checkpoint commentary-001 (analysis/commentary-001-verification.json, byte_identical); commentary/verification.json byte_identical; reading copy refreshed. Remaining: bank-4 event handler bodies $83DD-$86F7, $87B0-$8F1A, $8F89-$9291, $934F-$9BD9, $9C85-$A3A8 (mechanical summaries only). Leads L-008..L-012. Handoff analysis/handoffs/round-01-commentary.md
- Round 1 / commentary part 1 — incomplete-phase (checkpoint commentary-001, byte_identical). Remaining bank-4 ranges listed in analysis/handoffs/round-01-commentary.md; resuming commentary (part 2). Leads produced L-008..L-012.
- Round 1 / commentary part 2 — DONE (complete for current classified source). Checkpoint commentary-002 (byte_identical, map unchanged); commentary verify byte_identical (game.asm ab53be15...); reading copy refreshed; review 0 pending (audit reserved). New leads L-013..L-017. Handoff analysis/handoffs/round-01-commentary.md (Part 2).
- Round 1 / commentary — DONE (gate met: all classified source covered). Checkpoint commentary-002 byte_identical. Leads L-013..L-017. Round 1 / phase: redirect (prompts/redirect.txt) — STARTED. Handoff expected analysis/handoffs/round-01-redirect.md
- Round 1 / redirect (attempt r01-a) — DONE (ready leads). Input checkpoint commentary-002 (map unchanged; 96.63%, 4,414 unknown). Static consumer-model walks (CHR RLE streams, music/sfx, level columns/attributes, BG objects, actor pieces/attribute tables, screen pieces, actor state graph) give every unknown byte a disposition: 185 code + 7 weaker code + 4,222 data (analysis/redirect/r01-a/proposals.tsv). Ready: L-008..L-016, L-018..L-024; L-005 verified (level 4 has no data); L-002/3/4/7/17 superseded. Artificial checkpoint warps L3/L5/L2 (analysis/redirect/r01-a). No map changes; no toolkit issues found. Handoff analysis/handoffs/round-01-redirect.md
- Round 1 / redirect — DONE. Ready leads L-008..L-024 (all 4414 unknown bytes proposed; ~200 bytes format/position-only). Attempt analysis/redirect/r01-a/. Handoff analysis/handoffs/round-01-redirect.md. Decision: new cycle warranted. Round 2 / phase: disassembly — STARTED. Input checkpoint pass-001/commentary-002. Handoff expected analysis/handoffs/round-02-disassembly.md

## Round 2 disassembly pass (2026-12-07) — checkpoint pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Per-bank counts (internal map analysis/state.json; physical file offsets):

| Area | File range | Code | Data | Unknown |
|---|---|---|---|---|
| iNES header | 0x00000-0x0000F | 0 | 16 | 0 |
| PRG bank 0 | 0x00010-0x0400F | 0 | 16384 | 0 |
| PRG bank 1 | 0x04010-0x0800F | 0 | 16384 | 0 |
| PRG bank 2 | 0x08010-0x0C00F | 0 | 16384 | 0 |
| PRG bank 3 (sound) | 0x0C010-0x1000F | 1583 | 14801 | 0 |
| PRG bank 4 (level events) | 0x10010-0x1400F | 9438 | 6946 | 0 |
| PRG bank 5 | 0x14010-0x1800F | 188 | 16196 | 0 |
| PRG bank 6 | 0x18010-0x1C00F | 482 | 15902 | 0 |
| PRG bank 7 (fixed) | 0x1C010-0x2000F | 15004 | 1380 | 0 |
| Total | | 26695 | 104393 | 0 |

- Input: pass-001/commentary-002 map (96.63%, 4,414 unknown). Applied the r01-a proposals after
  re-running every walk script and re-decoding every code range (traces/round-02/scripts/apply_pass002.py):
  90 new regions (192 B Static code: SndCmd64_GotoPattern, $848B fall-in prefix, ScriptStepD,
  Lvl2Event_Unlisted86F8/870B, NmiHookTileWriter, DisableNmi, DeactivateAllActors; 4,222 B data).
  Weaker items kept with lower confidence (0.6-0.7) and explicit position/pattern-only evidence:
  $848B-$8491 code; bank 4 $83D7, $8F87-$8F88; bank 5 $8989-$898B, $B669-$B688, $B6C9-$B6E8;
  bank 6 $B7C2-$B7E1, $B962-$B981; stale copies $BFC9/$BFE2; $FFF8-$FFF9.
- Provenance: 1,072 opcode offsets executed in artificial scenario R01A-S1 upgraded Static->Observed
  (14 regions whole, 11 split at instruction boundaries; 2,088 bytes). Regions: 950 (761 code: 504
  Observed, 257 Static; 189 data). Observed in R01A-S1 means artificial-warp execution, not natural reachability.
- Lead outcomes: L-008..L-016, L-018..L-024 verified and applied (analysis/leads.json). New L-025
  (level-5 boss observation needs position/scroll RAM contract).
- Gameplay: R02-S1 level-5 boss attempt (2 bounded untraced input scripts) — Dirk dies near X $61
  at checkpoint 2; boss not reached; deferred (L-025). Level 2 completion not retried (no
  classification gain available; deferred to redirect with the same RAM-contract need).
- Verification: map.validate ok; checkpoint pass-002 ok=true, byte_identical=true, map sha256
  ef836d6bf188c707... (analysis/pass-002-verification.json, maps/pass-002.json, generated/pass-002).
  input/game.nes sha256 unchanged.
- Toolkit: no toolkit issues found this pass (analysis/toolkit-issues.md unchanged; TK-001..TK-005 from round 1 remain).
- Status: classification contract met for every byte (0 unknown); ROM not declared complete —
  commentary for the 90 new / 128 re-split regions and the final editorial audit remain.
- Handoff: analysis/handoffs/round-02-disassembly.md
- Round 2 / disassembly — DONE. Output checkpoint pass-002 (byte_identical). ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Leads consumed L-008..L-016, L-018..L-024; produced L-025. Handoff analysis/handoffs/round-02-disassembly.md
- Round 2 / disassembly — DONE. Checkpoint pass-002 byte_identical. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown) — printed to user. Leads consumed L-008..L-016,L-018..L-024 (applied; ~200 bytes reduced-confidence pattern/position data); produced L-025 (level-5 boss route). Handoff analysis/handoffs/round-02-disassembly.md. Round 2 / phase: commentary — STARTED (input pass-002). Handoff expected analysis/handoffs/round-02-commentary.md
- Round 2 / commentary — DONE. commentary-003 byte_identical (map = pass-002, 100.00% classified, 0 unknown). All classified source commented incl. pass-002 new code/data; round-1 commentary preserved at analysis/round-1/commentary; review 950 entries/984 units reviewed, editorial audit pending. Handoff analysis/handoffs/round-02-commentary.md
- Round 2 / commentary — DONE (gate met). Checkpoint commentary-003 byte_identical; round-1 commentary preserved at analysis/round-1/commentary/. Editorial issues for final audit: ~690 address-only labels, bank-6 mapping assumption for fixed-bank table reads, numeric bank-6 immediates. Handoff analysis/handoffs/round-02-commentary.md. Round 2 / phase: redirect — STARTED.
- Round 2 / redirect r02-a — DONE. Input commentary-003 (map pass-002, 100.00%, 0 unknown); no map/state/source changes. Ready: L-025 (artificial L5 boss/ending + L2 completion coverage, 448 Static opcode offsets), L-026 (natural SndCmd64 loop-goto execution), L-027 (commentary corrections incl. Hit_Class28 +6 table note). Weak items re-checked, no contradiction. Scenarios R02A-S1..S4 added. Decision: one narrow disassembly(provenance)+commentary cycle. Handoff analysis/handoffs/round-02-redirect.md
- Round 2 / redirect (r02-a) — DONE. Ready leads L-025 (artificial boss/level-2 coverage upgrades), L-026 (SndCmd64 natural observed), L-027 (commentary corrections). Classification unchanged 100%. Decision: narrow cycle. Round 3 / phase: disassembly — STARTED (input pass-002/commentary-003). Handoff expected analysis/handoffs/round-03-disassembly.md

## Round 3 disassembly pass (2026-12-07) — checkpoint pass-003 (provenance-only)

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Per-bank counts (internal map analysis/state.json; physical file offsets; unchanged from pass-002):

| Area | File range | Code | Data | Unknown |
|---|---|---|---|---|
| iNES header | 0x00000-0x0000F | 0 | 16 | 0 |
| PRG bank 0 | 0x00010-0x0400F | 0 | 16384 | 0 |
| PRG bank 1 | 0x04010-0x0800F | 0 | 16384 | 0 |
| PRG bank 2 | 0x08010-0x0C00F | 0 | 16384 | 0 |
| PRG bank 3 (sound) | 0x0C010-0x1000F | 1583 | 14801 | 0 |
| PRG bank 4 (level events) | 0x10010-0x1400F | 9438 | 6946 | 0 |
| PRG bank 5 | 0x14010-0x1800F | 188 | 16196 | 0 |
| PRG bank 6 | 0x18010-0x1C00F | 482 | 15902 | 0 |
| PRG bank 7 (fixed) | 0x1C010-0x2000F | 15004 | 1380 | 0 |
| Total | | 26695 | 104393 | 0 |

- Input: pass-002 map / commentary-003 (100.00%, 0 unknown); handoff round-02-redirect.md. Narrow provenance
  pass; no startup re-exploration, no classification change.
- L-025 (verified, applied): 448 opcode offsets from analysis/redirect/r02-a/new_coverage_r02a.json re-derived
  from the recorded coverage (l5_all_cov.json 353, l2_complete_cov.json 106; 0 non-code fetches) and replayed in
  round 3 (l5_boss_noclip 0 600, l5_boss_fight 1200, l5_boss_deact, l2_complete 712): every run's coverage is
  identical to r02-a, boss-room snapshot byte-identical, replay union = the 448-offset set. All offsets are
  instruction starts of 36 Static code regions; 987 bytes upgraded Static->Observed (962 ARTIFICIAL: checkpoint
  warp + DirkDying $070C=1 god mode, boss active-flag clear / Type1KillCount $0712=2; natural reachability not
  claimed), regions split at instruction boundaries (36 -> 53). Script traces/round-03/scripts/apply_pass003.py;
  changed regions traces/round-03/changed_regions.tsv.
- L-026 (verified, applied): replay of cmd64_natural (600 samples) reproduced R02A-S2 exactly (window frame 1810);
  bank 3 $8472-$848A SndCmd64_GotoPattern (25 bytes) now Observed from the NATURAL scenario; $848B-$8491 stays
  Static 0.6. L-027 left ready (commentary-only).
- Regions: 967 (Code 778: 544 Observed / 234 Static; Data 189). Observed code bytes 17663 -> 18650.
- Verification: map.validate ok; checkpoint pass-003 ok=true, byte_identical=true, map sha256
  e8a953dc36f9625b79418c3a2d2690a5de83a04a4b76cc4c551d9dde016b6ee8 (analysis/pass-003-verification.json,
  maps/pass-003.json, generated/pass-003). input/game.nes sha256 unchanged.
- Toolkit: no toolkit issues found this pass (analysis/toolkit-issues.md unchanged).
- Status: classification contract met for every byte; ROM not declared complete — commentary refresh for the 53
  changed regions, L-026 wording, L-027 corrections and the final editorial audit remain.
- Handoff: analysis/handoffs/round-03-disassembly.md
- Round 3 / disassembly — DONE. Checkpoint pass-003 byte_identical. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Leads consumed L-025, L-026 (verified/applied, provenance only); none produced; L-027 left for commentary. Handoff analysis/handoffs/round-03-disassembly.md
- Round 3 / disassembly — DONE. Checkpoint pass-003 byte_identical. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown) — printed to user. Consumed L-025, L-026 (provenance upgrades, 53 regions). Handoff analysis/handoffs/round-03-disassembly.md. Round 3 / phase: commentary — STARTED (input pass-003).
- Round 3 / commentary — DONE. Checkpoint commentary-004 byte_identical (map = pass-003). ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). L-026/L-027 applied; L-025 artificial-provenance notes; 693 address-only labels renamed (0 left); 136 symbolic pointer immediates; new record labels. Questions: bank5 $898A Hit28SpotsOther terminator (reduced-confidence window), $8878/$8886 orphan spot records, StepList_8742. Handoff analysis/handoffs/round-03-commentary.md
- Round 3 / commentary — DONE (gate met). Checkpoint commentary-004 byte_identical; round-2 commentary preserved at analysis/round-2/commentary/. L-026/L-027 applied; 693 address-only labels renamed. Remaining editorial: ~569 mechanical local labels, ~150 numeric actor-state pointers (commented), record labels in 7 large structures. Handoff analysis/handoffs/round-03-commentary.md. Round 3 / phase: redirect — STARTED.
- Round 3 / redirect r03-a — DONE. Input commentary-004 (map pass-003). ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown); no map/source change. Ready: L-028 (bank-5 $8869-$898B boundary/role fix), L-029 (natural bank-6 reads), L-030 (stale evidence, 29 regions), L-031 (artificial L3 boss/L1/L2 coverage, 1644 Static offsets, 0 non-code). Decision: one narrow disassembly/commentary cycle, then final audit. Handoff analysis/handoffs/round-03-redirect.md. Toolkit: no toolkit issues found.
- Round 3 / redirect (r03-a) — DONE. Ready L-028 (bank5 $8869-$898B region split/realignment), L-029 (bank-6 links observed), L-030 (29 stale consumer notes), L-031 (god-mode provenance upgrades, 1644 offsets). Decision: narrow cycle. Round 4 / phase: disassembly — STARTED (input pass-003/commentary-004).

## Round 4 disassembly pass (2026-12-07) — checkpoint pass-004 (narrow map pass, 0 classification change)

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Per-bank counts (internal map analysis/state.json; physical file offsets; classification unchanged from pass-003):

| Area | File range | Code | Data | Unknown |
|---|---|---|---|---|
| iNES header | 0x00000-0x0000F | 0 | 16 | 0 |
| PRG bank 0 | 0x00010-0x0400F | 0 | 16384 | 0 |
| PRG bank 1 | 0x04010-0x0800F | 0 | 16384 | 0 |
| PRG bank 2 | 0x08010-0x0C00F | 0 | 16384 | 0 |
| PRG bank 3 | 0x0C010-0x1000F | 1583 | 14801 | 0 |
| PRG bank 4 | 0x10010-0x1400F | 9438 | 6946 | 0 |
| PRG bank 5 | 0x14010-0x1800F | 188 | 16196 | 0 |
| PRG bank 6 | 0x18010-0x1C00F | 482 | 15902 | 0 |
| PRG bank 7 (fixed) | 0x1C010-0x2000F | 15004 | 1380 | 0 |
| Total | | 26695 | 104393 | 0 |

- Input: pass-003 map / commentary-004; handoff round-03-redirect.md. Narrow pass; no startup re-exploration.
  Script traces/round-04/scripts/apply_pass004.py (dry run apply_pass004.dryrun.out, apply apply_pass004.out);
  changed regions traces/round-04/changed_regions.tsv; counts traces/round-04/counts.out.
- L-028 (verified, applied): bank 5 regions 2513 (84089+288) + 3096 (84377+3, 0.7, misaligned "5E 23 FF FF")
  -> ScoreDigitColumns $8869-$8877 (0.9), unreferenced spot-format record $8878-$887B (0.8), Hit28SpotsLevel0
  $887C-$8885 (0.9), unreferenced record $8886-$8889 (0.8), Hit28SpotsOther $888A-$898B incl. $FFFF sentinel (0.9).
  Consumer contracts re-checked in ROM (lda $8869,x at $8858; list immediates at $C718/$C723); no reference to
  $8878-$8889. Unreferenced records are not claimed unused.
- L-029 (map part applied): NATURAL R03A-S1 bank-6 read evidence prefixed to regions 2546, 2549, 2556.
- L-030 (verified, applied): 28 Data regions' evidence now names the consumers documented in the commented source
  (each checked: stale_consumers.out / stale_comments.out); old evidence kept after "Previously:".
- L-031 (verified, applied): god_run.py routes l3_boss / l1_traverse / l2_traverse replayed in round 4 — logs and
  coverage identical to r03-a (replay_compare.out); 1644 Static opcode offsets = instruction starts of 41 Static
  code regions -> 3408 bytes Observed (ARTIFICIAL: warp + $070C god mode + boss active-flag clear; natural
  reachability NOT claimed); 41 regions split into 111. 0 non-code fetches.
- Regions: 1040 (Code 848: 615 Observed / 233 Static; Data 192). Observed code bytes 18650 -> 22058.
- Verification: map.validate ok; checkpoint pass-004 ok=true, byte_identical=true, map sha256
  365dc240ee5497d918b07be1a534059f63a1368a6ce06ac4a4cfaaacec11e310 (analysis/pass-004-verification.json,
  maps/pass-004.json, generated/pass-004). maps/current.json identical to pass-004. input/game.nes unchanged.
- Toolkit: no toolkit issues found this pass (analysis/toolkit-issues.md unchanged).
- Status: every byte classified; ROM not declared complete — commentary refresh of the changed regions (L-028
  bank-5 split, L-029 wording, 111 split code regions) and the final editorial audit remain.
- Handoff: analysis/handoffs/round-04-disassembly.md
- Round 4 / disassembly — DONE. Checkpoint pass-004 byte_identical. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Consumed L-028, L-030, L-031 (verified/applied), L-029 (map evidence; commentary wording pending); none produced. Handoff analysis/handoffs/round-04-disassembly.md
- Round 4 / disassembly — DONE. Checkpoint pass-004 byte_identical. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown) — printed to user. Consumed L-028..L-031. Handoff analysis/handoffs/round-04-disassembly.md. Round 4 / phase: commentary — STARTED (input pass-004).
- 2026-12-07 round 4 commentary: done. Checkpoint commentary-005 (byte-identical, map = pass-004). Applied L-028/L-029/L-031 to source; 116 actor-state, 98 BgAnim, 25 RAM-pointer operands symbolic; 137 sound record labels; 179 local labels renamed; ThrowDagger/LevelDesc notes corrected. Handoff analysis/handoffs/round-04-commentary.md.
- Round 4 / commentary — DONE (gate met). Checkpoint commentary-005 byte_identical; round-3 commentary preserved analysis/round-3/commentary/. Remaining editorial: 361 mechanical local labels, some large-structure record-level docs. New questions: bank6 $825F-$840F evidence misattribution; $8878/$8886 read watch. Handoff analysis/handoffs/round-04-commentary.md. Round 4 / phase: redirect — STARTED.
- 2026-12-07 round 4 redirect r04-a: done. Input commentary-005 (map pass-004, 0 unknown). Ready leads L-032 (bank-6 $825F-$840F = item tile quads + L1 strip rows; region 2546 evidence fix), L-033 (class-$28 list realignment, corrected L-028 premise, natural $887A read), L-034 (commentary/evidence fixes incl. CollectItem layout). TK-006 filed. Decision: one narrow disassembly -> commentary cycle, then final editorial audit. Handoff analysis/handoffs/round-04-redirect.md.
- Round 4 / redirect (r04-a) — DONE. Ready L-032 (bank6 $825F-$840F role correction: item 2x2 tiles + L1 tile strips), L-033 (bank5 L-028 boundary off-by-2 fix), L-034 (comment/evidence fixes). TK-006 recorded. Decision: narrow cycle. Round 5 / phase: disassembly — STARTED (input pass-004).

## Round 5 disassembly — pass-005 (2026-12-07)
ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Space | Physical range | Code bytes | Data bytes | Unknown |
|---|---|---|---|---|
| iNES header | 0x00000-0x0000F | 0 | 16 | 0 |
| PRG bank 0 | 0x00010-0x0400F | 0 | 16384 | 0 |
| PRG bank 1 | 0x04010-0x0800F | 0 | 16384 | 0 |
| PRG bank 2 | 0x08010-0x0C00F | 0 | 16384 | 0 |
| PRG bank 3 | 0x0C010-0x1000F | 1583 | 14801 | 0 |
| PRG bank 4 | 0x10010-0x1400F | 9438 | 6946 | 0 |
| PRG bank 5 | 0x14010-0x1800F | 188 | 16196 | 0 |
| PRG bank 6 | 0x18010-0x1C00F | 482 | 15902 | 0 |
| PRG bank 7 (fixed) | 0x1C010-0x2000F | 15004 | 1380 | 0 |
| Total | | 26695 | 104393 | 0 |

- Input: pass-004 map / commentary-005; handoff round-04-redirect.md. Narrow pass. Script
  traces/round-05/scripts/apply_pass005.py (output apply_pass005.out); changed regions traces/round-05/changed_regions.tsv.
- L-032 verified/applied: bank-6 region 2546 -> 16 regions (item tile-quad tables 0.9, L1 strip rows 0.9 with artificial
  read observation stated as artificial, generic no-known-reader residue 0.8; wrong descriptor-list evidence corrected).
- L-033 verified/applied: bank-5 regions 3316-3319 realigned (Hit28SpotsLevel0 $887A, Hit28SpotsOther $8888; 2-byte
  generic words $8878/$8886).
- L-034 map part applied (region 2437 split into 5; label Bank6_Entry8029 -> LevelIntroScreen); commentary part ready.
- Regions 1040 -> 1059. Byte kinds unchanged (no Code/Data change).
- Verification: map.validate ok; checkpoint pass-005 ok=true, byte_identical=true, map sha256
  efe730a67d78cb74eb7a173706dfec00da04b5acadc9688705574ce84f099491 (analysis/pass-005-verification.json,
  maps/pass-005.json, generated/pass-005). maps/current.json identical to pass-005. input/game.nes unchanged (sha256 636a3110...).
- Toolkit: no toolkit issues found this pass (analysis/toolkit-issues.md unchanged; TK-006 from r04-a stands).
- Status: every byte classified; ROM not declared complete — commentary for the changed regions (L-032/L-033/L-034 text)
  and the final editorial audit remain.
- Round 5 / disassembly — DONE. Checkpoint pass-005 byte_identical. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Consumed L-032, L-033 (verified/applied), L-034 (map part; commentary part ready). Handoff analysis/handoffs/round-05-disassembly.md
- Round 5 / disassembly — DONE (printed to user). Round 5 / phase: commentary — next (input pass-005).
- Round 5 / disassembly — DONE. Checkpoint pass-005 byte_identical. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown) — printed to user. Consumed L-032, L-033, L-034(map part). Handoff analysis/handoffs/round-05-disassembly.md. Round 5 / phase: commentary — STARTED (input pass-005).
- Round 5 / commentary — DONE. Checkpoint commentary-006 byte_identical (map = pass-005, 100.00% classified, 0 unknown). Covered: yes. L-034 applied; bank-5 item/map record labels; 177 local labels renamed. Handoff analysis/handoffs/round-05-commentary.md
- Round 5 / commentary — DONE (gate met). Checkpoint commentary-006 byte_identical; round-4 commentary preserved analysis/round-4/commentary/. Remaining editorial: ~210 exact-mechanics local labels, range-only docs in large structures. Question: level-5 map list terminator (bank5 $A245). Handoff analysis/handoffs/round-05-commentary.md. Round 5 / phase: redirect — STARTED.
- Round 5 / redirect (r05-a) — DONE. Input commentary-006 (map pass-005, 100.00%, 0 unknown). $A245 level-5 list end resolved (read by FindHitRecord, never-matching record; artificial boss-room watch). Added L-035 (editorial evidence/doc), L-036 (natural 2-player fetches in 4 Static regions); L-034 verified. Decision: one narrow text/provenance-only disassembly→commentary cycle (or absorb in final audit), then final editorial audit; terminal rejection review in analysis/handoffs/round-05-redirect.md.
- Round 5 / redirect (r05-a) — DONE. Ready L-035 (text/evidence fixes, 25 stale map notes, level-5 list comment), L-036 (2-player natural provenance, 4 regions). Coordinator inspected compact rejection review (handoffs/round-05-redirect.md §Rejection review): sound, no corrected inference returned. Decision: narrow text/evidence cycle then final audit. Round 6 / phase: disassembly — STARTED (input pass-005).

## Round 6 disassembly — pass-006 (2026-12-07)
ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Space | Physical range | Code bytes | Data bytes | Unknown |
|---|---|---|---|---|
| iNES header | 0x00000-0x0000F | 0 | 16 | 0 |
| PRG bank 0 | 0x00010-0x0400F | 0 | 16384 | 0 |
| PRG bank 1 | 0x04010-0x0800F | 0 | 16384 | 0 |
| PRG bank 2 | 0x08010-0x0C00F | 0 | 16384 | 0 |
| PRG bank 3 | 0x0C010-0x1000F | 1583 | 14801 | 0 |
| PRG bank 4 | 0x10010-0x1400F | 9438 | 6946 | 0 |
| PRG bank 5 | 0x14010-0x1800F | 188 | 16196 | 0 |
| PRG bank 6 | 0x18010-0x1C00F | 482 | 15902 | 0 |
| PRG bank 7 (fixed) | 0x1C010-0x2000F | 15004 | 1380 | 0 |
| Total | | 26695 | 104393 | 0 |

- Input: pass-005 map; handoff round-05-redirect.md. Narrow text/provenance pass. Script traces/round-06/scripts/apply_pass006.py
  (output apply_pass006.out); changed regions traces/round-06/changed_regions.tsv; counts traces/round-06/counts.out.
- L-035 verified/applied (map part): 25 region evidence texts now cite the source-documented consumers/layouts ("[L-035] ...",
  old text kept as "Previously:"), checked against commentary-006 labels and ROM bytes (dump_l035.out, label_bytes.out,
  music_check.out). Region 2521 evidence gains the $A245 level-5 list-end finding (artificial read watch stated as artificial).
  The MapRecordsL5 source doc sentence remains for commentary. Lead range phys corrected: $A245 = 90709.
- L-036 verified/applied: natural two-player routes replayed (main + music variants, identical to r05-a); 68 bytes in regions
  2786/2842/2844/2846 Static -> Observed (natural), regions split at instruction boundaries (1059 -> 1062 regions). Code
  provenance now Observed 22126 / Static 4569 bytes.
- Byte kinds unchanged. Verification: map.validate ok; checkpoint pass-006 ok=true, byte_identical=true, map sha256
  cc21b1249dc835b5a45ec3bb7f5828420e875b84727b45d35185f4e29f569194 (analysis/pass-006-verification.json). maps/current.json
  identical to pass-006. input/game.nes unchanged (sha256 636a3110...).
- Toolkit: no toolkit issues found this pass (analysis/toolkit-issues.md unchanged).
- Status: every byte classified; ROM not declared complete — commentary for MapRecordsL5 doc + final editorial audit remain.
- Round 6 / disassembly — DONE. Checkpoint pass-006 byte_identical. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Consumed L-035 (map part), L-036 (verified/applied). Handoff analysis/handoffs/round-06-disassembly.md
- Round 6 / disassembly — DONE. Checkpoint pass-006 byte_identical. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown) — printed to user. Consumed L-035 (map part), L-036. Handoff analysis/handoffs/round-06-disassembly.md. Round 6 / phase: commentary — STARTED (input pass-006).
- Round 6 / commentary — DONE. Checkpoint commentary-007 byte_identical (map = pass-006). Covered: yes. L-035 source fix + L-036 provenance applied; state graph/frame records/checkpoint/CHR lists labelled. Handoff analysis/handoffs/round-06-commentary.md
- Round 6 / commentary — DONE (gate met). Checkpoint commentary-007 byte_identical; round-5 commentary preserved analysis/round-5/commentary/. Remaining editorial: ~200 conventional mechanical local labels, range-only docs for sprite pieces/BG frame tiles/CHR internals, 2 commented raw RAM operands. No new questions. Round 6 / phase: redirect — STARTED.
- Round 6 / redirect r06-a — DONE. Input commentary-007 (map pass-006), 100.00% classified, 0 unknown. Format/bounds consistency check: no boundary/kind issue. Ready: L-037 (low, annotation/editorial: stale 3123-3127 text, owners for 0.7-conf windows 3128/3129). Decision: absorb into final editorial audit (or one narrow annotation-only pass), then acceptance. Handoff analysis/handoffs/round-06-redirect.md
- Round 6 / redirect (r06-a) — DONE. Consistency check of new record formats vs bounds: no boundary/kind issue. Ready L-037 (annotation/confidence text only, regions 3123-3129). Decision: no further research; narrow annotation pass then final editorial audit/acceptance. Round 7 / phase: disassembly (annotation-only, L-037) — STARTED (input pass-006).

## Round 7 disassembly — pass-007 (annotation-only, L-037 map part)
ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Range | Physical | Code | Data | Unknown |
|---|---|---|---|---|
| iNES header | 0x00000-0x0000F | 0 | 16 | 0 |
| PRG bank 0 | 0x00010-0x0400F | 0 | 16384 | 0 |
| PRG bank 1 | 0x04010-0x0800F | 0 | 16384 | 0 |
| PRG bank 2 | 0x08010-0x0C00F | 0 | 16384 | 0 |
| PRG bank 3 | 0x0C010-0x1000F | 1583 | 14801 | 0 |
| PRG bank 4 | 0x10010-0x1400F | 9438 | 6946 | 0 |
| PRG bank 5 | 0x14010-0x1800F | 188 | 16196 | 0 |
| PRG bank 6 | 0x18010-0x1C00F | 482 | 15902 | 0 |
| PRG bank 7 (fixed) | 0x1C010-0x2000F | 15004 | 1380 | 0 |
| Total | | 26695 | 104393 | 0 |

- L-037 map part verified/applied (traces/round-07/scripts/apply_pass007.py): evidence text of regions 3123-3127 (single $FF), 3129
  (owner lists/roots, confidence 0.7->0.9), 3128 (unrooted owner states $B07B/$B081, 0.7->0.8). No bound/kind/provenance change.
- Verification: map validate ok; checkpoint pass-007 ok=true, byte_identical=true, map sha256 cdcfc3c9...800b3
  (analysis/pass-007-verification.json); maps/current.json = pass-007; input/game.nes unchanged (636a3110...).
- Toolkit: no toolkit issues found this pass (analysis/toolkit-issues.md unchanged).
- Status: every byte classified; ROM not declared complete — L-037 commentary part + final editorial audit remain.
- Round 7 / disassembly — DONE. Handoff analysis/handoffs/round-07-disassembly.md
- Round 7 / disassembly (annotation-only) — DONE. Checkpoint pass-007 byte_identical. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown) — printed to user. L-037 map part applied. Next: final acceptance (commentary refresh to pass-007 + final editorial audit + verification) — STARTED.
- Final acceptance — DONE. Commentary refreshed to pass-007 (round-6 commentary preserved at analysis/round-6/commentary/), L-037 commentary part applied, final editorial audit recorded; commentary.py audit PASSED (1062 entries, 1808 units, byte_identical). Checkpoint final-001 byte_identical (map = pass-007); map validate ok. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). All whole-ROM completion criteria met. Toolkit: no new issues. Handoff analysis/handoffs/final-acceptance.md

## Coordinator terminal handoff (2026-12-07)

- Final acceptance — DONE. Checkpoint final-001 (analysis/final-001-verification.json: ok, byte_identical; map = pass-007 = maps/current.json; map validate ok). `commentary.py audit`: ok, byte_identical, 1062 regions / 1808 units reviewed, editorial_audit true (re-run by coordinator). input/game.nes sha256 unchanged.
- ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Code 26695 B (10516 natural Observed, 11610 artificial-scenario Observed, 4569 Static); data 104393 B. Execution coverage is reported separately from classification (see analysis/handoffs/final-acceptance.md).
- Workflow terminal state: whole-ROM classification complete per final-acceptance criteria; residual semantic/reachability uncertainties documented (rejection reviews in analysis/handoffs/round-05-redirect.md and round-06-redirect.md, inspected by coordinator and judged sound).
- Archive preparation: archive-options.json written after inspecting /root/romatlas/scripts/archive.py (documents: 38 final handoffs, redirect attempt READMEs, per-round commentary progress/uncertainties history; omitted_documents: 18 byte-identical template copies of AGENTS/prompt/workflow.md under analysis/round-N/commentary/). No archive executed, no cleanup performed.
- Toolkit issues: analysis/toolkit-issues.md (TK-001..TK-006, none blocking).
