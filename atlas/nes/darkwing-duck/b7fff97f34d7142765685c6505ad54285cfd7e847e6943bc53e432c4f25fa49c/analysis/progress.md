# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log

- 2026-12-01: Coordinator started (goal.md). Round 1, phase: disassembly (prompts/disassembly.txt).
  Input checkpoint: none (fresh workspace; baseline not yet run). Disk free ~2.0G (93% used) — keep scratch small.

## Round 1 - disassembly pass (2026-12-01)

ROM classification: 96.95% (254160 / 262160 bytes classified; 8000 bytes unknown).

Status: incomplete (8000 PRG bytes unknown). Checkpoint `pass-001`: maps/pass-001.json,
generated/pass-001, analysis/pass-001-verification.json - ok=true, byte_identical=true
(map sha256 46c061bf97346f78154c2d42d8fe49e9af1de579a9f595acad56405b46c0990a).
Baseline: maps/baseline.json, generated/baseline (verified byte-identical, raw only).

Per-bank (8 KiB PRG banks; Code split Observed/Static):

| bank | code obs | code static | data | unknown |
|---|---|---|---|---|
| header | 0 | 0 | 16 | 0 |
| 0 | 0 | 0 | 7055 | 1137 |
| 1 | 0 | 8 | 8093 | 91 |
| 2 | 67 | 5500 | 1117 | 1508 |
| 3 | 0 | 4833 | 3134 | 225 |
| 4 | 1236 | 19 | 5536 | 1401 |
| 5 | 1299 | 849 | 5889 | 155 |
| 6 | 1907 | 274 | 5883 | 128 |
| 7 | 0 | 8 | 8132 | 52 |
| 8 | 875 | 216 | 5817 | 1284 |
| 9 | 18 | 8 | 7856 | 310 |
| 10 | 488 | 5 | 7612 | 87 |
| 11 | 0 | 8 | 7168 | 1016 |
| 12 | 2787 | 4924 | 452 | 29 |
| 13 | 697 | 4644 | 2788 | 63 |
| 14 | 4620 | 2139 | 1057 | 376 |
| 15 | 3519 | 1704 | 2831 | 138 |
| CHR | - | - | 131072 (Image) | 0 |

