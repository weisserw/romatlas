# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized workspace, no baseline or incoming leads. Verification and output pending.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 99.99% (524277 / 524304 bytes classified; 27 bytes unknown).

Code 32794, data including text and header 491483. 1022 regions with evidence, 101 labels. Current-source commentary pending. Opcode samples account for 11707 distinct instruction bytes including 6097 in natural runs. Timing-only, summary-only and untraced intervals are excluded. Debug scenarios do not establish natural reachability.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical against workspace SHA-256. Internal [state](state.json) validated and saved, [current map](../maps/current.json) exported and [checkpoint map](../maps/pass-001.json) generated [source](../generated/pass-001/game.asm). Checkpoint map SHA-256 fbea17b3b3ff74ad8837661ed121f2a444226b64cdde767eaa9f47eb86ef4411. No incoming leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) cover natural startup, sound test, Force menu, dialogue and controller stage skip, then debug stage transitions, both final duels and terminal message. [Gameplay](gameplay.md) distinguishes guide hypotheses. [Handoff](pass1/handoff.md) records evidence, experiments, residual questions and deferrals.

Physical half-open unknown ranges in hex are [08006,08010), [1F6A5,1F6A6), [2EBB0,2EBB1), [38BC4,38BC5), [3925A,3925B), [3965D,3965E), [39709,3970A), [3B28D,3B28E), [3EC1D,3EC1F), [40002,4000A).

|8 KiB PRG|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|0|8192|8192|0|
|1|445|7747|8192|0|
|2|0|8192|8192|0|
|3|0|8182|8182|10|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|0|8192|8192|0|
|10|368|7824|8192|0|
|11|4337|3855|8192|0|
|12|0|8192|8192|0|
|13|0|8192|8192|0|
|14|0|8192|8192|0|
|15|1556|6635|8191|1|
|16|0|8192|8192|0|
|17|0|8192|8192|0|
|18|0|8192|8192|0|
|19|0|8192|8192|0|
|20|0|8192|8192|0|
|21|0|8192|8192|0|
|22|0|8192|8192|0|
|23|956|7235|8191|1|
|24|0|8192|8192|0|
|25|0|8192|8192|0|
|26|3757|4435|8192|0|
|27|0|8192|8192|0|
|28|5570|2618|8188|4|
|29|5616|2575|8191|1|
|30|4260|3932|8192|0|
|31|5929|2253|8182|10|

Header 16 data, 0 unknown. CHR pages 0–31 each 8192 data, 0 code and 0 unknown, equivalent to 256 MMC3 banks of 1024 classified bytes.

### Round 1 commentary active

Input pass-001, no lead IDs consumed or issued in disassembly. Verification of edited source pending.

### Round 1 commentary handoff

Pass-001 review covered 868 code, 147 data, seven text and ten unknown regions. [Scope and checked examples](../commentary/progress.md), [handoff](handoffs/round1-commentary.md), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json). Byte-identical rebuild confirmed against the workspace SHA-256. Classification, replay inputs and all ten residual ranges above are unchanged. No lead IDs consumed or issued. No toolkit issues found. Redirect questions remain in the handoff. Editorial audit pending.

Coordinator checked the reading copy at PlaySampleSlice through NextNibble (length, slice break, low-first codes and DAC), CullSpawn through CheckKindLimit (signed window and copy limits), ProjectSlot (margin and return carry), and the corrected ApplyPitchDelta negative path. Source hashes match verification.

### Round 1 redirect active

Input pass-001 and round 1 commentary. No outstanding lead IDs. Investigate ten gaps and classification concerns from the handoffs.

### Round 1 redirect handoff · pass-001

[Ledger and evidence](redirect/r1/handoff.md), [checks](redirect/r1/check.log), [copy boundaries](redirect/r1/tails.log), [leads](leads.json). Added R1-01 through R1-11. Proposed 18 generic data bytes and nine static code bytes across all ten residuals, plus a correction to 694 already classified data bytes in pair 12. No classifications accepted in redirect. State unchanged at 32794 code, 491483 data, 27 unknown. No additional execution claims or new progression route needed. Independent disassembly review pending. [Report](toolkit-issues.md) — no toolkit issues found.

### Round 2 disassembly active

Input pass-001 and [R1 proposals](redirect/r1/handoff.md), R1-01 through R1-11. Output and verification pending.

