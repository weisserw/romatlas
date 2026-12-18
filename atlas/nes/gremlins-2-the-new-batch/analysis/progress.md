# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no checkpoint or incoming leads. Baseline pending.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 99.63% (391767 / 393232 bytes classified; 1465 bytes unknown).

The [raw baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both rebuilt byte-for-byte. Internal map.validate returned ok. [Current map](../maps/current.json) and [checkpoint map](../maps/pass-001.json) at handoff have SHA-256 cd717f685286520abc5805e6ae7556286a267fb32df8a8e2a57da6bff46e694b. [Source](../generated/pass-001/game.asm) diagnostics are empty. 761 regions have structural evidence, 596 code, 133 data and 32 CHR image slices. Readability review pending.

No incoming leads. [Gameplay](gameplay.md) and [routes](scenarios.json) include ordinary NXRD to Stage 5-1, artificial middle stages, giant spider and closing cinematic. Traced 4,406 unique physical instruction starts covering 9,120 bytes, 3,511 starts on ordinary routes and 895 additional after edits. 15,713 accepted instructions total including static paths. [Evidence and exact residuals](pass1/notes.md) detail the dispatch and copied fragment questions. No toolkit issues found. See [report](toolkit-issues.md).

| Physical bank | Code | Data including image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 585 | 7607 | 8192 | 0 |
| PRG 01 | 727 | 7465 | 8192 | 0 |
| PRG 02 | 1336 | 6856 | 8192 | 0 |
| PRG 03 | 1035 | 7157 | 8192 | 0 |
| PRG 04 | 6485 | 1228 | 7713 | 479 |
| PRG 05 | 90 | 8102 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 1313 | 6020 | 7333 | 859 |
| PRG 08 | 2029 | 6163 | 8192 | 0 |
| PRG 09 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 4933 | 3259 | 8192 | 0 |
| PRG 11 | 5914 | 2154 | 8068 | 124 |
| PRG 12 | 5162 | 3030 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 8192 | 0 |
| PRG 14 | 3523 | 4669 | 8192 | 0 |
| PRG 15 | 832 | 7357 | 8189 | 3 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |
| CHR 16 | 0 | 8192 | 8192 | 0 |
| CHR 17 | 0 | 8192 | 8192 | 0 |
| CHR 18 | 0 | 8192 | 8192 | 0 |
| CHR 19 | 0 | 8192 | 8192 | 0 |
| CHR 20 | 0 | 8192 | 8192 | 0 |
| CHR 21 | 0 | 8192 | 8192 | 0 |
| CHR 22 | 0 | 8192 | 8192 | 0 |
| CHR 23 | 0 | 8192 | 8192 | 0 |
| CHR 24 | 0 | 8192 | 8192 | 0 |
| CHR 25 | 0 | 8192 | 8192 | 0 |
| CHR 26 | 0 | 8192 | 8192 | 0 |
| CHR 27 | 0 | 8192 | 8192 | 0 |
| CHR 28 | 0 | 8192 | 8192 | 0 |
| CHR 29 | 0 | 8192 | 8192 | 0 |
| CHR 30 | 0 | 8192 | 8192 | 0 |
| CHR 31 | 0 | 8192 | 8192 | 0 |
| Total | 33964 | 357803 | 391767 | 1465 |


### Round 1 commentary active

Input pass-001, map cd717f685286520abc5805e6ae7556286a267fb32df8a8e2a57da6bff46e694b. Count independently checked and reported. No incoming redirect leads.

### Round 1 commentary · pass-001 handoff

[Commentary](../commentary/progress.md) covers all 33,964 code and 357,803 noncode bytes. Five unknown intervals have boundary notes. Structural coverage and execution counts remain unchanged. [Verification](../commentary/verification.json) is byte-identical and the [reading copy](../commentary/reading-after.asm) is refreshed. No outstanding current-source ranges. Final editorial audit pending. [Redirect questions](../commentary/uncertainties.md) include an important distinction between loading picture $33 and dispatching a page, plus the copied IRQ, actor and contact sequences and the cleanup jump. No toolkit issues found. See [report](toolkit-issues.md).

### Round 1 redirect active

Input pass-001 and verified round 1 commentary, no prior leads. Investigate five residual intervals and closing text.

### Round 1 redirect · pass-001 handoff

ROM classification: 99.63% (391767 / 393232 bytes classified; 1465 bytes unknown).

Frozen state unchanged. [Exact complement and donor checks](redirect/r01/audit.txt), [evidence and handoff](redirect/r01/handoff.md), [leads](leads.json). R01-SPAWN, R01-BURST, R01-IRQ, R01-CONTACT and R01-RELEASE propose 1,402 code and 63 data bytes, 0 accepted in redirect. Exact copied instruction structure survives broken dependencies, with detached operands separated. Independent review needed for the isolated X-indexed cleanup tail. [Scenarios](scenarios.json) now include artificial credits, final END and logo, shop and game over. No toolkit issues found. [Report](toolkit-issues.md).

## Round 2 — disassembly active

Input pass-001, ready R01-SPAWN, R01-BURST, R01-IRQ, R01-CONTACT, R01-RELEASE. [Combined handoff](redirect/r01/handoff.md).

## Round 2 disassembly · pass-002 · structural classification complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Independent review](pass2/handoff.md) verified R01-SPAWN (604), R01-BURST (220), R01-IRQ (514), R01-CONTACT (124) and R01-RELEASE (3). All 761 prior regions preserved. Added 610 static instructions covering 1,402 bytes, 55 IRQ table bytes and eight detached operand bytes. All 777 regions have evidence (605 code, 140 data, 32 image). The isolated cleanup tail has no established caller. [Lead history](leads.json) and [boundary checks](pass2/check.txt) include the mask destination correction.

[Gameplay routes](scenarios.json) reused through assisted staff, END, logo, shop and game over. The saved windows contain 4,592 distinct physical starts covering 9,512 bytes, 3,511 starts on ordinary inputs and 1,081 more with edits. None of the 610 additions was fetched. Total decoded instructions 16,323. No new RAM or register writes this pass.

[Internal validation](pass2/validation.txt) passed. [Checkpoint](../maps/pass-002.json), current map and state SHA-256 6528323d487552ae0bd67a38c1ffa727a78f932c7a7e20c2ba872dc393420e1c. [Generated source](../generated/pass-002/game.asm) with empty diagnostics [rebuilt byte-identically](pass-002-verification.json). Current-source commentary and final editorial audit pending. No toolkit issues found. [Report](toolkit-issues.md).

| Physical bank | Code | Data including image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 585 | 7607 | 8192 | 0 |
| PRG 01 | 727 | 7465 | 8192 | 0 |
| PRG 02 | 1336 | 6856 | 8192 | 0 |
| PRG 03 | 1035 | 7157 | 8192 | 0 |
| PRG 04 | 6960 | 1232 | 8192 | 0 |
| PRG 05 | 90 | 8102 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 2114 | 6078 | 8192 | 0 |
| PRG 08 | 2029 | 6163 | 8192 | 0 |
| PRG 09 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 4933 | 3259 | 8192 | 0 |
| PRG 11 | 6037 | 2155 | 8192 | 0 |
| PRG 12 | 5162 | 3030 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 8192 | 0 |
| PRG 14 | 3523 | 4669 | 8192 | 0 |
| PRG 15 | 835 | 7357 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |
| CHR 16 | 0 | 8192 | 8192 | 0 |
| CHR 17 | 0 | 8192 | 8192 | 0 |
| CHR 18 | 0 | 8192 | 8192 | 0 |
| CHR 19 | 0 | 8192 | 8192 | 0 |
| CHR 20 | 0 | 8192 | 8192 | 0 |
| CHR 21 | 0 | 8192 | 8192 | 0 |
| CHR 22 | 0 | 8192 | 8192 | 0 |
| CHR 23 | 0 | 8192 | 8192 | 0 |
| CHR 24 | 0 | 8192 | 8192 | 0 |
| CHR 25 | 0 | 8192 | 8192 | 0 |
| CHR 26 | 0 | 8192 | 8192 | 0 |
| CHR 27 | 0 | 8192 | 8192 | 0 |
| CHR 28 | 0 | 8192 | 8192 | 0 |
| CHR 29 | 0 | 8192 | 8192 | 0 |
| CHR 30 | 0 | 8192 | 8192 | 0 |
| CHR 31 | 0 | 8192 | 8192 | 0 |
| Total | 35366 | 357866 | 393232 | 0 |

### Round 2 commentary active

Input pass-002, classification independently counted and reported. Preserve round 1 commentary and carry its valid review forward. All five R01 leads verified.

### Round 2 commentary handoff and redirect start

[Pass-002 commentary](../commentary/progress.md) covers all 777 regions and 1,118 units, 16,323 instructions. [Verified](../commentary/verification.json) byte-identical and reading copy refreshed, source 3de474560aa4f21b04532a897e85a5cae4f564208c8a328b551004c101508ba8. [Round 1](round-1/commentary/progress.md) preserved. No outstanding review ranges, no new leads. Redirect input pass-002 with [interpretive uncertainties](../commentary/uncertainties.md). Final editorial audit pending.

### Round 2 redirect · pass-002

[Handoff](redirect/r02/handoff.md) and [results](redirect/r02/results.txt) confirm the empty complement. Direct transfer checks found only previously documented displacements. Corrected mask and burst references agree with the existing boundaries. Sample $1C programs nine bytes of the adjoining uniform run, an editorial clarification. [Lead history](leads.json) retains five verified leads, zero ready and no structural changes. Final editorial audit pending. No toolkit issues found. [Report](toolkit-issues.md).

## Terminal handoff · round 2 · pass-002

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

35,366 code bytes, 95,722 other data bytes and 262,144 CHR bytes. All 777 regions have structural evidence. The 4,592 traced starts cover 9,512 bytes of code. Execution of the copied fragments and isolated cleanup jump remains unconfirmed. [Recorded scenarios](scenarios.json) distinguish ordinary inputs and assisted visits. The final credits transition used a separate shortcut.

[Checkpoint verification](pass-002-verification.json) and [current map](../maps/current.json) match SHA-256 6528323d487552ae0bd67a38c1ffa727a78f932c7a7e20c2ba872dc393420e1c. Both store and map validated. [Redirect 2](redirect/r02/handoff.md) found no new structural leads. [Lead history](leads.json) retains R01-SPAWN, R01-BURST, R01-IRQ, R01-CONTACT and R01-RELEASE as verified. Use [pass 002 corrections](pass2/handoff.md) for the 604-byte spawn group and MaskDestination attribution.

[Commentary](../commentary/progress.md), [editorial acceptance](../commentary/editorial-audit.md), [audit](../commentary/audit.json) and [final verification](../commentary/verification.json) cover all 1,118 review units and the byte-identical source. [Remaining uncertainties](../commentary/uncertainties.md) concern behavior and interpretation. No toolkit issues found. See the [toolkit report](toolkit-issues.md). About 24 GiB free, 1.5 MiB scratch retained. [Document selection](../archive-options.json) preserves research plans, results and handoffs and excludes only duplicated earlier preparation instructions among additional Markdown files. No archive, cleanup or publication performed.