Totals: code 42652 (Observed 17513, Static 25139), data 80436 (+ CHR image 131072),
unknown 8000. Execution coverage (separate metric): 8056 observed instruction starts.
Evidence/method: analysis/investigation.md; scenarios: analysis/scenarios.json; leads
L-001..L-010 in analysis/leads.json; handoff analysis/handoffs/round-01-disassembly.md.
Toolkit findings: analysis/toolkit-issues.md (TK-001 confirmed bug: NES emulator.input
ignores button/pressed form; TK-002 confirmed/suspected trace.configure kinds issues;
TK-003 missing feature: discover stops at every JSR on banked mappers, budget key name).
No blockers.
- Round 1 disassembly DONE: checkpoint pass-001 (verified byte-identical). ROM classification: 96.95% (254160 / 262160 bytes classified; 8000 bytes unknown). Leads produced L-001..L-010; consumed none. Handoff: analysis/handoffs/round-01-disassembly.md. Percentage printed to user.
- Round 1, phase: commentary (prompts/commentary.txt). Input checkpoint: pass-001.
- Round 1 commentary: INCOMPLETE. Prepared commentary/ from pass-001; all 913 review entries and 548 units reviewed at routine/data level (RAM/fields/constants/routines/data/unknown notes across all banks); remaining gap = descriptive branch labels/in-body comments (mechanical @loop_/@skip_/@rts_ names remain). Fresh verify byte_identical=true; reading copy commentary/reading-after.asm. Redirect questions Q1-Q5 in commentary/uncertainties.md. Handoff: analysis/handoffs/round-01-commentary.md.
- Round 1 commentary pass A: INCOMPLETE (gate not met). All routines/data/RAM named; remaining: descriptive local branch labels (~1500 @loop_/@skip_/@rts_ + 341 _cont/_loop/_rts) and in-routine comments across all code except NMI/main loop/reset+bankswitch. Verified byte-identical; handoff analysis/handoffs/round-01-commentary.md. Resuming commentary phase (pass B).
- Round 1 commentary pass B: INCOMPLETE. All 1,904 address-only labels replaced by descriptive condition/role names (autolabel.py + hand names); hand names and in-body comments for fixed bank $C115-$FC3F and banks 4/5. Remaining: in-body comments/game-meaning branch names for 16K banks 6 ($8000-$B5EA), 1 ($8800-$B537), 2 ($8000-$ABA9), 3 ($8000-$8914). Fresh verify byte_identical=true; reading copy refreshed. Handoff Pass B section in analysis/handoffs/round-01-commentary.md.
- Round 1 commentary pass B: INCOMPLETE. All 1904 address labels renamed (autolabel.py + 568 hand names); fixed bank + banks 4,5 done to standard. Remaining: in-routine comments + role labels for bank 6 $8000-$B5EA, bank 1 $8800-$B537, bank 2 $8000-$ABA9, bank 3 sound driver $8000-$8914 (+ its RAM $CF-$D8,$0710-$077C), 54 fixed-bank condition labels. Verified byte-identical. Resuming commentary pass C.
- Round 1 commentary pass C: COMPLETE for current-source readability. Banks 3 (sound driver + work RAM, music/effect paths corrected), 2, 1, 6 and the fixed-bank leftovers now have role-named branches and in-body comments. Fresh verify byte_identical=true; reading copy refreshed; review 913/913 entries, 548/548 units. Editorial audit deferred to archive. New redirect questions Q6/Q7 in the handoff Pass C section.
- Round 1 commentary pass C: COMPLETE (gate met). All banks commented/labeled; byte-identical verify; reading copy commentary/reading-after.asm; new redirect questions Q6 (sound handlers $821E-$8251,$8515), Q7 (bank-4 $9800). Editorial audit reserved for final acceptance.
- Round 1, phase: redirect (prompts/redirect.txt). Input: checkpoint pass-001 + commentary handoff.
- Round 1 redirect (attempt r01-redirect-a): input checkpoint pass-001 (8000 unknown bytes). Whole unknown complement triaged; proposals partition all 8000 bytes (analysis/redirect/r01-redirect-a/proposals.json): 7,668 high-confidence (code 2,014: ending/stage-clear/tally/door continuations, bank-2 scene routines, $9800 drawer, sound handlers; data 5,654: stage map, spawn arrays, nametable scripts, sprite/sound tables), 326 medium (220 unreferenced-routine code L-018, 106 record-run data), 6 kept unknown ($F68F). Corrections: 0x11810-0x11817 data->code, 0x124fe-0x1250f runaway Observed code->data. Ready leads L-004, L-005, L-011..L-018, L-020; L-019 bosses in progress (section warp $5B/$9C/$66 works). Artificial runs: stage clear, ending scene entry, door text, boss section. Handoff analysis/handoffs/round-01-redirect.md. Recommendation: disassembly -> commentary -> redirect cycle. TK-004 added.
- Round 1 redirect DONE (attempt analysis/redirect/r01-redirect-a/). Ready leads L-004,L-005,L-011..L-018,L-020 (7668 B high + 326 B medium; 6 B $F68F left unknown). Open non-byte avenues: L-019 boss fights, ending completion. Handoff analysis/handoffs/round-01-redirect.md. Recommendation: new cycle.
- Round 2, phase: disassembly. Input checkpoint pass-001 + proposals analysis/redirect/r01-redirect-a/proposals.json.

## Round 2 - disassembly pass (2026-12-01)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Input: pass-001 state + redirect proposals analysis/redirect/r01-redirect-a/proposals.json.
- Checkpoint: pass-002 (maps/pass-002.json, generated/pass-002); verification
  analysis/pass-002-verification.json ok=true, byte_identical=true; map.validate ok;
  maps/current.json identical to analysis/state.json.
- Lead outcomes: L-004, L-005, L-011, L-012, L-013, L-014, L-015, L-016, L-017, L-018, L-020
  verified and applied (L-004 corrected to real entry $9800; L-020 Observed code -> data).
  Additionally $F68F-$F694 (6 B) classified Static code at confidence 0.5 (data-flow argument,
  see handoff). L-001/L-019 not attempted (reachability evidence only).
- Evidence: analysis/evidence/round-02/verify-log.txt and tools/; per-range list in
  analysis/handoffs/round-02-disassembly.md. No gameplay scenarios run this pass.

