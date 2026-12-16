# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log (goal.md orchestration)

Coordinator keeps only round/phase summaries here; phase details live in
analysis/handoffs/round-NN-<phase>.md.

| Round | Phase | Status | Input checkpoint | Output checkpoint | Handoff |
|---|---|---|---|---|---|
| 1 | disassembly | done (incomplete pass; 87.63%, 32420 unknown; leads L-001..L-007 produced) | (none; baseline created) | pass-001 (byte-identical) | analysis/handoffs/round-01-disassembly.md |
| 1 | commentary | done (readability complete; verify byte-identical; audit pending) | pass-001 | commentary/source (pass-001 bytes) | analysis/handoffs/round-01-commentary.md |
| 1 | redirect | done (ready leads L-008..L-015 cover all 32420 unknown bytes; recommend new round) | pass-001 + commentary round 1 | (no map change) | analysis/handoffs/round-01-redirect.md |
| 2 | disassembly | done (L-008..L-015 verified; 100.00%, 0 unknown; classification complete, commentary/audit pending) | pass-001 | pass-003 (byte-identical) | analysis/handoffs/round-02-disassembly.md |
| 2 | commentary | done (readability complete over 100% classified ROM; verify byte-identical; final audit passed: 706 regions / 1051 units, editorial_audit reviewed) | pass-003 | commentary/source (pass-003 bytes; round-1 copy in analysis/round-1/) | analysis/handoffs/round-02-commentary.md |
| 2 | redirect | done (residual review; ready leads L-016..L-019: role/provenance/commentary corrections, no class changes; boss + ending reached via game path (artificial); recommend light round (a)) | pass-003 + commentary round 2 | (no map change) | analysis/handoffs/round-02-redirect.md |
| 3 | disassembly | done (L-016..L-019 verified, L-019 narrowed to 2071 B actually fetched; role/provenance only, 0 class changes; 100.00%, 0 unknown) | pass-003 | pass-004 (byte-identical) | analysis/handoffs/round-03-disassembly.md |
| 3 | commentary | done (readability complete over 100% classified ROM; verify byte-identical; final audit passed: 763 regions / 1101 units, editorial_audit reviewed) | pass-004 | commentary/source (pass-004 bytes; round-2 copy in analysis/round-2/) | analysis/handoffs/round-03-commentary.md |
| 3 | redirect | done (5481 = glyph misreading, nametable shows 5431; boss scene-end chain traced; ready L-020 commentary-only, 0 byte changes; recommend light commentary round (a), else terminal (c)) | pass-004 + commentary round 3 | (no map change) | analysis/handoffs/round-03-redirect.md |
| 4 | commentary | done (L-020 applied, commentary only; verify byte-identical; audit passed: 763 regions / 1101 units, editorial_audit reviewed) | pass-004 | commentary/source (pass-004 bytes) | analysis/handoffs/round-04-commentary.md |

## Round 1 disassembly pass (2026-12-08)

ROM classification: 87.63% (229740 / 262160 bytes classified; 32420 bytes unknown).

- Baseline: `python3 run.py inspect`; `python3 run.py baseline` -> maps/baseline.json,
  generated/baseline, analysis/baseline-verification.json (byte_identical true; raw only).
- Checkpoint: **pass-001** (maps/pass-001.json, generated/pass-001,
  analysis/pass-001-verification.json): map validate ok, generate ok, verify ok=true,
  byte_identical=true, map_sha256 7600adb0fe271f7347aa1259aeea090bd18fb28ba1fd06229abf52489df96471.
- Internal store analysis/state.json (669 regions) and maps/current.json saved/exported; map.validate ok.
- Totals: Code 29372 (observed-provenance regions 15240 bytes, static-only 14132), Data 58175,
  Padding 11121, Image (CHR) 131072, Unknown 32420.
- Execution coverage (separate metric): 7564 unique observed ROM instruction starts.

Per-bank bytes (file segments; Code / Data / Padding / Image / Unknown):

