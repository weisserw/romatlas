# Disassembly progress

Workspace initialized. Baseline and classification had not run before round 1.

## Coordinator log

Coordinator: goal.md workflow (disassembly -> commentary -> redirect), sequential phase workers.
Phase handoffs live in analysis/handoffs/round-NN-<phase>.md.

### Round 1
- Phase: disassembly — STARTED (2026-12-09). Input checkpoint: none (baseline to be created).
- Phase: disassembly — COMPLETED pass 1 (status: incomplete). Worker report below.

#### Round 1 disassembly result (pass-001)

ROM classification: 74.58% (195530 / 262160 bytes classified; 66630 bytes unknown).

- Baseline: created (maps/baseline.json, generated/baseline, analysis/baseline-verification.json; byte_identical true).
- Checkpoint: pass-001 — maps/pass-001.json (= maps/current.json), generated/pass-001,
  analysis/pass-001-verification.json: ok true, byte_identical true,
  map_sha256 f9b80360860247465567ca620fd237bfe74c688cc191543b50945475cefa87ac.
- Internal store: analysis/state.json (809 regions: 487 code, 320 data, 1 text, 1 image).
- By kind/provenance: Code Observed 19219, Code Static 8813, Data Observed 34205,
  Data Static 2205 (incl. 16-byte header), Text Static 16, Image (CHR-ROM) Static 131072.

Per-bank counts (code / data / unknown bytes):

| Region | File offset | Code | Data | Unknown |
|---|---|---|---|---|
| iNES header | 0x00000 | 0 | 16 | 0 |
| PRG bank 0 | 0x00010 | 4171 | 681 | 3340 |
| PRG bank 1 | 0x02010 | 0 | 1340 | 6852 |
| PRG bank 2 | 0x04010 | 472 | 1768 | 5952 |
| PRG bank 3 | 0x06010 | 0 | 2055 | 6137 |
| PRG bank 4 | 0x08010 | 47 | 3014 | 5131 |
| PRG bank 5 | 0x0a010 | 0 | 2837 | 5355 |
| PRG bank 6 | 0x0c010 | 0 | 3047 | 5145 |
| PRG bank 7 | 0x0e010 | 0 | 2135 | 6057 |
| PRG bank 8 | 0x10010 | 318 | 1180 | 6694 |
| PRG bank 9 | 0x12010 | 0 | 4305 | 3887 |
| PRG bank 10 | 0x14010 | 88 | 4631 | 3473 |
| PRG bank 11 | 0x16010 | 0 | 5552 | 2640 |
| PRG bank 12 | 0x18010 | 7513 | 263 | 416 |
| PRG bank 13 | 0x1a010 | 200 | 2464 | 5528 |
| PRG bank 14 (fixed $C000) | 0x1c010 | 7695 | 478 | 19 |
| PRG bank 15 (fixed $E000) | 0x1e010 | 7528 | 660 | 4 |
| CHR-ROM (16 x 8 KiB) | 0x20010 | 0 | 131072 (Image) | 0 |

- Execution coverage (separate metric): 8889 unique observed opcode addresses in ROM
  across scenarios S001-S004, S007 (analysis/scenarios.json); traces/round-01/.
- Evidence: see analysis/investigation.md (methods, data-read filtering, static roots).
- Leads: L001 verified (attract demo observed); L002-L009 produced (analysis/leads.json).
- Toolkit: 3 findings (2 confirmed bugs: TK-001 NES emulator.input ignores documented
  button/pressed; TK-002 discover budget/entrypoint parameter names; 1 missing feature:
  TK-003 MMC3 static discovery stops at every JSR). None blocking. See analysis/toolkit-issues.md.
- Status: incomplete (66630 bytes unknown). Handoff: analysis/handoffs/round-01-disassembly.md.
- Phase: disassembly — DONE (coordinator record). Output checkpoint pass-001, byte_identical true.
  ROM classification: 74.58% (195530 / 262160 bytes classified; 66630 bytes unknown).
  Leads consumed: L001 (verified). Produced: L002–L009. Handoff: analysis/handoffs/round-01-disassembly.md
