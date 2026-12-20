# Disassembly progress

## Coordinator log
- Coordinator: goal.md sequential workflow (disassembly -> commentary -> redirect), one Agent worker per phase.
- Round 1 / disassembly — DONE. In: baseline. Out: pass-001 (byte-identical). ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown). Leads produced L-001..L-006; consumed none. Handoff analysis/handoffs/round-001-disassembly.md. Coordinator check: banks 0-9 Data justified by consumer code + format evidence (accepted).
- Round 1 / commentary — STARTED (input checkpoint pass-001).

Workspace initialized; baseline established (generated/baseline, maps/baseline.json).

## Round 1 disassembly (2026-12-18)

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

Status: INCOMPLETE (6 unknown bytes; 100.00% is rounded). Checkpoint `pass-001`
(maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json): map validated,
generated ca65 source verified byte-identical (`ok: true, byte_identical: true`,
map sha256 a313fb97...6217). State saved to analysis/state.json; maps/current.json exported.

Per-bank counts (bytes; from analysis/tools/stats.py on maps/current.json):

| Segment | Code | Data | Text | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| iNES header | 0 | 16 | 0 | 0 | 0 | 0 |
| PRG 00-09 (each) | 0 | 7906-8178 | 0 | 14-286 | 0 | 0 |
| PRG 10 | 5706 | 2031 | 0 | 455 | 0 | 0 |
| PRG 11 | 3796 | 4396 | 0 | 0 | 0 | 0 |
| PRG 12 | 4677 | 3510 | 0 | 4 | 0 | 1 |
| PRG 13 | 5735 | 2392 | 0 | 65 | 0 | 0 |
| PRG 14 | 5854 | 2245 | 0 | 91 | 0 | 2 |
| PRG 15 | 7206 | 964 | 16 | 3 | 0 | 3 |
| CHR (16 x 8 KiB) | 0 | 0 | 0 | 0 | 131072 | 0 |

PRG 00-09 detail (Data/Padding): 00 8024/168, 01 8123/69, 02 7906/286, 03 7907/285, 04 8044/148,
05 8130/62, 06 7918/274, 07 8155/37, 08 8178/14, 09 8167/25 (all classified; 0 unknown).

Regions: 1073 (Code 32,974 B = 9,703 Observed + 23,271 Static; Data 96,106; Padding 1,986; Text 16; Image 131,072).
Execution coverage (separate metric): 7,947 unique ROM instruction starts fetched in valid round-1 traces.

Evidence summary: static recursive descent (analysis/tools/tracer.py + roots.py) from vectors and
export jump tables, bank context from MMC3 R6/R7 selections; toolkit decode validation of every code
view; runtime cross-check with zero conflicts; gap code-plausibility screen (gapscore.py) + hex review
for generic data; level-bank structure (lvl2.py). Details: analysis/investigation.md.
Scenarios (analysis/scenarios.json): boot/title/map/item select/area 1-1 (natural), area sweep via
$00D2 patch, ending via $70=3/$71=0 patch (artificial). Gameplay notes: analysis/gameplay.md.
Leads produced: L-001..L-006; consumed: none. Toolkit: 1 finding (TK-001, minor confirmed bug,
non-blocking) — see analysis/toolkit-issues.md.
Handoff: analysis/handoffs/round-001-disassembly.md

## Round 1 commentary (2026-12-18)
Commentary prepared and completed for pass-001: 921/921 code regions named/commented, 206 RAM symbols,
all 1078 review entries reviewed; verify byte-identical; reading copy commentary/reading-after.asm.
New leads L-007..L-009. Handoff: analysis/handoffs/round-001-commentary.md. No new toolkit issues.
- Round 1 / commentary worker #1 — all 921 code regions named/commented, verify byte_identical (commentary/verification.json), reading copy commentary/reading-after.asm. Leads produced L-007..L-009. Coordinator: NOT accepted as gate-complete — remaining naming/comment gaps (≈68 subjectless branch labels, numbered data labels, continuation blocks lacking headers, raw-address multi-use RAM). Resuming commentary (worker #2).
- Round 1 / commentary worker #2 — gaps closed (cgaps.py summary zero; 60 RAM symbols, ~355 branch labels, 188 continuation headers, 30 data labels). verify byte_identical=true. Gate ACCEPTED. No new leads.
- Round 1 / redirect — STARTED (input: pass-001 + commentary; leads L-001..L-009).

