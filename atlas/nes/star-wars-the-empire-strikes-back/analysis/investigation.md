# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

### Round 1 redirect handoff · pass-001

[Ledger and evidence](redirect/r1/handoff.md), [checks](redirect/r1/check.log), [copy boundaries](redirect/r1/tails.log), [leads](leads.json). Added R1-01 through R1-11. Proposed 18 generic data bytes and nine static code bytes across all ten residuals, plus a correction to 694 already classified data bytes in pair 12. No classifications accepted in redirect. State unchanged at 32794 code, 491483 data, 27 unknown. No additional execution claims or new progression route needed. Independent disassembly review pending. [Report](toolkit-issues.md) — no toolkit issues found.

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

### Round 2 redirect handoff · pass-002

[Handoff](redirect/r2/handoff.md) and [reconciliation](redirect/r2/check.log). Empty complement, 32,803 code and 491,501 data. R1-01 through R1-11 remain verified, no new or changed [leads](leads.json). Cross-checked transfers and bounded audio policy indices against pair seven voice lists. Reused ending shortcut with no new execution claim. No structural conflict. Proceed to final editorial audit and verification. [Report](toolkit-issues.md) — no toolkit issues found.