- Phase: commentary — STARTED. Input checkpoint pass-001.
- Phase: commentary — DONE (coordinator accepted gate): all classified source covered, 823/823 entry points named, commentary verify byte_identical true, reading copy commentary/reading-after.asm. Depth gap (sound driver/enemy branch-level comments) deferred to final acceptance. Handoff: analysis/handoffs/round-01-commentary.md
- Phase: redirect — STARTED. Input: pass-001 + commentary handoff; open leads L002–L009 + commentary questions 1–5.
- Phase: redirect (attempt r01-a) — DONE: static parsers for level maps, music/SFX, boss handlers, palettes, demo input; ready leads L010-L018 proposing 53682 of 66630 unknown bytes (L018 extra ~3.7 KiB pending refinement); ending reached via NextRound RAM shortcut (S006), boss shortcut S005. Recommendation: new ready leads -> disassembly round 2. Handoff: analysis/handoffs/round-01-redirect.md
- Coordinator: redirect batch 1 produced ready leads L010–L017 (~53.7 KB), L018 needs refinement; supersedes L005–L007. Handoff listed concrete untried avenues (bank 2/3 story/ending read traces, bank 8 title trace, L018 format, bank 1 residuals, credits) -> redirect CONTINUED in same attempt r01-a before disassembly round 2.
- Phase: redirect continuation (attempt r01-a) — DONE: L018 animation grammar refined (9441 B), new L019 bank-3 RLE nametables/story text/templates (2432 B), L020 bank-8 title data $8000-$82F1 (754 B), L021 generic residues (252 B); ending runs to static "THE END" (no credits roll, L003 done). Combined ready batch L010–L021 = 66561 of 66630 unknown bytes (69 residual). Recommendation: disassembly round 2. Handoff: analysis/handoffs/round-01-redirect.md (Continuation).
- Coordinator: redirect r01-a continuation DONE — combined ready batch L010–L021 covers 66561/66630 unknown bytes (69 residual); L003 ending reached ("THE END", no credits within 2400 frames). Recommendation accepted: start round 2.

### Round 2
- Phase: disassembly — STARTED. Input checkpoint pass-001; leads L010–L021 (+ L002/L004/L008 ready, L009 deferred).

#### Round 2 disassembly result (pass-002)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint: pass-002 — maps/pass-002.json (= maps/current.json), generated/pass-002,
  analysis/pass-002-verification.json: ok true, byte_identical true,
  map_sha256 c54cd83ec2ceeed7df0fd769e3a44f8a30b9b12b36b0a50bd36057ce6ea1671e.
- Internal store analysis/state.json: 1397 regions (536 code, 859 data, 1 text, 1 image).
- By kind/provenance: Code Observed 19219, Code Static 12089, Data Observed 34201,
  Data Static 65563 (incl. header), Text Static 16, Image (CHR-ROM) Static 131072.

Per-bank counts (code / data / unknown bytes):

| Region | File offset | Code | Data | Unknown |
|---|---|---|---|---|
| iNES header | 0x00000 | 0 | 16 | 0 |
| PRG bank 0 | 0x00010 | 5467 | 2725 | 0 |
| PRG bank 1 | 0x02010 | 0 | 8192 | 0 |
| PRG bank 2 | 0x04010 | 472 | 7720 | 0 |
| PRG bank 3 | 0x06010 | 0 | 8192 | 0 |
| PRG bank 4 | 0x08010 | 47 | 8145 | 0 |
| PRG bank 5 | 0x0a010 | 0 | 8192 | 0 |
| PRG bank 6 | 0x0c010 | 0 | 8192 | 0 |
| PRG bank 7 | 0x0e010 | 0 | 8192 | 0 |
| PRG bank 8 | 0x10010 | 318 | 7874 | 0 |
| PRG bank 9 | 0x12010 | 0 | 8192 | 0 |
| PRG bank 10 | 0x14010 | 88 | 8104 | 0 |
| PRG bank 11 | 0x16010 | 0 | 8192 | 0 |
| PRG bank 12 | 0x18010 | 7720 | 472 | 0 |
| PRG bank 13 | 0x1a010 | 1950 | 6242 | 0 |
| PRG bank 14 (fixed $C000) | 0x1c010 | 7714 | 478 | 0 |
| PRG bank 15 (fixed $E000) | 0x1e010 | 7532 | 660 | 0 |
| CHR-ROM (16 x 8 KiB) | 0x20010 | 0 | 131072 (Image) | 0 |