## Round 1 redirect (attempt r001-a, 2026-12-18)
- Input pass-001 (6 unknown bytes). Research only; map/ROM/source unchanged. Records: analysis/redirect/r001-a/.
- L-002 reopened → ready, split a-d: header null-export RTS stubs (12:$A016, 14:$C08A, 15:$FFDB, + 15:$FFDC), orphaned
  AreaScrollHandlers no-op RTS (14:$CBCE), weak dead RTS 15:$F65E (only read = RTS dummy read). L-010 produced (commentary).
- L-005/L-006/L-008/L-009 verified (no classification change); L-001 deferred; L-003/4/7 left open (semantic only).
- Gameplay: death, game over, modes 6/8, boss room, island clear→ending, level select (natural input) visited.
- Handoff: analysis/handoffs/round-001-redirect.md. Recommendation: disassembly cycle for L-002.
- Round 1 / redirect — DONE (analysis/handoffs/round-001-redirect.md, analysis/redirect/r001-a/). Ready leads L-002a-d (6 unknown bytes), L-010 (commentary label). Verified L-005/006/008/009, L-001 deferred. Recommendation: another cycle.
- Round 2 / disassembly — STARTED (input pass-001; consume L-002a-d).

## Round 2 disassembly (pass-002, 2026-12-18)
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
Status: INCOMPLETE (2 unknown bytes; 100.00% is rounded). Checkpoint `pass-002` (maps/pass-002.json, generated/pass-002,
analysis/pass-002-verification.json): map validated, generated source verified byte-identical (`ok: true, byte_identical: true`,
map sha256 54f349ff...2669). State saved to analysis/state.json (pre-pass copy traces/scratch/state-pre-pass002.json); maps/current.json exported.
Totals: Code 32,978 (+4; 9,703 Observed + 23,275 Static), Data 96,106, Padding 1,986, Text 16, Image 131,072.
Per-bank changes vs pass-001 (all other banks/segments unchanged, 0 unknown):
| Segment | Code | Data | Text | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| PRG 12 | 4678 | 3510 | 0 | 4 | 0 | 0 |
| PRG 14 | 5856 | 2245 | 0 | 91 | 0 | 0 |
| PRG 15 | 7207 | 964 | 16 | 3 | 0 | 2 |
Remaining unknown: phys 128622 (15:$F65E) and 131052 (15:$FFDC), 1 byte each ($60).
Leads consumed: L-002 — L-002a verified/applied (12:$A016, 14:$C08A, 15:$FFDB; Code/Static conf 0.85, cross-bank export-block
null-RTS template; no reachability claim); L-002c verified/applied (14:$CBCE; Code/Static conf 0.75, table-tail no-op handler
convention, no data consumer; unreferenced); L-002b (15:$FFDC) and L-002d (15:$F65E) kept unknown (code vs data materially
ambiguous: lone unreferenced RTS without independent structural constraint). L-010 left for commentary. No gameplay run this
pass (no new code-vs-data question answerable by play). Script: analysis/tools/apply_l002.py. Toolkit: no new toolkit issues
(TK-001 unchanged; analysis/toolkit-issues.md). Handoff: analysis/handoffs/round-002-disassembly.md
- Round 2 / disassembly — DONE. Out: pass-002 (byte-identical). ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown). Consumed L-002a (accepted), L-002c (accepted), L-002b/L-002d (kept unknown). Handoff analysis/handoffs/round-002-disassembly.md.
- Round 2 / commentary — STARTED (input pass-002; carry round-1 commentary; L-010).
- Round 2 / commentary — DONE. Fresh baseline for pass-002 (round-1 commentary preserved in analysis/round-1/commentary/); 4 new RTS stubs labelled, 2 unknown bytes explained, L-010 applied (BossSkipRoom/StageSkipRoom), redirect facts added; verify byte_identical, reading copy refreshed, review 1079/1079. New lead L-011. Handoff analysis/handoffs/round-002-commentary.md.
- Round 2 / commentary — gate ACCEPTED (verify byte-identical; round-1 commentary preserved in analysis/round-1/commentary/; L-010 applied; new lead L-011).
- Round 2 / redirect — STARTED (input pass-002 + round-2 commentary).
- Round 2 / redirect — DONE (attempt r002-a; input pass-002, map unchanged, 2 unknown bytes). New ready lead L-012 (15:$E2C5-$E2C8 Data->Code: CHR-only alternate entry of ApplyBankRegisters); L-013 (Nintendo internal header $FFE0-$FFF9, checksums verified; commentary); L-011 resolved by play (ready for commentary). L-002b/d re-examined, kept unknown (rejection review in handoff). Boss defeated RAM-assisted (S11 visited), stage-skip exits S13. Handoff analysis/handoffs/round-002-redirect.md. Recommendation: another cycle.
- Round 2 / redirect — DONE (analysis/handoffs/round-002-redirect.md, analysis/redirect/r002-a/). Ready: L-012 (15:$E2C5-$E2C8 Data→Code fix), L-013 + L-011 (commentary). Boss defeat S11 visited (RAM-assisted). Residual 2 bytes: rejection review in handoff. Recommendation: another cycle.
- Round 3 / disassembly — STARTED (input pass-002; consume L-012).

