# Disassembly progress

## Coordinator status
- Round: 2 (final)
- Round 1 disassembly: done. Output checkpoint pass-001 (byte identical). 100.00% (131088/131088). Leads consumed/produced: none. Coordinator rechecked region contiguity and evidence presence.
- Round 1 commentary: done, coordinator gate accepted (whole ROM readable, byte identical, review 596/596). Small carry-over for final acceptance: symbolic constants for leftover literals (e.g. `cmp #$31` = BOARD_CELLS in computer.asm; PatternBoard/VramWorkList/GlideScript offsets).
- Round 1 redirect: done. Produced ready leads R1-C1 (classification boundary) and R1-T1..T5 (commentary text). Tie sign and level 5 turn visited.
- Round 2 disassembly: done. R1-C1 verified/applied; output checkpoint pass-002 byte identical; 100.00% (131088/131088).
- Round 2 commentary: done, gate accepted. R1-T1..T5 verified/applied; source byte identical; 596/596 regions reviewed.
- Round 2 redirect: done. Classification leads: none; round 1 challenge review reaffirmed. Text leads R2-T1..T8 ready. No round 3 disassembly (map unchanged, would be empty).
- Final editorial acceptance: done. R2-T1..T8 verified/applied; commentary audit passed (596 regions, 291 units).
- Current phase: TERMINAL, whole-ROM complete. Output checkpoint pass-002. See analysis/handoffs/terminal.md; archive selection in archive-options.json. Archive not executed.
- History: workspace initialized 2026-12-29.

## Round 1 disassembly
Status: pass finished. Checkpoint pass-001, byte identical (analysis/pass-001-verification.json).

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Bank (16 KiB) | Code | Data | Unknown |
|---|---|---|---|
| iNES header | 0 | 16 | 0 |
| 0 | 93 | 16291 | 0 |
| 1 | 45 | 16339 | 0 |
| 2 | 93 | 16291 | 0 |
| 3 | 93 | 16291 | 0 |
| 4 | 93 | 16291 | 0 |
| 5 | 93 | 16291 | 0 |
| 6 | 93 | 16291 | 0 |
| 7 | 15692 | 692 | 0 |

- 596 regions, all with Static provenance and an evidence note. Fill ranges and a few unread tables have no label or no known reader.
- Execution coverage, separate from classification: 6594 of 7421 statically found instructions were fetched in the traced
  scenarios, many of them after RAM edits. No fetched ROM instruction lies outside the mapped code. Tracing was sampled,
  so "not executed" in `stats.py x` does not mean unreachable.
- Incoming leads: none. Outgoing classification leads: none.
- Formats, bounds and static-only claims: analysis/investigation.md. Scenarios: analysis/scenarios.json. Tools: analysis/tools/README.txt.
- Toolkit issues: TK-001 (missing feature, not blocking), analysis/toolkit-issues.md.
- Labels and comments are first versions. The commentary review and the final editorial audit are still to be done.

## Round 1 commentary
Status: finished for the current source. Whole ROM covered, remaining ranges none, rebuild byte identical
(commentary/verification.json). Bank 7 was read instruction by instruction; banks 0-6 were reviewed by format and consumer.
- review.json: 596 of 596 regions and 291 code units reviewed. The final editorial audit is still pending.
- No classification corrections. Corrected claims and six questions for redirect: analysis/handoffs/round-1-commentary.md.
- Uncertain points: commentary/uncertainties.md. Toolkit issues: no new ones.

## Round 1 redirect
Status: finished, input checkpoint pass-001. Map, state, source and ROM unchanged.
- Classification stands: no byte changes between code and data. One boundary proposal, R1-C1 (end of PeriodTable in bank 1).
- Commentary corrections: R1-T1 to R1-T5 in analysis/leads.json. The most important is R1-T1: ties in the computer search
  follow a call counter, not a random bit.
- The six commentary questions are answered; the tie sign and a level 5 computer turn have been visited.
- Review and open points: analysis/handoffs/round-1-redirect.md. Evidence: analysis/redirect/round-1/. Toolkit issues: none new.

## Round 2 disassembly
Status: finished. Input pass-001, output checkpoint pass-002, byte identical (analysis/pass-002-verification.json).

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Bank (16 KiB) | Code | Data | Unknown |
|---|---|---|---|
| iNES header | 0 | 16 | 0 |
| 0 | 93 | 16291 | 0 |
| 1 | 45 | 16339 | 0 |
| 2 | 93 | 16291 | 0 |
| 3 | 93 | 16291 | 0 |
| 4 | 93 | 16291 | 0 |
| 5 | 93 | 16291 | 0 |
| 6 | 93 | 16291 | 0 |
| 7 | 15692 | 692 | 0 |

- R1-C1 verified and applied: PeriodTable is 72 words, not 80. Its last 16 bytes joined the $FF fill that follows.
- Only regions 183 and 184 differ from pass-001; the other 594 are identical. Counts per bank are unchanged.
- R1-T1 to R1-T5 are still ready for commentary. No gameplay was replayed.
- Toolkit issues: none new; TK-001 still stands (analysis/toolkit-issues.md).
- Handoff: analysis/handoffs/round-2-disassembly.md.

## Round 2 commentary
Status: finished for the current source. Input checkpoint pass-002. Whole ROM covered, remaining ranges none, rebuild byte
identical (commentary/verification.json).
- Round 1 commentary preserved in analysis/round-1/commentary; baseline prepared again from pass-002.
- R1-T1 to R1-T5 checked against the code and applied; no open leads.
- Understood literals replaced by symbols in all bank 7 files. Three wrong symbols found and corrected (no byte change).
- review.json: 596 of 596 regions and 291 code units reviewed. The final editorial audit is still pending.
- No classification corrections, no new questions for redirect, no new toolkit issues (TK-001 stands).
- Handoff: analysis/handoffs/round-2-commentary.md.

## Round 2 redirect
Status: finished, input checkpoint pass-002. Map, state, source and ROM unchanged.
- No classification lead, and no classification question with a credible next test. Round 1's review still holds.
- Eight text leads, R2-T1 to R2-T8, are ready in analysis/leads.json. The most important: sprite clipping described the wrong way
  round (R2-T1), the pad after an extra-turn prize (R2-T3), and loop passes given as frames (R2-T4).
- Another disassembly round is not justified; the leads concern commentary only. Toolkit issues: none new.
- Handoff: analysis/handoffs/round-2-redirect.md. Evidence: analysis/redirect/round-2/.

## Final editorial acceptance
Status: finished, `commentary.py audit` passed (commentary/audit.json). Input checkpoint pass-002; map, state and ROM unchanged.
- R2-T1 to R2-T8 confirmed and applied; no open leads.
- Further text errors of the same kinds were found and corrected: commentary/editorial-audit.md.
- 596 of 596 regions and 291 units reviewed, rebuild byte identical, reading copy refreshed. Toolkit issues: none new.
- Handoff: analysis/handoffs/final-editorial.md.