- Evidence: redirect r01-a parsers reproduced identically (traces/round-02/tools/reproduce.py),
  consumers spot-checked, code regions decode-checked; annotation scripts and log in
  traces/round-02/. Details in analysis/investigation.md (Disassembly round 2).
- Leads: L010-L021 verified; L004 verified (residues decided); L008 superseded; L002
  attempted again (boss not reached, S005); L009 deferred.
- Execution coverage unchanged from round 1 (no new traced scenario); Static code
  12089 bytes has no reachability claim.
- Toolkit: no new findings this pass; existing TK-001..TK-003 (2 confirmed bugs, 1
  missing feature), none blocking — analysis/toolkit-issues.md.
- Status: classification has no unknown bytes, but the ROM is NOT declared complete:
  ~3.3 KiB of new Static code and ~63 KiB of new data need full current-source
  commentary/editorial review, and low-confidence residual decisions (lone RTS bytes,
  $80 lead-ins) should be reviewed. Handoff: analysis/handoffs/round-02-disassembly.md.
- Coordinator: disassembly DONE — checkpoint pass-002 byte_identical true. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). L010–L021, L004 verified; L008 superseded; L009 deferred; L002 boss visit still attempted only. Handoff analysis/handoffs/round-02-disassembly.md. Not ROM-complete: commentary, editorial audit, low-confidence residual review pending.
- Phase: commentary — STARTED (round 2). Input checkpoint pass-002; prior commentary to be preserved under analysis/round-1/ per prompts/commentary.txt.
- Phase: commentary — DONE (round 2). Prior commentary preserved in analysis/round-1/commentary/; fresh pass-002 baseline; whole ROM commented (942/942 entries named, all derived _Skip/_Cont branch labels renamed, 551 inline comments, data formats documented). Fresh verify byte_identical true; reading copy commentary/reading-after.asm; editorial audit pending. Handoff analysis/handoffs/round-02-commentary.md (8 redirect questions incl. low-confidence residual code).
- Coordinator: commentary gate ACCEPTED (round 2): whole ROM covered, 942 entry points named, round-1 depth gap closed, verify byte_identical true, reading copy commentary/reading-after.asm; round-1 commentary preserved at analysis/round-1/commentary/. 8 structural/semantic questions (role labels, lone-RTS code doubt, shared bytes) -> redirect.
- Phase: redirect — STARTED (round 2, attempt r02-a).
- Phase: redirect — DONE (round 2, attempt r02-a). Input pass-002 (100.00%, 0 unknown). Ready leads L022-L029: role/evidence corrections (bank 8 $86B0 template not palette; bank 3 $BA5F referenced/$B780 shared; bank 1 $A000-$A015 drum patterns; bank 3 $B1F7 TextFade tables; $80 lead-ins = blank column defs; lone RTS kept Code with explicit evidence/rejection review; header +30/+31 padding; boss-arena fetch provenance). No byte classification change. Boss arena reached artificially (SubAreaState=3 shortcut, world 1; L002 done, S005 visited; defeat not observed). Recommendation: ready correction leads -> disassembly round 3. Handoff analysis/handoffs/round-02-redirect.md.
- Coordinator: redirect r02-a DONE — ready role/evidence correction leads L022–L029 (no code/data changes); boss arena reached via RAM ($040C=3 in 1-3), boss code executed (S005 visited, L002 done). -> round 3.