| Segment | Size | Code | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| header | 16 | 0 | 16 | 0 | 0 | 0 |
| PRG 8K 00 ($8000 16K b0) | 8192 | 561 | 7631 | 0 | 0 | 0 |
| PRG 8K 01 ($A000 16K b0) | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG 8K 02 ($8000 16K b1) | 8192 | 568 | 588 | 0 | 0 | 7036 |
| PRG 8K 03 ($A000 16K b1) | 8192 | 0 | 0 | 1948 | 0 | 6244 |
| PRG 8K 04 ($8000 16K b2) | 8192 | 2344 | 5728 | 0 | 0 | 120 |
| PRG 8K 05 ($A000 16K b2) | 8192 | 0 | 0 | 1948 | 0 | 6244 |
| PRG 8K 06 ($8000 16K b3) | 8192 | 2810 | 5381 | 0 | 0 | 1 |
| PRG 8K 07 ($A000 16K b3) | 8192 | 0 | 0 | 1948 | 0 | 6244 |
| PRG 8K 08 ($8000 16K b4) | 8192 | 6822 | 1166 | 0 | 0 | 204 |
| PRG 8K 09 ($A000 16K b4) | 8192 | 2154 | 4030 | 1948 | 0 | 60 |
| PRG 8K 10 ($8000 16K b5) | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG 8K 11 ($A000 16K b5) | 8192 | 0 | 0 | 1948 | 0 | 6244 |
| PRG 8K 12 ($8000 16K b6) | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG 8K 13 ($A000 16K b6) | 8192 | 0 | 7278 | 914 | 0 | 0 |
| PRG 8K 14 ($C000 fixed) | 8192 | 7746 | 442 | 0 | 0 | 4 |
| PRG 8K 15 ($E000 fixed) | 8192 | 6367 | 1339 | 467 | 0 | 19 |
| CHR ROM | 131072 | 0 | 0 | 0 | 131072 | 0 |

- Leads consumed: none (leads.json was empty). Leads produced: L-001..L-007 (analysis/leads.json).
- Scenarios: S-001..S-008 (analysis/scenarios.json): title, stage 1, all 29 scenes via $84
  patch, game over/password display, ending credits via $B6=3, password menu (attempted).
- Status: **incomplete** (32420 unknown bytes). Details: analysis/investigation.md,
  handoff analysis/handoffs/round-01-disassembly.md.
- Toolkit findings (analysis/toolkit-issues.md): 1 confirmed bug (TK-001 NES emulator.input
  ignores button/pressed), 2 missing features (TK-002 MMC1 discovery stops at every JSR,
  TK-003 no ROM data-read aggregate). No blockers.

## Round 1 commentary (2026-12-08)

