# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Redirect 1 • pass-001

[Static report and rejection review](redirect/r1/report.md), [primary comparisons](redirect/r1/audit.txt), [lead ledger](leads.json). Reconstructed all 33 unknown intervals from sorted store. Seven ready IDs covering 19 intervals and 33 proposed bytes. Five blocked groups covering 17 bytes at files F12, F56, 1203, 1BB2, 2821, 2E8E, 4BC3, 4D89, 86A5, 9410, 1D06C, 1E53B..1E53F exclusive, 1EE49 and 1EE75. No map edits or new observed execution. No additional actionable continuation found in this pass.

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

## Redirect 2 • pass 002

[Audit and rejection review](redirect/r2/report.md) covers [every remaining interval](d2/unknown.json) including placement controls and alternate readers. Five blocked [leads](leads.json) updated. No new proposals. Counts and observations unchanged. Incomplete.