### Round 3
- Phase: disassembly — STARTED. Input pass-002; leads L022–L029.

#### Round 3 disassembly result (pass-003)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint: pass-003 — maps/pass-003.json (= maps/current.json), generated/pass-003,
  analysis/pass-003-verification.json: ok true, byte_identical true,
  map_sha256 e48bf3fe7937d68e520ad73e83c1486763284d8cbd745de983f28242e9a50500.
- Internal store analysis/state.json: 1401 regions (536 code, 863 data, 1 text, 1 image).
  Byte totals unchanged from pass-002: Code Observed 19219, Code Static 12089, Data Observed
  34201, Data Static 65563, Text 16, Image 131072. No code/data status changed.

Per-bank counts (code / data / unknown bytes):

| Region | File offset | Code | Data | Unknown |
|---|---|---|---|---|
| iNES header | 0x00000 | 0 | 16 | 0 |
| PRG bank 0 | 0x00010 | 5467 | 2725 | 0 |
| PRG bank 1 | 0x02010 | 0 | 8192 | 0 |
| PRG bank 2 | 0x04010 | 472 | 7720 | 0 |
| PRG bank 3 | 0x06010 | 0 | 8192 | 0 |
| PRG bank 4 | 0x08010 | 47 | 8145 | 0 |
| PRG bank 5 | 0x0a010 | 0 | 8192 | 0 |
| PRG bank 6 | 0x0c010 | 0 | 8192 | 0 |
| PRG bank 7 | 0x0e010 | 0 | 8192 | 0 |
| PRG bank 8 | 0x10010 | 318 | 7874 | 0 |
| PRG bank 9 | 0x12010 | 0 | 8192 | 0 |
| PRG bank 10 | 0x14010 | 88 | 8104 | 0 |
| PRG bank 11 | 0x16010 | 0 | 8192 | 0 |
| PRG bank 12 | 0x18010 | 7720 | 472 | 0 |
| PRG bank 13 | 0x1a010 | 1950 | 6242 | 0 |
| PRG bank 14 (fixed $C000) | 0x1c010 | 7714 | 478 | 0 |
| PRG bank 15 (fixed $E000) | 0x1e010 | 7532 | 660 | 0 |
| CHR-ROM (16 x 8 KiB) | 0x20010 | 0 | 131072 (Image) | 0 |

- Leads: L022-L027 and L029 verified against the ROM (traces/round-03/verify_leads.json) and
  applied with map.annotate (traces/round-03/tools/annotate_r3.py; changed regions in
  traces/round-03/annotate_r3_changed_regions.json). L028 deferred to commentary (no map change).
- No new gameplay: scenarios.json current (boss arena S005, ending S006 visited); no lead
  needed new runtime evidence. L029 reused saved r02-a boss-arena coverage.
- Toolkit: no new issues; TK-001..TK-003 unchanged, none blocking (analysis/toolkit-issues.md).
- Status: incomplete. 0 unknown bytes, but the changed roles/labels need the commentary
  refresh, and final acceptance plus the editorial audit are still outstanding.
  Handoff: analysis/handoffs/round-03-disassembly.md.
