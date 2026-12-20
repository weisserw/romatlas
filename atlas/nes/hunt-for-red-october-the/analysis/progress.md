# Disassembly progress

Workspace initialized. Baseline verified (analysis/baseline-verification.json).

## Coordinator log
- Round 1, phase 1 (disassembly): started; input = empty state, output checkpoint pending (pass-001). Handoff path: analysis/handoffs/round-1-disassembly.md
- Round 1, phase 1: ACCEPTED by coordinator (independent region sum 262160/262160, no gaps/overlaps; pass-001 byte-identical; leads produced L1-L4).
- Round 1, phase 2 (commentary): started; input checkpoint pass-001. Handoff path: analysis/handoffs/round-1-commentary.md

## Round 1 disassembly (checkpoint pass-001)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Classified / unknown: header 16 / 0; PRG banks 0-F each 8192 / 0; CHR 8K banks 0-F each 8192 / 0.

By kind: code 29886, data 94189, text 4306, image 108336, padding 25443. 3449 regions.
22223 code bytes were fetched in 24 scenarios. Three used controller input only (boot-natural, dock-natural, pause-cheats); the other 21 used RAM patches and do not show natural reachability. Every fetched instruction lies inside a Code region on an instruction boundary.
A routine is marked Observed when any of its instructions ran; its evidence text gives the count.

Structure is settled more firmly than meaning. See investigation.md for the weaker claims.
Verification: pass-001 generated and rebuilt byte-identical (analysis/pass-001-verification.json).
Leads: none existed at the start; L1-L4 were added. Toolkit: see toolkit-issues.md.

## Coordinator log (continued)
- 2026-12-20: Round 1, phase 2 (commentary) RESUMED after interruption. commentary/source still equals pass-001; unapplied annotation drafts for banks A-F are in analysis/tools/commentary/. Same handoff path: analysis/handoffs/round-1-commentary.md
- Round 1, phase 2: worker finished the commentary; 3449 of 3449 entries reviewed, source byte-identical, editorial audit left pending. Leads L5-L8 added. Handoff: analysis/handoffs/round-1-commentary.md
- Round 1, phase 2 (commentary): ACCEPTED by coordinator. Own rebuild byte-identical, map/state/baseline checksums unchanged, source sampled in banks 2, 5, 9, A, C, E and CHR. Leads produced L5-L8. Handoff: analysis/handoffs/round-1-commentary.md
- ROM classification percentage reported to the user: 100.00% (262160 / 262160; 0 unknown).
- Round 1, phase 3 (redirect): started; input checkpoint pass-001 plus commented source. Attempt directory analysis/redirect/r1-behavior/, handoff path analysis/handoffs/round-1-redirect.md
- Round 1, phase 3 (redirect): ACCEPTED by coordinator. ROM, map and state checksums unchanged. No ready leads, no classification proposals, rejection review inspected and sound (remaining questions are intent, unread leftover data and absence of callers). Handoff: analysis/handoffs/round-1-redirect.md
- Decision: no round 2 disassembly (unknown complement empty, no byte or boundary proposal).
- Final acceptance (commentary follow-up + editorial audit): started; input = analysis/redirect/r1-behavior/comment-corrections.md. Handoff path: analysis/handoffs/final-acceptance.md
- Final acceptance: ACCEPTED by coordinator. Own audit run passed: byte-identical, 3449/3449 regions, 1686 units, editorial audit reviewed. ROM, map, state and baseline checksums unchanged.

## TERMINAL HANDOFF
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Whole-ROM complete: classification, maps, commentary, final editorial audit and byte-identical verification all done in round 1.
Final checkpoint pass-001; source commentary/source; listing commentary/reading-after.asm; leads analysis/leads.json (none ready); open behavior questions commentary/uncertainties.md.
archive-options.json is written. Archiving, publishing and cleanup were not authorized and not run.
