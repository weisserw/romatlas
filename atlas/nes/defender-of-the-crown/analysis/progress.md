# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log

ROM: input/game.nes (NES, mapper 1 / MMC1, 256 KiB PRG, CHR-RAM, 262160 bytes total).

| Round | Phase | Status | Input checkpoint | Output checkpoint | Handoff | Notes |
|---|---|---|---|---|---|---|
| 1 | disassembly | completed 2026-12-03 (incomplete ROM) | baseline (verified byte-identical) | pass-001 (verified ok, byte-identical) | analysis/handoffs/round-1-disassembly.md | 77.26% classified; leads L-001..L-007 |
| 1 | commentary | completed 2026-12-03 (readability gate complete) | pass-001 | pass-001 (no map change; commentary/source verified ok, byte-identical) | analysis/handoffs/round-1-commentary.md | all classified source commented; 350 routines, ~200 RAM symbols; reading copy commentary/reading-after.asm; redirect questions Q-1..Q-4 |
| 1 | redirect | completed 2026-12-03 (attempt r1-a1) | pass-001 + commentary round 1 | pass-001 (no map change) | analysis/handoffs/round-1-redirect.md | ready L-008..L-013 (52658 B proposed + 6363 B generic candidates; 591 B retained, L-014); L-001..L-005 superseded, L-006 verified; siege/field battle/all endings visited (artificial); recommendation: another round justified |
| 2 | disassembly | completed 2026-12-03 (incomplete ROM) | pass-001 | pass-003 (verified ok, byte-identical; intermediate pass-002) | analysis/handoffs/round-2-disassembly.md | 99.86% classified (361 B unknown); L-008..L-013 verified+annotated (59021 B); L-014 narrowed (230 B data, 361 B retained); no new leads |
| 2 | commentary | completed 2026-12-03 (readability gate complete) | pass-003 | pass-003 (no map change; round-1 commentary preserved at analysis/round-1/commentary; fresh baseline; commentary/source verified ok, byte-identical) | analysis/handoffs/round-2-commentary.md | all classified source incl. round-2 music/shape/scene/generic regions commented; 369 routines, 21 consumer tables named, OBJF/BTN/TERR constants, mechanical branch labels 573->246; battle-side names corrected (Attacker/Defender), redirect corrections applied; notes for all 361 unknown bytes; redirect questions Q-5..Q-8; reading copy commentary/reading-after.asm |
| 2 | redirect | completed 2026-12-03 (attempt r2-a1) | pass-003 + commentary round 2 | pass-003 (no map change) | analysis/handoffs/round-2-redirect.md | L-014 re-evaluated per range: ready L-015 (209 B coherent routines incl. 28 B text), L-016 (77 B stale copies, optional), L-017 (12 B RTS idiom), L-018 (45 B data), L-019 (frame-table labels, 0 B); 18 B retained unknown with rejection review; Q-5/Q-8 answered, Q-6 partial; recommendation: another round justified |
| 3 | disassembly | completed 2026-12-03 (all bytes classified; editorial/commentary gate pending) | pass-003 | pass-005 (verified ok, byte-identical, map sha256 0201ad25...; pass-004 superseded by the coordinator-review correction) | analysis/handoffs/round-3-disassembly.md | 100.00% classified (0 B unknown); L-015..L-018 verified+annotated (343 B); 18 retained bytes reviewed (L-020: 12 B stale code fragments after the coordinator review, 6 B data); L-017 per-byte reasons recorded; L-019 deferred (labels only) |
| 3 | commentary | completed 2026-12-03 (readability gate complete) | pass-005 | pass-005 (no map change; round-2 commentary preserved at analysis/round-2/commentary; fresh baseline; commentary/source verified ok, byte-identical, game.asm sha256 9cebce9b...) | analysis/handoffs/round-3-commentary.md | all 36 round-3 regions named/explained (Unused_*/Stale_* conventions, no reachability claims; SndPlayEffect, SndOldSquareAlloc, Text_PressButtonToRestart, GatherBattleArmies_NeighbourArmy); L-019: 29 scene frame tables labelled; mechanical branch labels 246->0; battle-icon RAM/data symbols and ShowTerritoryScene comment corrected; 718 review entries + 551 units reviewed, editorial_audit pending; redirect questions Q-9 (frame-table extents), Q-10 (optional judgement review); reading copy commentary/reading-after.asm |
| 3 | redirect | completed 2026-12-03 (attempt r3-a1) | pass-005 + commentary round 3 | pass-005 (no map change) | analysis/handoffs/round-3-redirect.md | Q-10: no contradicting evidence (5532 observed fetches all on Code instruction starts, no mid-code data reads, all control targets valid except the 2 documented L-016 stale ones); low-confidence L-016/L-017/L-020 hold (rejection review). Q-9 answered: bank-14 siege frame tables 16 entries (observed frame 15 for each ammunition, new S-015), $9630 orphan frame-7 case, scene-0 tables are 11-entry copies of scene 1's, $AEAE 10 entries, bank 12 $9B34 and bank 10 $865F are stale copies of ShapeSet17Gfx / Picture08Screen; L-021 editorial (0 B), L-019 superseded; S-014 kept deferred; recommendation: no further classification round needed; proceed to final acceptance (editorial audit) |
| final | acceptance (commentary editorial audit) | completed 2026-12-03 (resumed after interruption) | pass-005 + commentary round 3 | pass-005 (no map change); commentary source sha256 7bb7c33a... | analysis/handoffs/final-acceptance.md | audit ok/byte-identical, 718/718 regions + 751/751 units reviewed, editorial_audit reviewed; L-021 applied; stale copies, label extents, names, aliases fixed |