- Coordinator: disassembly DONE — pass-003 byte_identical true. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). L022–L027, L029 applied; L028 commentary-only. Handoff analysis/handoffs/round-03-disassembly.md.
- Phase: commentary — STARTED (round 3). Prior commentary to be preserved under analysis/round-2/.
- Commentary round 3 — DONE (readability complete; editorial audit not run). Round-2 commentary preserved in analysis/round-2/commentary/; fresh pass-003 baseline; changed roles carried/rewritten (StatusBarTemplate, drum patterns, TextFade, $E8CC stream, blank columns, lone RTS, L028); raw operands fixed. verify byte_identical true; reading copy refreshed. Handoff analysis/handoffs/round-03-commentary.md.
- Coordinator: commentary gate ACCEPTED (round 3): round-2 commentary preserved at analysis/round-2/commentary/; all 1401 review entries reviewed; verify byte_identical true; reading copy refreshed. Open semantic questions: $6F00 sprite consumer, boss defeated-state setter, other-world bosses.
- Phase: redirect — STARTED (round 3, attempt r03-a).
- Redirect round 3 (r03-a) — DONE. $6F00 bonus display = type-$27 animation 1 (RAM frame list $6F1D) drawn by DrawObjectMetasprite; boss state 2 set by ObjCheckHitByObjectY_KnockOut ($E0DB); boss defeat/tally run artificially (S009); worlds 2/3/9 bosses visited (S010: states 4/5/11). No code/data boundary change; lone RTS/static-only code kept (rejection review). Ready leads L030, L031 (role/evidence/commentary only) -> round 4. Handoff analysis/handoffs/round-03-redirect.md.
- Coordinator: redirect r03-a DONE — no code/data boundary changes; ready role/evidence leads L030 ($86B0 template = sprite group + 1-frame anim list drawn by normal object sprite path) and L031 (boss defeat via $E0DB, worlds 2/3/9 bosses visited). Rejection review keeps all classifications; reachability of static-only code remains open. -> round 4.

### Round 4
- Phase: disassembly — STARTED. Input pass-003; leads L030, L031.
- Disassembly round 4 — DONE. Checkpoint pass-004 (maps/pass-004.json = maps/current.json,
  generated/pass-004, analysis/pass-004-verification.json): ok true, **byte_identical true**,
  map_sha256 c258b30994f3f2c48112428e2866493281a77ff7711754c7c89dc84fdcfbf1da.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Region | File offset | Code | Data | Unknown |
|---|---|---|---|---|
| iNES header | 0x00000 | 0 | 16 | 0 |
| PRG bank 0 | 0x00010 | 5467 | 2725 | 0 |
| PRG bank 1 | 0x02010 | 0 | 8192 | 0 |
| PRG bank 2 | 0x04010 | 472 | 7720 | 0 |
| PRG bank 3 | 0x06010 | 0 | 8192 | 0 |
| PRG bank 4 | 0x08010 | 47 | 8145 | 0 |
| PRG bank 5 | 0x0a010 | 0 | 8192 | 0 |
| PRG bank 6 | 0x0c010 | 0 | 8192 | 0 |
| PRG bank 7 | 0x0e010 | 0 | 8192 | 0 |
| PRG bank 8 | 0x10010 | 318 | 7874 | 0 |
| PRG bank 9 | 0x12010 | 0 | 8192 | 0 |
| PRG bank 10 | 0x14010 | 88 | 8104 | 0 |
| PRG bank 11 | 0x16010 | 0 | 8192 | 0 |
| PRG bank 12 | 0x18010 | 7720 | 472 | 0 |
| PRG bank 13 | 0x1a010 | 1950 | 6242 | 0 |
| PRG bank 14 (fixed $C000) | 0x1c010 | 7714 | 478 | 0 |
| PRG bank 15 (fixed $E000) | 0x1e010 | 7532 | 660 | 0 |
| CHR-ROM (16 x 8 KiB) | 0x20010 | 0 | 131072 (Image) | 0 |

- No region kind, extent, label or provenance changed (asserted: before/after region key sets
  identical, 1401 regions); 30 evidence/confidence edits (traces/round-04/annotate_r4_changed_regions.json).
- L030 verified: StatusBarTemplate (0x106C0, 32) evidence = boss bonus display animation
  (metasprite +$00-$1C, one-frame frame list +$1D-$1F; drawn by DrawObjectMetasprite through
  type-$27 animation 1 = RAM $6F1D); conf 0.95; label kept. 0x43D4 region notes the $6F1D word.