| bank (8K) | code obs | code static | data | padding | unknown |
|---|---|---|---|---|---|
| header | 0 | 0 | 16 | 0 | 0 |
| 0 | 0 | 0 | 8192 | 0 | 0 |
| 1 | 0 | 8 | 8184 | 0 | 0 |
| 2 | 67 | 5500 | 2625 | 0 | 0 |
| 3 | 0 | 4837 | 3355 | 0 | 0 |
| 4 | 1236 | 1131 | 5761 | 64 | 0 |
| 5 | 1299 | 925 | 5952 | 16 | 0 |
| 6 | 1907 | 332 | 5953 | 0 | 0 |
| 7 | 0 | 8 | 8184 | 0 | 0 |
| 8 | 875 | 705 | 6612 | 0 | 0 |
| 9 | 0 | 8 | 8184 | 0 | 0 |
| 10 | 488 | 16 | 7688 | 0 | 0 |
| 11 | 0 | 8 | 8184 | 0 | 0 |
| 12 | 2787 | 4924 | 481 | 0 | 0 |
| 13 | 697 | 4644 | 2851 | 0 | 0 |
| 14 | 4620 | 2506 | 1066 | 0 | 0 |
| 15 | 3519 | 1835 | 2838 | 0 | 0 |
| CHR | - | - | 131072 (Image) | 0 | 0 |