## Round 1 disassembly pass (2026-12-03)

ROM classification: 77.26% (202548 / 262160 bytes classified; 59612 bytes unknown).

- Status: incomplete (59612 bytes unknown). Baseline created and verified byte-identical
  (analysis/baseline-verification.json). Checkpoint pass-001: maps/pass-001.json,
  generated/pass-001, analysis/pass-001-verification.json (ok=true, byte_identical=true).
- Internal map: analysis/state.json (489 regions: 366 Code, 64 Data, 59 Text; provenance
  173 Observed / 316 Static). Bytes: Code Observed 8950, Code Static 7730, Text Static 8888,
  Data Static 176980 (incl. 16-byte iNES header).
- Execution coverage (separate metric): 4314 unique observed opcode addresses
  (9117 address/bank contexts) in traces/round1/observed-contexts.json.
- Evidence: static recursive descent from vectors with explicit bank context (own traversal,
  analysis/scripts/round1/, re-validated by toolkit map.annotate/validate); observed fetches
  from traced scenarios S-001..S-007; picture tables with consumer-defined extents confirmed by
  a ROM data-read stream; consumer-indexed fixed-bank tables. Details: analysis/investigation.md.
- Toolkit findings: 2 (TI-001 confirmed bug: NES emulator.input ignores button/pressed;
  TI-002 missing feature/performance: tracing slows NES stepping ~12x). No blockers.
  See analysis/toolkit-issues.md.

Per-bank counts (8K banks; header 16 bytes classified separately):

```
ROM classification: 77.26% (202548 / 262160 bytes classified; 59612 bytes unknown).
header classified
8K bank | code | data+text (text) | unknown
 0 (16K  0 lo) |     0 |  8192 (0) |     0
 1 (16K  0 hi) |     0 |  8192 (0) |     0
 2 (16K  1 lo) |     0 |  8192 (0) |     0
 3 (16K  1 hi) |     0 |  8192 (0) |     0
 4 (16K  2 lo) |     0 |  8192 (0) |     0
 5 (16K  2 hi) |     0 |  8192 (0) |     0
 6 (16K  3 lo) |     0 |  8192 (0) |     0
 7 (16K  3 hi) |     0 |  8192 (0) |     0
 8 (16K  4 lo) |     0 |  8192 (0) |     0
 9 (16K  4 hi) |     0 |  8192 (0) |     0
10 (16K  5 lo) |     0 |  8192 (0) |     0
11 (16K  5 hi) |     0 |  8192 (0) |     0
12 (16K  6 lo) |     0 |  8192 (0) |     0
13 (16K  6 hi) |     0 |  8192 (0) |     0
14 (16K  7 lo) |     0 |  8192 (0) |     0
15 (16K  7 hi) |     0 |  8192 (0) |     0
16 (16K  8 lo) |     0 |  8192 (0) |     0
17 (16K  8 hi) |     0 |  8192 (0) |     0
18 (16K  9 lo) |     0 |  8192 (0) |     0
19 (16K  9 hi) |     0 |  7402 (0) |   790
20 (16K 10 lo) |   173 |  6470 (492) |  1549
21 (16K 10 hi) |     0 |  3544 (0) |  4648
22 (16K 11 lo) |     0 |     0 (0) |  8192
23 (16K 11 hi) |  1234 |  1334 (1334) |  5624
24 (16K 12 lo) |   486 |  4257 (4257) |  3449
25 (16K 12 hi) |     0 |     0 (0) |  8192
26 (16K 13 lo) |   471 |  1182 (1182) |  6539
27 (16K 13 hi) |   458 |     0 (0) |  7734
28 (16K 14 lo) |  2217 |   625 (625) |  5350
29 (16K 14 hi) |   683 |   410 (410) |  7099
30 (16K 15 lo) |  5838 |  2301 (0) |    53
31 (16K 15 hi) |  5120 |  2679 (588) |   393
regions 489 Counter({'Code': 366, 'Data': 64, 'Text': 59}) Counter({'Static': 316, 'Observed': 173})
```

