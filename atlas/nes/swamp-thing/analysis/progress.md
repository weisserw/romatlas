# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized workspace, no input checkpoint or incoming leads. Baseline pending.

## Pass 001 • disassembly • incomplete

ROM classification: 99.98% (262110 / 262160 bytes classified; 50 bytes unknown).

1246 annotated regions all carry evidence. Of 17348 instruction starts, 6736 were fetched in sampled frames (4386 in natural runs, 2350 only after edits). Fetched instructions span 14405 bytes. Other code follows static contracts. CHR counted separately in 8 KiB physical groups. No incoming leads. See [evidence and handoff](d1/notes.md), [scenarios](scenarios.json) and [exact residuals](d1/unknown.json), half-open physical file offsets in decimal.

[Baseline verification](baseline-verification.json) and [pass-001](pass-001-verification.json) both byte-identical. Internal map.validate, save and export succeeded. Checkpoint map SHA-256 07c6803c6a5b2b2da164eaa6da2ca84feb531c17f9a7a84bc696ef7fd534303c rebuilt [source](../generated/pass-001/game.asm) to the original 83423caace3e85600182369a3f1d2e34a23dd768bde636afaf2cfa512c8a2f42. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary review pending.

| Physical range or bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 5248 | 2938 | 8186 | 6 |
| PRG 1 | 3142 | 5046 | 8188 | 4 |
| PRG 2 | 4194 | 3989 | 8183 | 9 |
| PRG 3 | 9 | 8183 | 8192 | 0 |
| PRG 4 | 4572 | 3609 | 8181 | 11 |
| PRG 5 | 2195 | 5989 | 8184 | 8 |
| PRG 6 | 2873 | 5318 | 8191 | 1 |
| PRG 7 | 1424 | 6765 | 8189 | 3 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 9 | 8183 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 9 | 8183 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 9 | 8183 | 8192 | 0 |
| PRG 14 | 6797 | 1394 | 8191 | 1 |
| PRG 15 | 6501 | 1684 | 8185 | 7 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |
| All | 36982 | 225128 | 262110 | 50 |

### Round 1 — commentary active

Input [pass-001](pass-001-verification.json), byte-identical. [Disassembly handoff](d1/notes.md) has 33 open intervals and no incoming or outgoing lead IDs. Percentage reported.

### Round 1 • commentary handoff