## Round 2 disassembly · pass-002 · structural coverage complete

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Code 32803, data including header and text 491501. 1032 regions with evidence, 101 labels. Checked contiguous physical extents. R1-01/02 verified 18 copied data bytes, R1-03 verified two carry-result instructions, R1-04 through R1-10 verified seven redundant RTS instructions, R1-11 corrected evidence for 694 existing data bytes. All Static. [Lead outcomes](leads.json), [independent review and handoff](pass2/handoff.md), [checks](pass2/review.log). No open structural lead. Full updated commentary and editorial audit pending.

Reused [scenarios](scenarios.json) through final message and restart. No new execution evidence or changed routes. Sampled instruction bytes remain 11707 including 6097 natural. Spare returns have no known entry. Full credits timing and natural playthrough unverified.

[Validated](pass2/apply.log) and saved [state](state.json), exported [current](../maps/current.json), [checkpoint](../maps/pass-002.json) SHA-256 d7de93467503cc06e769a7347331650a8a8fcca0207bf5cc3d1e3591b7fb0f8d. [Generated source](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

|8 KiB PRG|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|0|8192|8192|0|
|1|445|7747|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|0|8192|8192|0|
|10|368|7824|8192|0|
|11|4337|3855|8192|0|
|12|0|8192|8192|0|
|13|0|8192|8192|0|
|14|0|8192|8192|0|
|15|1557|6635|8192|0|
|16|0|8192|8192|0|
|17|0|8192|8192|0|
|18|0|8192|8192|0|
|19|0|8192|8192|0|
|20|0|8192|8192|0|
|21|0|8192|8192|0|
|22|0|8192|8192|0|
|23|957|7235|8192|0|
|24|0|8192|8192|0|
|25|0|8192|8192|0|
|26|3757|4435|8192|0|
|27|0|8192|8192|0|
|28|5574|2618|8192|0|
|29|5617|2575|8192|0|
|30|4260|3932|8192|0|
|31|5931|2261|8192|0|

Header 16 data. CHR pages 0–31 each 8192 data (256 MMC3 banks each 1024 data). No code or unknown in either.

### Round 2 commentary active

Input pass-002 after acceptance of R1-01 through R1-11. Preserve round 1 commentary and refresh current-source review.

### Round 2 commentary handoff · pass-002

[Review and examples](../commentary/progress.md) cover all 1,032 physical intervals after preserving [round one](round-1/commentary/) and rechecking eleven changes. All 15,044 instructions and data reviewed. Classification unchanged at 524,304 bytes, zero unknown. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. [Handoff](handoffs/round2-commentary.md) records reachability limits. No new leads or execution claims. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Coordinator checked LinkSpawnRecord and its spare return, StepPoseCopy and the vector boundary, and ResolveCellAddresses through PackCellUpload in the current reading copy. Quadrant selection, palette shifts, queue publication and the conditional lower-bank contract are explained locally. Source hashes match verification.

### Round 2 redirect active

Input pass-002, all R1-01 through R1-11 accepted, zero residual. Review any remaining conflicts before final acceptance.

### Round 2 redirect handoff · pass-002

[Handoff](redirect/r2/handoff.md) and [reconciliation](redirect/r2/check.log). Empty complement, 32,803 code and 491,501 data. R1-01 through R1-11 remain verified, no new or changed [leads](leads.json). Cross-checked transfers and bounded audio policy indices against pair seven voice lists. Reused ending shortcut with no new execution claim. No structural conflict. Proceed to final editorial audit and verification. [Report](toolkit-issues.md) — no toolkit issues found.

### Round 2 final acceptance active

Pass-002, no pending leads. Check the audio policy and ending distinctions from redirect r2, review names and run editorial acceptance.

### Terminal handoff · round 2 · pass-002

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Whole-ROM structural and editorial acceptance passed. The 1,032 evidence-bearing regions partition the image with 32,803 code and 491,501 data bytes. Store and portable map validation passed. Both match the [checkpoint](pass-002-verification.json) map and frozen commentary inputs. [Final handoff](handoffs/round2-editorial.md), [editorial findings](../commentary/editorial-audit.md), [audit](../commentary/audit.json), [verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) cover 1,717 reviewed units. Source hashes and reading expansion checked against the audited files. Rebuilt bytes match the original. The final audio request checks explain priority, cancellation and the playlist exception at the relevant branches.

All eleven [leads](leads.json) verified. No new IDs at acceptance. [Scenarios](scenarios.json) include artificial progression. Natural entry to seven spare returns, the carry-clear exit and the fixed pose copy remains unconfirmed. See [limits](../commentary/uncertainties.md). No toolkit issues found in the [report](toolkit-issues.md).

[Archive options](../archive-options.json) cover all 24 Markdown files under the script's selection rules, including eleven additional documents. Only superseded copies of three instruction files are marked for omission. No archive, cleanup or publication performed.