- Prepared commentary/ from pass-001; all 690 review entries reviewed (986 units);
  source generated by tools/cmt/gen.py from commentary/notes/*.txt.
- `commentary.py verify`: ok, byte_identical true; reading copy refreshed. Audit not run.
- Classification unchanged (87.63%, 32420 unknown). Corrections: $D0 = ReturnBank,
  PlayerForm 0 = dino / 1 = on foot, $A3 = BossDefeated. Passwords/cheat codes decoded.
- Redirect questions RQ-1..RQ-5 (L-001..L-004, L-007) in analysis/handoffs/round-01-commentary.md.
- Toolkit: TK-004 added (missing Unknown headers in generated source); no blockers.

## Round 1 redirect (2026-12-08, attempt r01-a)

- Input pass-001; no map/source changes. Research in analysis/redirect/r01-a/ (ledger.json = exact
  unknown complement, 32420 B, every range dispositioned).
- Ready leads L-008..L-015 (analysis/leads.json); L-001..L-005 superseded, L-007 partially verified.
  Main finding: 28162 B are build-leftover duplicate images (L-011); the rest are consumer-anchored
  sound data (L-010), ending screens (L-009, all bytes observed read via password 9425), weapon-icon/
  hitbox records (L-013), sound command handlers (L-008), small code fragments (L-014/L-015) and the
  hidden-item tables (L-012).
- Gameplay: passwords 5431/6425/9425 confirmed with natural inputs (S-009, S-010); sound test S-011.
- Recommendation: run disassembly/commentary/redirect round 2 with L-008..L-015. No toolkit issues found.

## Round 2 disassembly pass (2026-12-08)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Input pass-001 (map sha256 7600adb0...), state restored with map.load (669 regions, no
  existing classification changed). Baseline not recreated.
- Leads consumed: L-008, L-009, L-010, L-011, L-012, L-013, L-014, L-015 - all **verified**
  (independent re-checks recorded in analysis/leads.json attempts; none rejected or narrowed).
  Leads produced: none. 37 new regions (tools/r02_annotate.py), 706 regions total.
- Added: Code +392 (L-008 104, L-014 265, L-015 23), Data +32028 (L-008 table 16, L-009 1335,
  L-010 1936, L-011 28162, L-012 116, L-013 463).
- Totals: Code 29764, Data 90203, Padding 11121, Image (CHR) 131072, Unknown 0.
- Runtime (S-012, natural inputs, password 1965 sound test): SndCmd_SetPeriod $856C-$859D observed
  for sfx 17/24 (traces/round02-sndtest.json) -> region provenance Observed. $85B0 (F6) not observed
  in 900 frames of track 1; static only. All L-014/L-015 code is static, reachability unknown.
- Checkpoints: **pass-002** (map sha256 4d70794c..., all 37 regions) and **pass-003** (map sha256
  f5249e70f7f79e0408b6ee27ad237abc3a3adccf5b25b68326739cf1ebd13923; adds the Observed upgrade).
  Both: map validate ok, generate ok, verify ok=true, byte_identical=true
  (analysis/pass-002-verification.json, analysis/pass-003-verification.json).
  analysis/state.json saved, maps/current.json exported (= maps/pass-003.json), map.validate ok.

Per-bank bytes (Code / Data / Padding / Image / Unknown):

| Segment | Size | Code | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| header | 16 | 0 | 16 | 0 | 0 | 0 |
| PRG 8K 00 | 8192 | 561 | 7631 | 0 | 0 | 0 |
| PRG 8K 01 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG 8K 02 | 8192 | 568 | 7624 | 0 | 0 | 0 |
| PRG 8K 03 | 8192 | 0 | 6244 | 1948 | 0 | 0 |
| PRG 8K 04 | 8192 | 2448 | 5744 | 0 | 0 | 0 |
| PRG 8K 05 | 8192 | 0 | 6244 | 1948 | 0 | 0 |
| PRG 8K 06 | 8192 | 2811 | 5381 | 0 | 0 | 0 |
| PRG 8K 07 | 8192 | 0 | 6244 | 1948 | 0 | 0 |
| PRG 8K 08 | 8192 | 7026 | 1166 | 0 | 0 | 0 |
| PRG 8K 09 | 8192 | 2214 | 4030 | 1948 | 0 | 0 |
| PRG 8K 10 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG 8K 11 | 8192 | 0 | 6244 | 1948 | 0 | 0 |
| PRG 8K 12 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG 8K 13 | 8192 | 0 | 7278 | 914 | 0 | 0 |
| PRG 8K 14 | 8192 | 7750 | 442 | 0 | 0 | 0 |
| PRG 8K 15 | 8192 | 6386 | 1339 | 467 | 0 | 0 |
| CHR ROM | 131072 | 0 | 0 | 0 | 131072 | 0 |

- Status: whole-ROM structural classification complete (0 unknown); commentary for the 37 new
  regions and audit not yet done, so the project is not finished. Lowest-confidence claims: 6 lone
  RTS bytes + $C75C/$DF7F (0.7, terminator-idiom argument), SaveObjTemps/RestoreObjTemps (0.75).
- Toolkit: no new toolkit issues found this pass (existing TK-001..TK-004 in
  analysis/toolkit-issues.md). Local note: tools/rpcd.py serves one client connection at a time,
  so a concurrent script blocks until the other disconnects (local tool, not toolkit).

## Round 2 commentary (2026-12-08) - final editorial acceptance

- Map changed since round 1 (7600adb0 -> f5249e70): previous commentary preserved under
  analysis/round-1/ (commentary/, tools-cmt/, label maps); fresh baseline prepared from pass-003
  (706 scaffold entries) and round-1 names/comments carried by physical key via tools/cmt/gen.py.
- Commented all 37 new regions, applied the redirect extent fixes (SfxHeaderPtrs 26 words +
  SilenceTrackHeader/SilenceStream, envelope tables split from SoundStreams, HitboxListPtrs 34
  words), replaced stale unknown-range notes, commented the bank-4 state-handler backlog (122
  handlers) and remaining uncommented tables/entries, symbolised remaining ROM pointer operands.
- `commentary.py verify`: byte_identical true. `commentary.py audit`: ok (706 reviewed regions,
  1051 reviewed units, editorial_audit reviewed); reading copy refreshed (commentary/audit.json).
- Classification unchanged (100.00%, 0 unknown). Semantic unknowns: commentary/uncertainties.md.
  Handoff: analysis/handoffs/round-02-commentary.md. No new toolkit issues.

## Round 2 redirect (2026-12-08, attempt r02-a)

- Input pass-003 (100.00%; verify byte-identical for generated/pass-003 and commentary/source). No
  map/source/state changes; research in analysis/redirect/r02-a/.
- Ready leads (all low priority, 0 class changes): L-016 bank 0 = older bank-1 build + stale CHR ROM
  copy ($84F1-$BFFF == CHR $84F1-$BFFF; fixes wrong commentary), L-017 $F6 SndCmd_SetTimer observed
  (sound test track 1, ~1560 frames), L-018 exact framing of the unreached sound streams, L-019 32
  Static code regions observed in the boss/ending route. L-007 verified.
- Low-confidence code claims (lone RTS, $C75C, $DF7F, Save/RestoreObjTemps) challenged: no data
  consumer or pointer found (xref_low.json); unchanged.
- Gameplay: S-007 boss defeat -> stage 2 and S-014 final boss -> ending credits, both through the
  game's own transitions with RAM patches (room select, DemoScript arm, boss health); S-013 $F6.
- Recommendation (a): light disassembly/commentary round for L-016..L-019; otherwise terminal.
  No new toolkit issues.

## Round 3 disassembly pass (2026-12-08)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Input: pass-003 (map sha256 f5249e70...). State was restored with map.load (706 regions) and
  existing classifications were preserved. The baseline was not recreated. Output: 763 regions.
- Leads consumed: L-016, L-017 and L-018 **verified**; L-019 **verified (narrowed)**. Details are in
  the analysis/leads.json attempts and the round-3 section of analysis/investigation.md.
  - **L-016:** Region 581 was split at the exact bounds into B0_HiddenItemCountPtrs, B0_HiddenItemListPtrs
    and StaleCopy_Bank0; region 582 is now StaleCopy_Bank0Hi. Bank 0 holds an older build of bank 1,
    and $84F1-$BFFF is a byte copy of CHR $84F1-$BFFF. All of it remains Data.
  - **L-017:** SndCmd_SetTimer ($85B0, 32 B) changed from Static to Observed, from natural inputs in
    the 1965 sound test.
  - **L-018:** Regions 595 and 682 were split. The unreferenced streams are UnrefSndSub1-3
    ($8FCA-$9027, 94 B) and UnrefSndStream ($A590-$A5B2, 35 B). They remain Data.
  - **L-019:** 32 Static code regions were re-checked against replayed fetch sets
    (traces/round03-cover-s29.json and -s5.json, which reproduce r02-a exactly). 9 regions are now
    Observed in place. 23 regions were split at instruction boundaries into 81 pieces. Result:
    2071 B are Observed (artificial, RAM-patched boss/ending route) and 1352 B are still Static.
- Byte classes are unchanged: 0 bytes changed kind relative to pass-003. Totals: Code 29764,
  Data 90203, Padding 11121, Image 131072, Unknown 0.
- Observed-provenance code grew from 15292 to 17395 B (+32 natural, +2071 artificial scenario).
- Checkpoint **pass-004** (maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json):
  map validate ok, generate ok, verify ok=true, byte_identical=true, map sha256
  50f3236aa1384394d01638305301b51e79be605a3d6ae8948144b400345d838d.
  analysis/state.json was saved, and maps/current.json was exported (identical to maps/pass-004.json).
- Scripts: tools/r03_cover.py, tools/r03_observed.py, tools/r03_annotate.py. Split record:
  traces/round03-observed-splits.json.

Per-bank bytes (Code / Data / Padding / Image / Unknown), unchanged from round 2:

| Segment | Size | Code | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| header | 16 | 0 | 16 | 0 | 0 | 0 |
| PRG 8K 00 | 8192 | 561 | 7631 | 0 | 0 | 0 |
| PRG 8K 01 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG 8K 02 | 8192 | 568 | 7624 | 0 | 0 | 0 |
| PRG 8K 03 | 8192 | 0 | 6244 | 1948 | 0 | 0 |
| PRG 8K 04 | 8192 | 2448 | 5744 | 0 | 0 | 0 |
| PRG 8K 05 | 8192 | 0 | 6244 | 1948 | 0 | 0 |
| PRG 8K 06 | 8192 | 2811 | 5381 | 0 | 0 | 0 |
| PRG 8K 07 | 8192 | 0 | 6244 | 1948 | 0 | 0 |
| PRG 8K 08 | 8192 | 7026 | 1166 | 0 | 0 | 0 |
| PRG 8K 09 | 8192 | 2214 | 4030 | 1948 | 0 | 0 |
| PRG 8K 10 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG 8K 11 | 8192 | 0 | 6244 | 1948 | 0 | 0 |
| PRG 8K 12 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG 8K 13 | 8192 | 0 | 7278 | 914 | 0 | 0 |
| PRG 8K 14 | 8192 | 7750 | 442 | 0 | 0 | 0 |
| PRG 8K 15 | 8192 | 6386 | 1339 | 467 | 0 | 0 |
| CHR ROM | 131072 | 0 | 0 | 0 | 131072 | 0 |

- Status: whole-ROM structural classification is complete. Commentary must be updated for the new
  labels and splits (see the handoff), so the project is not finished.
- Toolkit: no new toolkit issues found (TK-001..TK-004 are unchanged; see analysis/toolkit-issues.md).

## Round 3 commentary (2026-12-08)

- Round-2 commentary preserved in analysis/round-2/; fresh baseline from pass-004 (763 entries);
  notes carried by physical key. Fixed bank-0 notes (older build of bank 1 + stale CHR copy),
  $F6 now observed, unreferenced sound streams framed, SceneEndHandlers/StageClearScreen
  comments corrected, ChannelRoutines symbolised. Split regions needed no relabelling.
- verify byte_identical true; audit ok (763 regions, 1101 units, editorial reviewed);
  reading copy refreshed. Details: analysis/handoffs/round-03-commentary.md.

## Round 3 redirect (2026-12-08, attempt r03-a)

- The stage-clear PASS WORD shows nametable tiles 6,5,4,2, which decode to 5431; the earlier
  "5481" reading came from the shape of the digit-3 glyph. The scene-end chain after a boss defeat
  was traced (analysis/redirect/r03-a/scene_end_s5.json, traces/round03-cover-s29.json):
  - CheckExitZone increments SceneIndex once more when BossDefeated is set.
  - The $1E test in BossSceneEnd is true only on the final route.
  - StageIntroEnd has a second caller at CheckWarpZones $E6FC.
- Lead L-020 is ready. It is commentary only; no byte changes class. No classification error was
  found. Rejection review: analysis/handoffs/round-03-redirect.md. Map, state, commentary and ROM
  are unchanged, and verify is still byte-identical.

## Round 4 commentary (2026-12-08)

- Map unchanged (pass-004), so the round-3 commentary was resumed. L-020 was applied through
  commentary/notes/f3_e100.txt + tools/cmt/gen.py: the double SceneIndex increment after a boss,
  the $1D/$1E tests, the second StageIntroEnd caller (the jsr is at $E700; the lead's $E6FC is
  the bit-7 test before it) and the statically unselectable handler entries. The stage-clear
  password 5431 note was added and the uncertainties.md item closed.
- verify byte-identical; reading copy refreshed; audit ok (763/1101). Details:
  analysis/handoffs/round-04-commentary.md.

## Coordinator terminal handoff (2026-12-08)

Workflow state: **terminal — whole-ROM classification and final editorial acceptance reached**
(goal.md documented terminal handoff). Not archived; no cleanup performed.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
(Code 29764, Data 90203, Padding 11121, Image/CHR 131072; 763 regions, no overlaps/gaps;
recomputed by coordinator from maps/current.json.)

- Final checkpoint: pass-004 (maps/pass-004.json == maps/current.json, generated/pass-004,
  analysis/pass-004-verification.json: ok, byte_identical). `romatlas store validate` and
  `map validate` ok. input/game.nes sha256 unchanged.
- Commentary: commentary/source/game.asm (generated from commentary/notes via tools/cmt/gen.py),
  reading copy commentary/reading-after.asm. `commentary.py verify` byte-identical; `commentary.py audit`
  ok: 763 regions / 1101 units reviewed, editorial_audit true (after round-4 L-020 fix).
  Unresolved meaning-level items with explicit uncertainty: commentary/uncertainties.md.
- Leads: L-001..L-020 all resolved (verified/superseded/done) in analysis/leads.json; no open ready leads.
- Rejection review: analysis/handoffs/round-03-redirect.md (coordinator inspected: remaining residuals are
  meaning-only, reachability/provenance-only or unrecoverable-intent; none has classification bearing).
  Reused from round-02-redirect.md where premises unchanged.
- Gameplay: checklist analysis/scenarios.json; boss defeat and ending visited via game transitions after
  RAM-patched scene entry; passwords verified. Fully unpatched playthrough deferred (reachability only).
- Toolkit issues: analysis/toolkit-issues.md (TK-001..TK-004; none blocking; toolkit unmodified).
- Archive document selection: archive-options.json (handoffs + preserved round-1/round-2 commentary
  progress/uncertainties selected; generated commentary boilerplate copies under analysis/round-N/ omitted).