## Round 3 disassembly (pass-003, 2026-12-18)
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
Status: INCOMPLETE (2 unknown bytes; 100.00% is rounded). Checkpoint `pass-003` (maps/pass-003.json, generated/pass-003,
analysis/pass-003-verification.json): map validated, generated source verified byte-identical (`ok: true, byte_identical: true`,
map sha256 1c48f0e1...99b9). State saved to analysis/state.json (pre-pass copy traces/scratch/state-pre-pass003.json); maps/current.json exported.
Totals: Code 32,982 (+4; 9,703 Observed + 23,279 Static), Data 96,102 (-4), Padding 1,986, Text 16, Image 131,072.
Per-bank changes vs pass-002 (all other banks/segments unchanged, 0 unknown):
| Segment | Code | Data | Text | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| PRG 15 | 7211 | 960 | 16 | 3 | 0 | 2 |
Remaining unknown: phys 128622 (15:$F65E) and 131052 (15:$FFDC), 1 byte each ($60).
Leads: L-012 verified/applied (15:$E2C5-$E2C8 Data->Code/Static conf 0.85, ApplyChrBankRegisters; branch target $E2CB is an
instruction start of Observed ApplyBankRegisters; no reference/consumer; no reachability claim). Sanity sweep of the 10 fallback
Data regions in banks 10-15: no other code-shaped fragment (analysis/disasm/r003/sweep.txt). L-002b/L-002d kept unknown (no new
evidence). L-011/L-013 left for commentary. No gameplay run (no code-vs-data question answerable by play). Scripts:
analysis/tools/apply_l012.py, analysis/tools/sweep_r003.py. Toolkit: no new toolkit issues (TK-001 unchanged; analysis/toolkit-issues.md).
Handoff: analysis/handoffs/round-003-disassembly.md
- Round 3 / disassembly — DONE. Out: pass-003 (byte-identical). ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown). L-012 verified/applied (Data->Code, ApplyChrBankRegisters); sweep found no other fallback-Data code fragments; L-002b/d kept unknown. Handoff analysis/handoffs/round-003-disassembly.md.
- Round 3 / disassembly — DONE. Out: pass-003 (byte-identical). ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown). L-012 applied (Data→Code, ApplyChrBankRegisters). Fallback-Data sweep clean. Handoff analysis/handoffs/round-003-disassembly.md.
- Round 3 / commentary — STARTED (input pass-003; L-011, L-013, L-012 label).
- Round 3 / commentary — DONE. Fresh baseline for pass-003 (round-2 commentary preserved in analysis/round-2/commentary/); 15:$E2C5 commented as ApplyChrBankRegisters (L-012), internal header fields labelled (L-013), L-011 and boss facts applied; verify byte_identical, reading copy refreshed, review 1079/1079 (926 units), cgaps zero. Handoff analysis/handoffs/round-003-commentary.md.
- Round 3 / commentary — gate ACCEPTED (verify byte-identical; round-2 commentary preserved analysis/round-2/commentary/; L-011, L-013 applied). Handoff analysis/handoffs/round-003-commentary.md.
- Round 3 / redirect — STARTED (input pass-003 + round-3 commentary).
- Round 3 / redirect — DONE (attempt r003-a; input pass-003, map unchanged, 2 unknown bytes). Residual-byte review refreshed: RAM/self-modifying code, split/RTS-trick tables and JSR producers excluded (ramexec.txt); still unknown. New ready: L-014 (movement mode 1 = buoyant swim mode; explains area-$0B EXIT inc; A/B runtime test), L-015 (stage-skip object list split). L-007 reopened ready (consumer-anchored head split of banks 6-9; bankheads.txt). ApplyChrBankRegisters: no caller exists in ROM. Handoff analysis/handoffs/round-003-redirect.md. Recommendation: one more disassembly/commentary cycle (0-byte structure/readability), residuals terminal.
- Round 3 / redirect — DONE (analysis/handoffs/round-003-redirect.md, analysis/redirect/r003-a/). Ready: L-007 (banks 6-9 split at pointer heads), L-015 (10:$B81A stage-skip object lists), L-014 (commentary swim mode). Residual 2 bytes: rejection review refreshed (holds). Recommendation: one more cycle then likely terminal incomplete.
- Round 4 / disassembly — STARTED (input pass-003; consume L-007, L-015).