- L031 verified: $E0DB defeat-setter role note on region 0x1E07E; artificial-only fetch notes
  on 27 Static code regions (768 starts from r03-a runs); provenance stays Static.
- ROM checks: traces/round-04/verify_leads.json. No new gameplay runs (saved r03-a evidence
  reused; scenarios S009/S010 annotated with map use). Server started and stopped.
- Toolkit: no new issues; TK-001..TK-003 unchanged (analysis/toolkit-issues.md).
- Status: incomplete for completion gates (commentary refresh for L030/L031 prose, final
  acceptance and editorial audit pending). Handoff analysis/handoffs/round-04-disassembly.md.
- Coordinator: disassembly DONE — pass-004 byte_identical true. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). L030, L031 verified (evidence/confidence edits only). Handoff analysis/handoffs/round-04-disassembly.md.
- Phase: commentary — STARTED (round 4).
- Commentary round 4 — DONE. Fresh baseline pass-004 (round-3 commentary preserved in analysis/round-3/commentary/); L030 (BossBonusDisplayTemplate rename, AnimList_Type27, $6F1D animation) and L031 ($E0DB setter, tally/defeat sequence) applied; verify byte_identical true; reading copy refreshed; editorial audit pending. Handoff analysis/handoffs/round-04-commentary.md.
- Coordinator: commentary gate ACCEPTED (round 4): round-3 commentary preserved at analysis/round-3/commentary/; BossBonusDisplayTemplate renamed in source; verify byte_identical true; reading copy refreshed.
- Phase: redirect — STARTED (round 4, attempt r04-a).
- Redirect round 4 (r04-a) — DONE. Input pass-004 (100.00%, 0 unknown). Worlds 4-7 bosses visited artificially (S011: states 6-9, HP 40; 0 Data fetches; no low-confidence/$977A/$A66B fetch); world 8 attempted, not reached (S012). RoundInfoTable bit 7 = 250 time limit (sole reader $F3E3); commentary lists non-existent 6-3 (should be 7-1). Ready leads L032 (commentary), L033 (map label StatusBarTemplate -> BossBonusDisplayTemplate + notes); 0 bytes, no structural change. Recommendation: ready leads -> round 5 (or fold into final acceptance). Handoff analysis/handoffs/round-04-redirect.md.
- Coordinator: redirect r04-a DONE — worlds 4–7 bosses visited (artificial), world 8 boss not reached (documented); no structural change; editorial leads L032 (RoundInfoTable bit 7 = 250 time limit, comment fix 6-3 -> 7-1) and L033 (map label rename -> BossBonusDisplayTemplate). Rejection review reuses r03-a (premises unchanged, new negative runs only). Decision: round 5 = minimal disassembly applying L033, then final-acceptance commentary (L032 + editorial audit + final verification). No further redirect planned unless new evidence appears.

### Round 5 (final acceptance)
- Phase: disassembly — STARTED. Input pass-004; lead L033.
- Disassembly round 5 — DONE. Checkpoint pass-005 (maps/pass-005.json = maps/current.json,
  generated/pass-005, analysis/pass-005-verification.json): ok true, byte_identical true,
  map_sha256 10a4279083e58f840298097a63c8d2153f00ea5d76b556ea6b22625a73e508bc.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Per-bank classified/unknown counts unchanged from Round 4 (every bank and the header/CHR fully
  classified, 0 unknown); no region kind, extent, provenance or confidence changed (1401 regions,
  before/after asserted). 12 map.annotate edits (traces/round-05/annotate_r5_log.json).
- L033 verified: region 0x106C0 label StatusBarTemplate -> BossBonusDisplayTemplate; 11 Static code
  regions annotated with r04-a S011 artificial-only fetch notes (233 starts, worlds 4-7 arenas,
  0 Data fetches); provenance kept Static. 0x43D4 evidence prose fixed in follow-up (pass-006).