## Round 1 commentary (2026-12-03)

Commentary prepared from pass-001 in commentary/. Source = tools/apply.py(before + tools/ann*.txt).
Verify: ok=true, byte_identical=true. Classification unchanged (77.26%). Handoff: analysis/handoffs/round-1-commentary.md.

## Round 2 disassembly pass (2026-12-03)

ROM classification: 99.86% (261799 / 262160 bytes classified; 361 bytes unknown).

- Status: incomplete, with 361 bytes unknown (all L-014 unreferenced code-like fragments). Input pass-001 was restored
  from analysis/state.json and all existing regions were kept (489 before, 682 after).
- Checkpoints: pass-002 is an intermediate after L-008..L-013 (99.77%, 591 B unknown; maps/pass-002.json,
  analysis/pass-002-verification.json ok/byte-identical). The final is **pass-003** (maps/pass-003.json, generated/pass-003,
  analysis/pass-003-verification.json: ok=true, byte_identical=true, map sha256 87935ae1...). maps/current.json equals pass-003.
  input/game.nes sha256 is unchanged.
- Added: 59021 B from ready leads L-008..L-013, of which 336 B is Code (54 Observed + 282 Static) and the rest Data/Static.
  A further 230 B of Data comes from the narrowed L-014 review. Totals: Code 17016 B, Text 8888 B, Data 235895 B (incl. 16 B header).
  Provenance: 176 Observed / 506 Static regions.
- Verification of the leads (analysis/scripts/round2/verify_leads.py):
  - The redirect tools were re-run in a scratch copy and reproduced proposals-banks10-14.json identically.
  - Shape-set header and gfx pointers equal the fixed tables, and shape records are contiguous.
  - There are 0 overlaps with pass-001 and 0 observed opcode fetches inside the new Data.
  - No classified JSR/JMP targets the new Data.
  - Every native code run decodes cleanly, and the toolkit annotate/validate checks accepted all 193 new regions.
- Execution coverage is unchanged (no new runs). Reused: traces/round1/observed-contexts.json and traces/redirect-r1a1/captures.
- Toolkit: no new toolkit issues found in this pass. TI-001..TI-004 are unchanged and none blocks work (analysis/toolkit-issues.md).

Per-bank counts (8K banks; header 16 bytes classified separately):

```
ROM classification: 99.86% (261799 / 262160 bytes classified; 361 bytes unknown).
header classified
8K bank | code | data+text (text) | unknown
 0 (16K  0 lo) |     0 |  8192 (0) |     0
 1 (16K  0 hi) |     0 |  8192 (0) |     0
 2 (16K  1 lo) |     0 |  8192 (0) |     0
 3 (16K  1 hi) |     0 |  8192 (0) |     0
 4 (16K  2 lo) |     0 |  8192 (0) |     0
 5 (16K  2 hi) |     0 |  8192 (0) |     0
 6 (16K  3 lo) |     0 |  8192 (0) |     0
 7 (16K  3 hi) |     0 |  8192 (0) |     0
 8 (16K  4 lo) |     0 |  8192 (0) |     0
 9 (16K  4 hi) |     0 |  8192 (0) |     0
10 (16K  5 lo) |     0 |  8192 (0) |     0
11 (16K  5 hi) |     0 |  8192 (0) |     0
12 (16K  6 lo) |     0 |  8192 (0) |     0
13 (16K  6 hi) |     0 |  8192 (0) |     0
14 (16K  7 lo) |     0 |  8192 (0) |     0
15 (16K  7 hi) |     0 |  8192 (0) |     0
16 (16K  8 lo) |     0 |  8192 (0) |     0
17 (16K  8 hi) |     0 |  8192 (0) |     0
18 (16K  9 lo) |     0 |  8192 (0) |     0
19 (16K  9 hi) |     0 |  8192 (0) |     0
20 (16K 10 lo) |   173 |  8019 (492) |     0
21 (16K 10 hi) |     0 |  8192 (0) |     0
22 (16K 11 lo) |     0 |  8192 (0) |     0
23 (16K 11 hi) |  1429 |  6747 (1334) |    16
24 (16K 12 lo) |   486 |  7659 (4257) |    47
25 (16K 12 hi) |     0 |  8192 (0) |     0
26 (16K 13 lo) |   471 |  7721 (1182) |     0
27 (16K 13 hi) |   542 |  7569 (0) |    81
28 (16K 14 lo) |  2274 |  5886 (625) |    32
29 (16K 14 hi) |   683 |  7509 (410) |     0
30 (16K 15 lo) |  5838 |  2322 (0) |    32
31 (16K 15 hi) |  5120 |  2919 (588) |   153
regions 682 Counter({'Code': 375, 'Data': 248, 'Text': 59}) Counter({'Static': 506, 'Observed': 176})
```