## Round 4 disassembly (pass-004, 2026-12-18)
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
Status: INCOMPLETE (2 unknown bytes; 100.00% is rounded). Checkpoint `pass-004` (maps/pass-004.json, generated/pass-004,
analysis/pass-004-verification.json): map validated, generated source verified byte-identical (`ok: true, byte_identical: true`,
map sha256 d3631358...0ac0). State saved to analysis/state.json (pre-pass copy traces/scratch/state-pre-pass004.json); maps/current.json exported.
Totals unchanged: Code 32,982 (9,703 Observed + 23,279 Static), Data 96,102, Padding 1,986, Text 16, Image 131,072. Regions 1078 -> 1108 (structure only).
Per-bank counts for changed banks (all other banks/segments unchanged, 0 unknown):
| Segment | Code | Data | Padding | Text | Unknown |
|---|---|---|---|---|---|
| PRG 6 | 0 | 7918 | 274 | 0 | 0 |
| PRG 7 | 0 | 8155 | 37 | 0 | 0 |
| PRG 8 | 0 | 8178 | 14 | 0 | 0 |
| PRG 9 | 0 | 8167 | 25 | 0 | 0 |
| PRG 10 | 5706 | 2031 | 455 | 0 | 0 |
| PRG 15 (unchanged) | 7211 | 960 | 3 | 16 | 2 |
Remaining unknown: phys 128622 (15:$F65E) and 131052 (15:$FFDC) (terminal per round-3 redirect rejection review).
Leads: L-007 VERIFIED/APPLIED (banks 6-9 body Data split at header-slot heads, 26 labelled Data/Static sub-regions + bank 6 $8020 lone byte;
start-point roles only; consumers re-checked; two findings corrections recorded in leads.json). L-015 VERIFIED/APPLIED (10:$B80B-$B844 split
into fixed table, 8-word island pointer table and three 9-byte lists). L-014 left for commentary. No gameplay run (no code-vs-data question
answerable by play). Script analysis/tools/apply_r004.py; evidence analysis/disasm/r004/verify.txt. Toolkit: no new toolkit issues
(TK-001 unchanged; analysis/toolkit-issues.md). Handoff: analysis/handoffs/round-004-disassembly.md
- Round 4 / disassembly — DONE. Out: pass-004 (byte-identical). ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown). L-007, L-015 applied (regions 1078→1108; two r003-a bank attributions corrected). Handoff analysis/handoffs/round-004-disassembly.md.
- Round 4 / commentary — DONE. Fresh baseline on pass-004 (round 3 preserved in analysis/round-3/); L-014 swim renames, bank 6-10 sub-block labels reconciled and noted; verify byte-identical, review 1110/1110, cgaps all 0. Handoff analysis/handoffs/round-004-commentary.md.
- Round 4 / commentary — gate ACCEPTED (verify byte-identical; round-3 commentary preserved analysis/round-3/commentary/; L-014 applied; 36 new sub-block notes). Handoff analysis/handoffs/round-004-commentary.md.
- Round 4 / redirect — STARTED (input pass-004 + round-4 commentary).
- Round 4 / redirect — DONE (attempt r004-a, input pass-004, 262158/262160; ROM/map/source unchanged). Q2 answered: state-6 index domain = types $70-$77 -> 0-7 (no extent error). New ready L-016 (bank 8 script-area splits: idle script $8F2F, HighType table 88 entries ending $90F2, hit-reaction scripts $9FBE-$9FEA), L-017 (VramScripts idx 6 $0300 note), L-003 reopened ready-low (loader confirms lvl2 header model; no overlaps). Residual 2 bytes: round-3 rejection review reused. Recommend one disassembly+commentary cycle, then terminal incomplete. Handoff analysis/handoffs/round-004-redirect.md; evidence analysis/redirect/r004-a/.
- Round 4 / redirect — DONE (analysis/handoffs/round-004-redirect.md, analysis/redirect/r004-a/). Ready: L-016 (bank 8 object-script structure corrections), L-003 (banks 0-5 split at header starts), L-017 (commentary). Q2 resolved (indices 0-7 only). Residual 2 bytes: review reused. Editorial issues listed for final acceptance.
- Round 5 / disassembly — STARTED (input pass-004; consume L-016, L-003).