- L032 left ready (commentary-only: RoundInfoTable bit 7 = 250 time limit; 6-3 -> 7-1).
- No gameplay runs (r04-a evidence reused; scenarios.json unchanged). Server started and stopped.
  Toolkit: no new issues (TK-001..TK-003 unchanged, analysis/toolkit-issues.md).
- Status: incomplete for completion gates until final-acceptance commentary (L032, map-label
  consistency in source, editorial audit, final verify). Handoff analysis/handoffs/round-05-disassembly.md.
- Disassembly round 5 follow-up — DONE. Region 0x43D4 evidence wording StatusBarTemplate ->
  BossBonusDisplayTemplate (evidence-only edit). Checkpoint pass-006 (maps/pass-006.json = maps/current.json,
  analysis/pass-006-verification.json): ok true, byte_identical true,
  map_sha256 8d665488ece2fbccdcaca5010a5d440e679ea25e227c85ee5bbab73f8db1d4b9.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Coordinator: disassembly DONE — final checkpoint pass-006 (byte_identical true; maps/current.json == maps/pass-006.json). ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Phase: commentary / final acceptance — STARTED. Input pass-006; L032; editorial audit; final verification.
- Commentary / final acceptance round 5 — DONE. The round-4 commentary was preserved in analysis/round-4/commentary/, and a fresh baseline was prepared from pass-006. The carried build reproduced round 4 byte for byte. L032 was applied (RoundInfoTable bit 7 = 250 time limit; 6-3 -> 7-1). The boss comments were updated for worlds 4-7 (states 6-9, 40 HP; world 8 not reached). Final editorial fixes: StatusBarNametableRle (bank 8 $862A, earlier described as palette data), VramCmd_AttrNt2000/2800 (replacing the misnomer VramCmd_StatusBar), SceneObjectLists sub-labels, 32 pointer operands symbolised, stale names and raw RAM in prose replaced, and 14 table-split region notes. `commentary.py audit` passed: 1401 regions and 1214 units reviewed, editorial_audit reviewed, fresh verify byte_identical true, reading copy refreshed. Written: analysis/current-audit.json (map and state validate ok) and commentary/editorial-audit.md. ROM classification: 100.00% (262160 / 262160; 0 unknown). Handoff: analysis/handoffs/round-05-final-acceptance.md. Status: complete.
- Coordinator: final acceptance ACCEPTED — round-4 commentary preserved at analysis/round-4/commentary/; L032 applied; commentary.py audit ok (1401 regions, 1214 units reviewed, editorial_audit true); verify byte_identical true; artifacts commentary/editorial-audit.md, commentary/audit.json, analysis/current-audit.json, reading copy commentary/reading-after.asm. Handoff analysis/handoffs/round-05-final-acceptance.md.
- Coordinator rejection review check: L027 (7 lone RTS kept as code, conf 0.6) review in round-02-redirect.md inspected — reference/consumer scans negative, fill byte $00 not $60, instruction-boundary placement; competing data reading unsupported; reused unchanged in r03-a/r04-a. No corrected inference/test outstanding.
- archive-options.json written (22 final documents selected: all phase handoffs + round-1..4 commentary progress/uncertainties; 12 omitted: round-N copies of commentary AGENTS/prompt/workflow.md, byte-identical to commentary/ versions). Archive NOT executed (not authorized).

## TERMINAL HANDOFF (orchestration)
- Final checkpoint pass-006 (maps/current.json == maps/pass-006.json), byte_identical true.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Commentary: whole-source readability complete, final editorial audit passed, fresh byte-identical verification.
- Residual limitations (not classification gaps): ~12 KB statically classified code without natural-play reachability evidence (bosses executed only via RAM shortcuts; world 8 boss not reached); 7 lone RTS bytes + routine $977A + $A66B never executed (code at stated confidence); some semantic roles tentative (see commentary/uncertainties.md, commentary/editorial-audit.md). Toolkit issues TK-001..TK-003 in analysis/toolkit-issues.md.
- Orchestration completion is not a separate ROM-classification sign-off; the evidence above is what supports the classification state.