## Round 3 disassembly pass (2026-12-03)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Status: every physical byte now has a structural classification, but this is NOT a completion claim: the
  round-3 additions still need commentary (full current-source readability/editorial gate) and the coordinator's
  review. Input pass-003 restored from analysis/state.json; all 682 existing regions kept (717 after).
- Checkpoint **pass-004**: maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json
  (ok=true, byte_identical=true, map sha256 6f8bbc1fd13b...). maps/current.json equals pass-004. input/game.nes sha256 unchanged.
- Added 361 B (all Static provenance; reachability not claimed for any of them):
  - L-015 181 B Code + 28 B Text (conf 0.6-0.75); L-016 77 B stale Code (0.5); L-017 12 B Code (0.5/0.6);
    L-018 45 B Data (0.7/0.8); L-020 (round-3 review of the 18 retained bytes) 18 B generic Data (0.4/0.5).
  - Totals now: Code 17286 B, Text 8916 B, Data 235958 B (incl. 16 B header). Provenance 176 Observed / 541 Static regions.
- Verification (analysis/scripts/round3/build_r3.py, tkdecode.py):
  - 0 overlaps with the existing map; the proposals' bytes match the ROM.
  - Every Code row decodes with official opcodes only and ends exactly at the range end, on rts/jmp or (P06b) on
    the PrintInlineText call that precedes the parsed inline string. The toolkit analysis.decode agrees for all 23 Code regions.
  - map.annotate accepted all 35 regions; map.validate ok. rom.regions reports 0 unknown gaps.
- Execution coverage unchanged (no new runs). The ranges have no caller, so gameplay cannot fetch them (scenarios.json unchanged).
- Toolkit: no new toolkit issues found in this pass; TI-001..TI-004 unchanged, none blocking (analysis/toolkit-issues.md).

Per-bank counts (8K banks; header 16 bytes classified separately; analysis/round-3-stats.txt):