## Round 5 disassembly (pass-005, 2026-12-18)
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
Status: INCOMPLETE (2 unknown bytes; 100.00% is rounded). Checkpoint `pass-005` (maps/pass-005.json, generated/pass-005,
analysis/pass-005-verification.json): map validated, generated source verified byte-identical (`ok: true, byte_identical: true`,
map sha256 11a6be15...4faf). State saved to analysis/state.json (pre-pass copy traces/scratch/state-pre-pass005.json); maps/current.json exported.
Totals unchanged: Code 32,982, Data 96,102, Padding 1,986, Text 16, Image 131,072. Regions 1108 -> 1192 (structure only).
Per-bank counts for changed banks (all other banks/segments unchanged, 0 unknown except PRG 15):
| Segment | Code | Data | Padding | Text | Unknown |
|---|---|---|---|---|---|
| PRG 0 | 0 | 8024 | 168 | 0 | 0 |
| PRG 1 | 0 | 8123 | 69 | 0 | 0 |
| PRG 2 | 0 | 7906 | 286 | 0 | 0 |
| PRG 3 | 0 | 7907 | 285 | 0 | 0 |
| PRG 4 | 0 | 8044 | 148 | 0 | 0 |
| PRG 5 | 0 | 8130 | 62 | 0 | 0 |
| PRG 8 | 0 | 8178 | 14 | 0 | 0 |
| PRG 15 (unchanged) | 7211 | 960 | 3 | 16 | 2 |
Remaining unknown: phys 128622 (15:$F65E) and 131052 (15:$FFDC) (terminal per round-3/4 redirect rejection review).
Leads: L-016 VERIFIED/APPLIED (bank 8: spawn-list chain ends $8F2E; IdleObjectScript $8F2F-$8F32; HighTypeObjectScriptPointers 88 words
$9043-$90F2; ObjectScriptBodies $90F3; TitleLogoObjectScript narrowed to $9E3F-$9EA8; HighTypeObjectScripts $9EA9; HitReactionScripts
$9FBE-$9FEA; Type0AObjectScript $9FEB-$9FF1; all Data/Static script bytecode). L-003 VERIFIED/APPLIED (banks 0-5 split into 79 start-point
Data/Static sub-regions at header-referenced heads; bank 4 $9D3D ItemSelectRleNametableImage). L-017 left for commentary. No gameplay run
(no code-vs-data question answerable by play). Script analysis/tools/apply_r005.py; evidence analysis/disasm/r005/verify.txt.
Toolkit: no new toolkit issues (TK-001 unchanged; analysis/toolkit-issues.md). Handoff: analysis/handoffs/round-005-disassembly.md
- Round 5 / disassembly — DONE. Out: pass-005 (byte-identical). ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown). L-016, L-003 applied (regions 1108→1192). Handoff analysis/handoffs/round-005-disassembly.md.
- Round 5 / disassembly — DONE. Out: pass-005 (byte-identical). ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown). L-016, L-003 applied (regions 1108→1192). Handoff analysis/handoffs/round-005-disassembly.md.
- Round 5 / commentary — STARTED (input pass-005; L-017).
- Round 5 / commentary — DONE. Input pass-005; round-4 commentary preserved at analysis/round-4/; fresh baseline; L-016/L-003/L-017 notes, HitReaction renames, Bank4BlockSetListPtr fix; verify byte-identical, review 1194/1194, cgaps zero. Handoff analysis/handoffs/round-005-commentary.md.
- Round 5 / commentary — gate ACCEPTED (verify byte-identical; round-4 commentary preserved analysis/round-4/commentary/; L-016/L-003/L-017 notes; round-4 editorial list fixed). Handoff analysis/handoffs/round-005-commentary.md.
- Round 5 / redirect — STARTED (input pass-005 + round-5 commentary).
- Round 5 / redirect — DONE (attempt r005-a, input pass-005). Answered commentary questions statically: Type0A script = sound $22/anim 0/wait $10/delete
  (SpawnPlayerEffect); projectile type 1 = returning weapon (step 1 disables further hits); bank 4 maps 3/4 and bank 5 $9669/$9680 = format-consistent
  unselected maps. New L-018 (commentary-only, for final editorial audit). Residual 15:$F65E/15:$FFDC: rejection review reused + new branch-target scan
  (none). Recommendation: TERMINAL INCOMPLETE at 262158/262160. Handoff analysis/handoffs/round-005-redirect.md; evidence analysis/redirect/r005-a/.