[Current-source review](../commentary/progress.md) covers all annotated bytes and explains the 50 unknown bytes without classifying them. [Rebuild](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. [Redirect](../commentary/uncertainties.md) can test the stored effect handler at file $c574, overlapping modulation paths at $e2f3, direct fallback award at $1e50c and remaining event, transition and return boundaries. Classification, map, scenarios and execution counts unchanged. Editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 — redirect active

Coordinator checked the reading copy at CheckScreenEvents (packed counts, Y exemptions and inclusive endpoints), ReadSpawnRecord (stack cursor, sentinel and slot-dependent motion), DecodeBackdrop (palette and PRG choice, repeat/literal/incrementing runs and counter wrap). Clear local stages and symbols, no address suffixes found there. Verified source digest matches. Input pass-001, commentary b62f5234, no existing lead IDs.

### Round 1 • redirect research

Input verified pass-001 and reviewed b62f5234. [Plan](redirect/r1/plan.md) and unchanged 50-byte complement. Three vector contracts and selector counts checked against primary bytes. Comparing variant tails and split references before combining proposals. No map or emulator changes.

### Round 1 • redirect handoff

Pass-001 unchanged at 262110 / 262160 classified. [Ledger](leads.json) and [report](redirect/r1/report.md) propose 33 Static bytes for independent disassembly review, none accepted in redirect. R1-Award, R1-Held, R1-Duty, R1-Ordinal, R1-Depth, R1-Spare and R1-Exit ready. Preserve E2F6 alternate fetch and distinguish excess selector instructions from record extent. [Residual review](investigation.md) retains 17 ambiguous bytes even if all seven are accepted. No scenario changes. No toolkit issues found.

### Round 2 — disassembly active

Input pass-001 and seven ready R1 leads listed above. Prior commentary retained for carryover.

## Pass 002 • disassembly • incomplete

ROM classification: 99.99% (262143 / 262160 bytes classified; 17 bytes unknown).

[Static review](d2/notes.md) verified R1-Award, R1-Held, R1-Duty, R1-Ordinal, R1-Depth, R1-Spare, R1-Exit. Added 31 code and two data bytes in 19 intervals. All 1265 regions have evidence. [Ledger](leads.json) retains five blocked groups covering [14 gaps](d2/unknown.json). [Scenarios](scenarios.json) reused without new fetches. 6736 sampled instruction starts covering 14405 bytes including the alternate LDY at file E2F6, 4386 starts seen naturally and 2350 only after edits. Commentary pending.

map.validate, save and export succeeded. [Pass-002 verification](pass-002-verification.json) rebuilt [assembly](../generated/pass-002/game.asm) byte-identically to 83423caace3e85600182369a3f1d2e34a23dd768bde636afaf2cfa512c8a2f42. Map SHA-256 eeac49cc11b440d2764b5b2eb22a6049a53bc01187d4536fe37a29fd753f3cc1 matches internal store. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| Physical bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 5248 | 2940 | 8188 | 4 |
| PRG 1 | 3144 | 5046 | 8190 | 2 |
| PRG 2 | 4201 | 3989 | 8190 | 2 |
| PRG 3 | 9 | 8183 | 8192 | 0 |
| PRG 4 | 4581 | 3609 | 8190 | 2 |
| PRG 5 | 2203 | 5989 | 8192 | 0 |
| PRG 6 | 2874 | 5318 | 8192 | 0 |
| PRG 7 | 1427 | 6765 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 9 | 8183 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 9 | 8183 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 9 | 8183 | 8192 | 0 |
| PRG 14 | 6797 | 1394 | 8191 | 1 |
| PRG 15 | 6502 | 1684 | 8186 | 6 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |
| All | 37013 | 225130 | 262143 | 17 |

### Round 2 — commentary active

Input verified pass-002, all seven ready proposals accepted. Percentage reported. Preserve round 1 under analysis/round-1.

### Round 2 — commentary accepted, redirect active

Pass-002 unchanged. [Handoff](../commentary/progress.md) and [byte-identical verification](../commentary/verification.json) for source 8e14a54a. Checked SlowDutyCycle through ApplyDuty in the reading copy for overlapping entry, clock shifts and preserved flags, and PrepareRow for distinct binary and vertical wrap. Reused round 1 checks. No lead changes, 14 open intervals.

### Round 2 • redirect handoff

[Pass 002](pass-002-verification.json) eeac49cc, commentary 8e14a54a. [Plan](redirect/r2/plan.md) and [rejection review](redirect/r2/report.md). Compared canonical jump exits, adjacent returns, all acceleration and picture variants, actor order, cull-only entries and alternate indexed bases. Reviewed later checkpoint visits through the closing script. Updated five blocked leads, none ready. Counts unchanged from pass 002 above. 17 unknown bytes in 14 intervals, incomplete pending coordinator review. No new toolkit findings.

### Round 2 — coordinator rejection decision and final editorial acceptance pending

Accepted [redirect 2 review](redirect/r2/report.md) for terminal incomplete classification. I compared [primary rows](redirect/r2/check.txt) 69–147 and current source JumpingHazard, CheckJumpContact, LabIdle, FormFloors and AwardReturns. The two ActorState jumps share the same suffix but lack the independent arm geometry of R1-Exit. Their transfers work identically with or without a following return. Lab ID 8 already has a different job, so matching swamp placement alone cannot settle the intervening byte. Index 7 lies beyond the seven copied floors, which only rules out that specific consumer. E52E is a stacked predecessor, not the effective target. Adjacent real idle stubs elsewhere keep code plausible even in the four-byte run, and a repeated byte between closed paths could also be spare storage. This is structural ambiguity independent of natural play. The remaining boundaries and candidate read distances in the audit reveal no different discriminating constraint. No justified revised test or supported later milestone remains. No new lead IDs. Keep the 17 bytes unknown. Proceed to final editorial review on pass-002.

### Terminal handoff — round 2, pass-002, ROM incomplete

ROM classification: 99.99% (262143 / 262160 bytes classified; 17 bytes unknown).

37,013 code and 225,130 data bytes. Recounted distinct annotated bytes and compared the complement with [exact intervals](d2/unknown.json). Physical hex offsets including header are F12, F56, 1203, 1BB2, 2821, 2E8E, 4BC3, 4D89, 86A5, 9410, 1D06C, 1E53B–1E53E inclusive, 1EE49 and 1EE75. [Rejection review](redirect/r2/report.md) accepted above. [Ledger](leads.json) has seven verified and five evidence-limited groups, no ready leads. Reopen only on a discriminating inference or new evidence. [Progression](scenarios.json) includes RAM-assisted later stages and victory, with no claim of natural completion.

[Pass 002](pass-002-verification.json) and current store, portable map and frozen commentary inputs match. Configured store and map validations passed. [Editorial review](../commentary/editorial-audit.md), [audit](../commentary/audit.json) and [fresh verification](../commentary/verification.json) passed on source 82a19ed21190a0d53e4d2158eaa66144c9f677992b77ed36db6e918905e0b973, 1,279 regions and 1,652 units. Confirmed [reading copy](../commentary/reading-after.asm) includes current assembly, including the row decoder's terminator before vertical mode. ROM hash matches workspace identity. [No toolkit issues found](toolkit-issues.md).

[Archive options](../archive-options.json) account for all eleven additional Markdown paths. Eight preserved, only three identical historical copies of phase instructions omitted. US release evidence in [gameplay](gameplay.md). No archive, cleanup or publication performed.