```
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
header classified
8K bank | code | data+text (text) | unknown
 0 (16K  0 lo) |     0 |  8192 (0) |     0
 1 (16K  0 hi) |     0 |  8192 (0) |     0
 2 (16K  1 lo) |     0 |  8192 (0) |     0
 3 (16K  1 hi) |     0 |  8192 (0) |     0
 4 (16K  2 lo) |     0 |  8192 (0) |     0
 5 (16K  2 hi) |     0 |  8192 (0) |     0
 6 (16K  3 lo) |     0 |  8192 (0) |     0
 7 (16K  3 hi) |     0 |  8192 (0) |     0
 8 (16K  4 lo) |     0 |  8192 (0) |     0
 9 (16K  4 hi) |     0 |  8192 (0) |     0
10 (16K  5 lo) |     0 |  8192 (0) |     0
11 (16K  5 hi) |     0 |  8192 (0) |     0
12 (16K  6 lo) |     0 |  8192 (0) |     0
13 (16K  6 hi) |     0 |  8192 (0) |     0
14 (16K  7 lo) |     0 |  8192 (0) |     0
15 (16K  7 hi) |     0 |  8192 (0) |     0
16 (16K  8 lo) |     0 |  8192 (0) |     0
17 (16K  8 hi) |     0 |  8192 (0) |     0
18 (16K  9 lo) |     0 |  8192 (0) |     0
19 (16K  9 hi) |     0 |  8192 (0) |     0
20 (16K 10 lo) |   173 |  8019 (492) |     0
21 (16K 10 hi) |     0 |  8192 (0) |     0
22 (16K 11 lo) |     0 |  8192 (0) |     0
23 (16K 11 hi) |  1444 |  6748 (1334) |     0
24 (16K 12 lo) |   505 |  7687 (4285) |     0
25 (16K 12 hi) |     0 |  8192 (0) |     0
26 (16K 13 lo) |   471 |  7721 (1182) |     0
27 (16K 13 hi) |   580 |  7612 (0) |     0
28 (16K 14 lo) |  2306 |  5886 (625) |     0
29 (16K 14 hi) |   683 |  7509 (410) |     0
30 (16K 15 lo) |  5869 |  2323 (0) |     0
31 (16K 15 hi) |  5255 |  2937 (588) |     0
regions 717 Counter({'Code': 398, 'Data': 259, 'Text': 60}) Counter({'Static': 541, 'Observed': 176})
```
- 2026-12-03 coordinator: reviewed round-3 judgement calls (L-016/L-017/L-020); returned L-020 R05-R08 stale-stub Data vs L-016 Code inconsistency and L-017 per-byte justification to the round-3 disassembly worker before commentary.

### Round 3 coordinator-review correction (checkpoint pass-005)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- L-020 stale fragments were moved from Data to Static Code (conf 0.4: stale, non-functional, unreferenced), the same
  standard as L-016. The toolkit accepted code regions without a terminal instruction, and map.validate returned ok.
  - $F7ED-$F7EF jsr $C08F
  - $F871-$F874 sta $FFFD / rts
  - $F87B-$F87F lda #2 / jsr $A265
- These stay generic Data: $F799 and $F870 (orphan operand bytes), and the $00 separators $B49F, $A2CF, $A2F2, $A2F7.
- Script: analysis/scripts/round3/fix_r3b.py. The toolkit's analysis.decode confirms the three fragments' instruction
  boundaries.
- Checkpoint **pass-005**: maps/pass-005.json, generated/pass-005, analysis/pass-005-verification.json (ok=true,
  byte_identical=true, map sha256 0201ad259ab3...). maps/current.json equals pass-005; input/game.nes is unchanged.
- Totals: Code 17298 B, Text 8916 B, Data 235946 B. There are 718 regions (401 Code, 257 Data, 60 Text; 542 Static,
  176 Observed).
- Per bank, only 8K bank 31 changed: code 5267, data+text 2925, unknown 0. Full table: analysis/round-3-stats.txt.
- L-017: per-byte structural reasons were recorded (leads.json, investigation.md). None was dropped.
- 2026-12-03 21:12 coordinator: final-acceptance worker was interrupted (commentary/source/game.asm and tools/ann44_final.txt edited at 20:48, after the last verify at 20:47; no handoff written). Resuming the same phase with a new worker; pre-final commentary snapshot is at analysis/final/commentary-pre-final.

## Final acceptance and terminal handoff (2026-12-03)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Final-acceptance worker (resumed) completed: `commentary.py audit` ok=true, byte_identical=true,
  reviewed_regions 718/718, reviewed_units 751/751, editorial_audit=true (commentary/audit.json).
  Coordinator re-ran `commentary.py verify` (ok, byte-identical, game.asm sha256 7bb7c33a3bdf...),
  `romatlas map validate maps/current.json` ok, `romatlas store validate analysis/state.json` ok,
  archive.editorial_status complete=true. input/game.nes sha256 unchanged; maps/current.json = pass-005.
- Handoff: analysis/handoffs/final-acceptance.md; audit summary commentary/editorial-audit.md;
  unresolved meanings commentary/uncertainties.md; leads analysis/leads.json (L-021 consumed).
- archive-options.json written (all handoffs, redirect capture notes and preserved prior-round
  commentary progress/uncertainties selected; copied AGENTS/prompt/workflow templates omitted).
  No archive executed, nothing deleted or published, toolkit unchanged.
- Terminal state: whole-ROM workflow complete (every byte classified with evidence, annotations,
  valid maps, final commentary audit, byte-identical verification). Remaining semantic
  uncertainties (generic blocks without a known consumer, origins of stale copies, unverified
  picture names, LordRelations/vassal meaning) are documented, not hidden.