Totals: code 44882 (Observed 17495, Static 27387), data 86126, padding 80, CHR image 131072,
unknown 0. Remaining unknown ranges: none. Classification is evidence-backed but the lowest-
confidence claims (L-018 0.7, record run 0.75, $F68F 0.5) remain open to review; commentary for
the new ranges is pending, so the overall goal is still incomplete (commentary/editorial gates).
Toolkit findings: analysis/toolkit-issues.md (TK-001..TK-004 unchanged; no new toolkit issues found).
- Round 2 disassembly DONE: checkpoint pass-002 (verified byte-identical). ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Handoff: analysis/handoffs/round-02-disassembly.md.
- Round 2 disassembly DONE: checkpoint pass-002 (verified byte-identical). ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). All 11 leads verified/applied (L-004 start corrected to $9800; L-020 -> data; L-018 medium 0.7; $F68F-$F694 low-confidence 0.5 code). Handoff analysis/handoffs/round-02-disassembly.md. Percentage printed to user.
- Round 2, phase: commentary. Input checkpoint pass-002.
- Round 2 commentary DONE (pass-002): prior commentary preserved in analysis/round-1/commentary/, re-prepared and carried forward; all newly classified ranges named/commented, stale unknown-gap notes fixed; review 923/923 entries, 579/579 units reviewed; verify byte_identical=true; reading-after.asm refreshed. Remaining readability gaps: none (editorial audit pending). Handoff analysis/handoffs/round-02-commentary.md.
- Round 2 commentary: COMPLETE (gate met). 923/923 review entries, 579/579 units; byte-identical; handoff analysis/handoffs/round-02-commentary.md. Editorial audit reserved for final acceptance.
- Round 2, phase: redirect. Input checkpoint pass-002.
- Round 2 redirect DONE (r02-redirect-a, input pass-002, 0 unknown): L-008 conflict review negative (verified); $F68F/L-018 confirmed, no fetch, reachability unknown; L-015 record run consumer+extent found -> L-021 ready (SpawnTemplates/SpawnHealth labels + boundary split, 0 bytes); $F3-$F7 have no request source; boss contract solved (sections $02/$0E, BossDamage $EE) - stage-0 and final boss defeated, full ending to GameHalt / 'THE END' (terminal, no credits) observed artificially (816 Static starts fetched, none outside Code). Handoff analysis/handoffs/round-02-redirect.md. Recommendation: short cycle for L-021 (or apply at final acceptance), then final acceptance.
- Round 2 redirect DONE (analysis/redirect/r02-redirect-a/). L-008 generic data verified (no conflicting code evidence); $F68F & L-018 retained as code (reachability unknown); L-015 extent proven (105 records); bosses defeated & ending reached via RAM shortcuts (816 previously static-only instructions observed). Ready lead L-021 (split/label bank-8 spawn tables, no byte delta) + optional $F68F 0.5->0.6, $11 note fix. Handoff analysis/handoffs/round-02-redirect.md.
- Round 3, phase: disassembly (L-021). Input checkpoint pass-002.
- Round 3 disassembly DONE: checkpoint pass-003 (map sha256 c1cc0a49...2a18, verify ok, byte_identical=true). L-021 verified/applied (SpawnTemplates 0x10ac3-0x10c66, SpawnHealth 0x10c67-0x10e0a, Data/Static 0.9; 0x10a1a-0x10ac2 and 0x10e0b-0x10f0f generic data 0.75); $F68F-$F694 confidence 0.5->0.6. Byte counts unchanged (code 44882, data 86126, padding 80, CHR 131072; per-bank table unchanged from pass-002). No toolkit issues found this pass (analysis/toolkit-issues.md TK-001..TK-004 unchanged). Handoff analysis/handoffs/round-03-disassembly.md.
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Round 3 disassembly DONE: checkpoint pass-003 (verified byte-identical). ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). L-021 verified/applied (SpawnTemplates/SpawnHealth); $F68F conf 0.6. Handoff analysis/handoffs/round-03-disassembly.md. Percentage printed to user.
- Round 3, phase: commentary. Input checkpoint pass-003.
- Round 3 commentary DONE (pass-003): round-2 commentary preserved in analysis/round-2/commentary/, re-prepared and carried forward; SpawnTemplates/SpawnHealth layout + SpawnFromList consumer documented, spawn-list pieces named; stale boss/timed-room ($66 BossFlag -> TimedRoomFlag, doors -> timed rooms, boss rooms = even sections $02-$0E), ending ('THE END' permanent), $F3-$F7 (never requested) and $F68F (0.6) notes corrected; review 922/922 entries, 582/582 units; verify byte_identical=true; reading-after.asm refreshed. Remaining readability gaps: none (editorial audit pending). Handoff analysis/handoffs/round-03-commentary.md.
- Round 3 commentary: COMPLETE (922/922, 582/582; byte-identical; handoff analysis/handoffs/round-03-commentary.md).
- Round 3, phase: redirect. Input checkpoint pass-003.
- Round 3 redirect DONE (r03-redirect-a, input pass-003, 0 unknown): no classification changes, no ready leads. Q2 answered (SndReadByte high-window path never needed: headers <= $B3DD, music closure <= $AF10, 64-id traced sweep negative); natural boss route established (screen-flags low 5 bits -> SectionWarp via class-5 tile; odd section = mid-stage area, even $02+2k = boss) and reproduced on stage 0 (game-produced warp to $02 after artificial placement); TimerHud/HudSprites = RAM metasprite frames (count-1, layout id, tile/attr pairs); ending actors captured visually (tentative); L-018/$F68F caller scan negative; SectionWarpTbl_E593 is a sprite-palette id (rename). Commentary corrections listed for the editorial audit. Terminal review in analysis/handoffs/round-03-redirect.md. Recommendation: proceed to final acceptance (editorial audit + archive options).
- Round 3 redirect DONE (analysis/redirect/r03-redirect-a/): all open questions answered semantically; no ready leads; terminal review in analysis/handoffs/round-03-redirect.md. Coordinator inspected the review: sound (weakest claims $F68F 0.6 / L-018 / SndReadByte_HighWindow are reachability gaps with structural contracts; L-008 conflict scan reused on unchanged premises). No further cycle.
- Phase: final acceptance (editorial audit + r03 commentary corrections + verification). Input checkpoint pass-003.
- Final acceptance DONE (pass-003): round-3 redirect corrections applied (Q2 high-window path unused by data; boss route via screen-flag class-5 warp; HUD/TimerHud RAM metasprite frame format + named templates; tentative ending actors; SectionWarpTbl_E593 -> SectionSpritePalTbl plus 5 other misleading auto table names fixed). commentary.py audit: ok, editorial_audit=true, byte_identical=true, 922 regions / 939 units reviewed; map validate and store validate ok; reading-after.asm refreshed. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Handoff analysis/handoffs/final-acceptance.md.
- Final acceptance DONE: commentary audit ok/byte_identical/editorial_audit = true (922 regions, 939 units); map + store validate ok; r03 corrections applied; handoff analysis/handoffs/final-acceptance.md.
- Coordinator: archive-options.json written after inspecting /root/romatlas/scripts/archive.py contract (14 final documents selected: all phase handoffs + final-acceptance + round-1/2 commentary progress/uncertainties history; 6 omitted: verbatim toolkit template copies AGENTS/prompt/workflow.md under analysis/round-{1,2}/commentary/). No archive executed.
- TERMINAL HANDOFF (orchestration): ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Final checkpoint pass-003 (byte-identical). Caveats: $F68F-$F694 code conf 0.6, L-018 routines 0.7 (reachability unknown); some generic data 0.75; semantic residuals in commentary/uncertainties.md. Toolkit issues TK-001..TK-004 in analysis/toolkit-issues.md. Ready for archive (not executed).