- Round 5 / redirect — DONE: terminal incomplete recommended (analysis/handoffs/round-005-redirect.md, r005-a). Coordinator inspected rejection review: sound (evidence-policy.md:77; decisive artifacts r001-a..r005-a; no corrected inference). ACCEPTED terminal incomplete at 262158/262160 (2 unknown: 15:$F65E, 15:$FFDC).
- Final acceptance (editorial audit + L-018 + verify) — STARTED.
- Final acceptance — DONE: L-018/Q3 applied in commentary; commentary.py audit ok (1194/1194 reviewed, 1136 units, byte_identical=true); reading-after.asm refreshed. Status TERMINAL INCOMPLETE at 262158/262160 (15:$F65E, 15:$FFDC). Handoff analysis/handoffs/final-acceptance.md.

## Coordinator terminal handoff (2026-12-18)
- Workflow state: TERMINAL INCOMPLETE (justified, after coordinator rejection-review inspection). NOT whole-ROM complete.
- Final checkpoint: pass-005 (maps/pass-005.json, generated/pass-005; analysis/pass-005-verification.json byte-identical).
- ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown) — unknown: 15:$F65E (physical 128622), 15:$FFDC (physical 131052); rejection review analysis/handoffs/round-005-redirect.md (reuses round-3/4 reviews).
- Commentary: current-source readability complete; final editorial audit passed (commentary/audit.json), fresh byte-identical verify (commentary/verification.json), reading copy commentary/reading-after.asm. Handoff analysis/handoffs/final-acceptance.md.
- Leads: L-001 (orphan-routine reachability) and L-004 (bank 6-9 meanings) deferred without new evidence; L-002b/L-002d rejected (unknown kept); all other leads applied/done.
- Gameplay checklist analysis/scenarios.json S1-S13 visited (incl. boss defeat, death/game over, ending; RAM-assisted where noted).
- Archive prep: archive-options.json written (documents = analysis/handoffs/*.md; omitted = superseded analysis/round-N/commentary/*.md snapshots; game title/description). No archive executed.
- Toolkit issues: analysis/toolkit-issues.md (TK-001, minor).
- Resume rule: do not relaunch planning on this unchanged sound terminal assessment without new evidence or a corrected inference.

## Authorized residual fallback round (round 6, 2026-12-18)
- Coordinator resumed the terminal incomplete handoff and recomputed the unknown complement from analysis/state.json and maps/current.json
  (= pass-005, sha256 11a6be15...4faf): exactly [[128622,1],[131052,1]] (2 bytes, <= 10 limit). Matches the user's batch authorization.
- User authorization (batch exception to structural proof, these residual bytes only): mark generic Data, unknown meaning, Manual provenance.
- Round 6 / disassembly (residual fallback only, no research) — STARTED (input pass-005).

## Round 6 disassembly (pass-006, 2026-12-18): user-authorized residual fallback
- Evidence-backed classification: 262158 / 262160 bytes (unchanged from pass-005).
- User-authorized Manual fallback: 2 bytes. Unknown: 0 bytes.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown) — 2 of those bytes are the authorized fallback, not proven.
- Ranges [offset,length]: [128622,1] = 15:$F65E (region 1193) and [131052,1] = 15:$FFDC (region 1194). Both are generic Data, provenance
  Manual, confidence 0.1, no label, meaning unknown.
- Prior ambiguity: each is a lone unreferenced $60; stray RTS vs data was never resolved (L-002d, L-002b; analysis/handoffs/round-005-redirect.md).
  The user explicitly authorized a batch exception to structural proof for these two bytes only. The question remains unresolved.
- Checkpoint `pass-006` (maps/pass-006.json, generated/pass-006, analysis/pass-006-verification.json): `ok: true, byte_identical: true`;
  map sha256 9258a530d354bea6137656383a6f16ef52f54f736b11a70ab701208a202e66e4; input ROM sha256 matches workspace.json.
- Map diff vs pass-005: only these two regions added, existing regions unchanged; regions 1192 -> 1194 (analysis/disasm/r006/mapdiff.txt).

| Segment | Code | Data | Padding | Text | Unknown |
|---|---|---|---|---|---|
| PRG 15 before | 7211 | 960 | 3 | 16 | 2 |
| PRG 15 after | 7211 | 962 (960 evidence-backed + 2 fallback) | 3 | 16 | 0 |

All other banks are unchanged. Totals: Code 32,982, Data 96,104 (96,102 + 2 fallback), Padding 1,986, Text 16, Image 131,072.
- No toolkit issues found. No gameplay or research done. Handoff: analysis/handoffs/round-006-disassembly.md
- Round 6 / disassembly — DONE.
- Round 6 / disassembly — DONE, independently checked by coordinator (only 2 regions added; pass-006 byte-identical). Handoff analysis/handoffs/round-006-disassembly.md.
- Round 6 / commentary + final acceptance — STARTED (input pass-006; reconcile inventory, preserve round-5 commentary).

## Round 6 commentary and final acceptance (pass-006, 2026-12-18)
- Round-5 commentary preserved at analysis/round-5/commentary/; fresh baseline prepared; notes and review credit carried
  (1168 entries identical, 2 new, 24 corrected, 0 dropped; checked with analysis/tools/carrycheck.py).
- 15:$F65E and 15:$FFDC are now described as generic Data by user-authorized Manual fallback, meaning unknown.
- Spot review (random sample: 40 code and 52 non-code regions) corrected comments only; labels and operands match round 5.
- `commentary.py verify` and `audit`: ok, byte_identical=true, 1194/1194 entries, 1136 units; game.asm sha256 28aedf24...185d.
- Classification: 262158/262160 evidence-backed, 2 bytes user-authorized fallback, 0 unknown (analysis/residual-fallback.md).
- Round 6 / commentary + final acceptance — DONE. Handoff analysis/handoffs/round-006-commentary.md. archive-options.json still
  needs the round-6 documents (left to the coordinator).
- Round 6 / commentary — first worker audit PASS (byte-identical). Gate held by coordinator: sample review found factual header errors in ~6/40 code regions, so the same phase resumes for one bounded header-vs-code accuracy pass over unsampled code (banks 10-15), then re-audit.
- Round 6 / commentary accuracy pass — DONE. All code of banks 10-15 and the RAM notes read in full; about 225 notes corrected, 52 global
  symbols renamed, comments and names only. verify and audit pass, byte_identical=true, 1194/1194 entries; game.asm sha256
  f66010d1...13d1. Data banks 0-9, scripts, sound data and CHR were not reread. Handoff analysis/handoffs/round-006-commentary.md.
- Round 6 / commentary — gate ACCEPTED. Coordinator re-ran verify and audit (both ok, byte_identical=true), checked several reversed claims
  against the instructions, and confirmed that archive.py's editorial_status reports complete with no reasons.
- Round 6 / redirect — NOT RUN: 0 unknown bytes remain, and the user excluded resuming open-ended redirect research.

## Coordinator terminal handoff (round 6, 2026-12-18) — supersedes the earlier terminal handoff
- Workflow state: TERMINAL, ready for archive. 0 unknown bytes, reached through a user-authorized fallback, NOT through proof of every byte.
- Evidence-backed: 262158 / 262160 bytes. Separately, user-authorized Manual fallback: 2 bytes, [[128622,1],[131052,1]]
  (15:$F65E, 15:$FFDC), generic Data, meaning unknown. Retained conclusions: analysis/residual-fallback.md.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown), including those 2 unproven fallback bytes.
- Final checkpoint: pass-006 (maps/pass-006.json = maps/current.json = analysis/state.json, sha256 9258a530...66e4; generated/pass-006),
  byte-identical. pass-005 and all earlier checkpoints are preserved.
- Commentary: strict audit passed, 1194/1194 entries, 1136 units; game.asm sha256 f66010d1...13d1. Handoff analysis/handoffs/round-006-commentary.md.
- Editorial limit: all bank 10-15 code was reread this round; data tables, scripts, sound data and CHR notes carry earlier review credit.
- archive-options.json: retains all handoffs and analysis/residual-fallback.md; omits round-1..5 commentary snapshots; game object preserved.
  All Markdown is accounted for. No archive, publication or cleanup was run.
- Toolkit issues: TK-001 only (minor, unchanged).
