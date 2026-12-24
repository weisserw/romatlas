# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly handoff — incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

Initialized empty state → inspected ROM → verified raw baseline → pass-001. map.validate/save/export succeeded. [Checkpoint verification](pass-001-verification.json) validates maps/pass-001.json and byte-identical generated/pass-001, ROM SHA-256 6265344efdd04dafea97a36457479ac4c0750ee45fd66b251e7967b2138c6547. Map hash 0febb9d4fbef40838cef8ab5dace042cb90665e39c02106449707c8380caac9f. Unique internal regions cover 26292 code (9408 Observed, 16884 Static) and 235860 non-code (97483 Data, 7305 Text, 131072 Image). Header 16/0 classified/unknown. Physical PRG banks 0,2,4,6,8,10,12,14 each 8191/1. Banks 1,3,5,7,9,11,13,15 each 8192/0. CHR 0–15 each 8192/0. No input or output lead IDs.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) cover normal intro, stage 1 movement, shooting, weapon and pause, then artificial stages 1–5, credits and continue. Trace windows use zero retained detail except a short read diagnostic, intentional detail drops and zero aggregate drops. An initial timeout at frame 3 was discarded by reset and trace.clear. See r1/*.json for contextual samples, r1/*.ram and ppm for captures. Boot and menu at frames 180 and 432. ED80 sequence derives incoming $3E from $3C. NMI dispatch C19B jumps through $0F. Artificial area runs substitute E650, gate $39 bit 2, $01=06 to blank rendering as C2C1 would, script pointer F334, and $3E. E655 branches to EFE6 for 6, also exercised separately with $3C=1. Initial direct runs omitted blanking and displayed corrupt tiles. These captures support only actual sampled execution. Corrected area runs confirmed layouts. Further repeats yield few fresh PCs and no evidence for the reset gaps.

[r1/vectors.txt](r1/vectors.txt) shows static discovery from C000/C16A/C16B, 19 candidates and no diagnostics. [scan.py](r1/scan.py), [code.py](r1/code.py) and [build.py](r1/build.py) document physical contexts, bounded direct closure, reviewed envelopes and annotated evidence. Do not rerun writers over existing state. Checked all branch and absolute transfer boundaries, including F1BD to bank zero 80DC after C4AA. Alternate switched pair views retained on observed instructions. Fixed static views omit uncertain lower slots. High reset copies assume MMC1 high slot mapping on entry, then MMC1 reset selects fixed tail. Static code describes physical duplicates, not continued execution from switched copies. Stage routines repeat APU writes and indexed state logic. DDxx split callbacks from 826C/8274 explicitly support 84B5 return in pairs 3–5 and homologous layout in pair 2. Intro continuations share $C4 exits. Gaps inspected with indexed bases, cross-bank layouts, opcode runs and I/O signatures (r1/audit.py, gaps.py). This recovered a separate noise handler 25F7–264D. E92F candidate instead sits in repeated compressed records and fixed text false positives cross spaces. Static generic spans combine patterned records and uniform tails without claiming internal formats. Confidence 0.97 static and 1 observed. Reachability beyond samples open.

Exact complement at file hex 003F,403F,803F,C03F,1003F,1403F,1803F,1C03F. Each $40 at relative +2F follows JMP C030. All eight vector triplets instead name IRQ C16A. No direct branch, literal C02F pointer or sampled entry. Repetition of the prologue establishes duplication but does not by itself distinguish a dummy RTI from a trailer or alignment byte. Redirect should evaluate instruction role against reset-layout contracts and alternative vector conventions, including low alias 802F. No terminal rejection made. Next phase full current-source commentary, including static envelopes and data explanations. [Toolkit report](toolkit-issues.md) NES-001 one confirmed documentation/API mismatch, workaround buttons array, no blocker. Disk 22 GiB free, r1 evidence 9.1 MiB.

## Round 1 commentary handoff

ROM classification remains 100.00% rounded, 262152 / 262160 bytes, including 26292 code. [Commentary progress](../commentary/progress.md) covers all current source and the eight unresolved boundaries. [Review](../commentary/review.json) covers 640 entries and 622 distinct physical units. [Fresh verify](../commentary/verification.json) passed byte-identically and [reading copy](../commentary/reading-after.asm) was refreshed. No current-source readability backlog identified. Final editorial audit pending.

Redirect should review the repeated $40 at file $003F + n × $4000 for n=0..7. [Boundary evidence](../commentary/uncertainties.md) rules out a misleading indexed reference as a direct data read. The cell rule domain and source endpoints and the scene dispatch overlap are documented in commentary/progress.md. No leads changed or toolkit edits. [Toolkit report](toolkit-issues.md) still has one nonblocking NES-001 input mismatch, no new findings. Disk 22 GiB free, 5.6 MiB commentary and 104 KiB local editing records. No capture scratch created.

## Round 1 redirect handoff, r1-reset — incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

Input and output pass-001, unchanged state SHA-256 0febb9d4fbef40838cef8ab5dace042cb90665e39c02106449707c8380caac9f, [verified export](pass-001-verification.json) and [verified current commentary](../commentary/verification.json). No leads consumed. [R1-return and R1-layout](leads.json) added blocked, none ready. Proposed 0, newly accepted 0. File $003F,$403F,$803F,$C03F,$1003F,$1403F,$1803F,$1C03F remain unknown. [Exact ledger](redirect/r1-reset/results.txt) and [rejection review](redirect/r1-reset/review.md) test the stack and mapper transitions, indirect aliases, displaced references and independent layout analogues. No discriminating code or generic non-code inference remains. [Scenarios](scenarios.json) cover later stages and both score routes. No new visit needed. Current-source readability complete, editorial audit pending. Coordinator review requested before terminal decision. [Toolkit report](toolkit-issues.md) unchanged, one confirmed schema mismatch NES-001 with workaround, no blockers or new findings. 22 GiB free, 24 KiB redirect evidence and no new scratch.

## Round 1 terminal handoff — classification incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

The coordinator accepts the [rejection review](redirect/r1-reset/review.md) for pass-001. Checked all eight bank rows and the transfer, run and target comparisons in the [ledger](redirect/r1-reset/results.txt) against the reset, interrupt and reflection paths in [game.asm](../commentary/source/game.asm). Each $40 at file $003F + $4000n for n from 0 through 7 follows the complete JMP $C030. Its repetition belongs to one copied prefix. A separate interrupt return is plausible, but the IRQ words support $C16A and the NMI dispatch still has saved registers above the return frame. Those findings exclude specific routes only. A latent one-byte handler fits the same space as an alignment byte. No independent spacing convention identifies generic data. Pairs 0–5 use separately bounded arrays, pair 6 skips index zero in TryAnotherAxis and pair 7 starts console initialization immediately after the gap. The editorial corrections leave those constraints intact.

No ready leads or unfinished tests remain. [R1-return and R1-layout](leads.json) retain the conditions for reopening if independent handler or layout evidence appears. The [scenarios](scenarios.json) include all five stage layouts and both score routes with artificial transitions identified. No distinct boss contract was found. Sampling includes patched runs and establishes no natural route through the whole game.

Final input and output remain pass-001. Revalidated internal store and portable map with the configured binary, reverified [checkpoint](pass-001-verification.json) byte-identically and checked frozen/current map identity. The [editorial audit](../commentary/editorial-audit.md) covers all 640 entries and 979 unit references. [Verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) reflect the final source. One confirmed input schema mismatch NES-001 has a working buttons-array alternative in the [toolkit report](toolkit-issues.md). No technical blocker. Archive options prepared locally. No archive or publication performed.

### Physical coverage at pass-001

Observed code is a subset of code. Non-code includes the header, data, text and CHR images. Counts use 8 KiB banks and physical identities.

| Physical bank | Code | Observed code | Non-code | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 0 | 16 | 0 |
| PRG 0 | 5311 | 1464 | 2880 | 1 |
| PRG 1 | 87 | 0 | 8105 | 0 |
| PRG 2 | 47 | 0 | 8144 | 1 |
| PRG 3 | 720 | 198 | 7472 | 0 |
| PRG 4 | 1606 | 24 | 6585 | 1 |
| PRG 5 | 0 | 0 | 8192 | 0 |
| PRG 6 | 1606 | 24 | 6585 | 1 |
| PRG 7 | 0 | 0 | 8192 | 0 |
| PRG 8 | 1606 | 24 | 6585 | 1 |
| PRG 9 | 0 | 0 | 8192 | 0 |
| PRG 10 | 1606 | 212 | 6585 | 1 |
| PRG 11 | 0 | 0 | 8192 | 0 |
| PRG 12 | 777 | 404 | 7414 | 1 |
| PRG 13 | 0 | 0 | 8192 | 0 |
| PRG 14 | 8052 | 4059 | 139 | 1 |
| PRG 15 | 4874 | 2999 | 3318 | 0 |
| CHR 0–15 each | 0 | 0 | 8192 | 0 |

## Round 2 disassembly handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a structural exception for the exact residual of at most ten bytes. Before writing, I verified the ROM hash, identical pass-001, current and state files, and the complete physical complement including the header. The eight [offset, length] pairs in decimal were `[[63,1],[16447,1],[32831,1],[49215,1],[65599,1],[81983,1],[98367,1],[114751,1]]`. These are file $003F, $403F, $803F, $C03F, $1003F, $1403F, $1803F and $1C03F, one byte each.

Each $40 after JMP $C030 could be an isolated RTI or an alignment byte. The [prior review](redirect/r1-reset/review.md) found neither an independent interrupt entry nor a distinguishing layout rule. R1-return and R1-layout remain blocked. No new tracing or reachability inference. Only these eight bytes received generic Data via map.annotate, Manual provenance, unknown meaning, no labels, confidence 0.5 to preserve uncertainty. The other 632 regions are unchanged.

Header 16/16 classified. PRG 0–15 and CHR 0–15 each 8192/8192 classified, zero unknown in every bank. Relative to pass-001, add one non-code byte to each even PRG bank. Code remains 26292 bytes including 9408 Observed. Non-code totals 235868 including eight by exception.

Internal map.validate and portable validation passed. State, current and [pass-002](../maps/pass-002.json) share SHA-256 913878ded854be9e2ba2d46d48391d6e576e68b3f882a19dfdc6ccc05702251a. [Checkpoint verification](pass-002-verification.json) confirms a byte-identical rebuild of the unchanged ROM. [NES-001](toolkit-issues.md) remains nonblocking. Carry the ambiguity forward into commentary and audit against pass-002.

[Retained exception record](manual-fallback.md)

## Round 2 commentary handoff — pass-002

[Current-source review](../commentary/progress.md) complete with no deferred ranges. All 640 entries reviewed. The eight Manual Data bytes remain semantically ambiguous. [Strict audit](../commentary/audit.json) passed, including the byte-identical rebuild and refreshed reading copy. No new redirect question. Prior work preserved in [round 1](round-1/commentary/).

## Round 2 terminal redirect — pass-002

Verified the input hash and sorted all 640 [pass-002](../maps/pass-002.json) regions. They partition file offsets [0, 262160) without overlap or gaps. Exact unknown complement `[]`. All 632 prior regions remain unchanged (262152 evidence-supported bytes). The only additions are the eight [Manual Data exceptions](manual-fallback.md) at $003F + k × $4000 for k = 0–7.

Reused the [rejection review](redirect/r1-reset/review.md) and [ledger](redirect/r1-reset/results.txt). Reset skips the byte, no independent interrupt frame supports RTI, and the biased read skips index zero. Neither alignment nor RTI is established. The exception changes coverage alone. [R1-return and R1-layout](leads.json) stay blocked. [Commentary](../commentary/progress.md) introduced no new evidence. No leads added, updated or ready. Terminal handoff for final audit.

## Round 2 coordinator acceptance — terminal pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The workflow is complete under the [user-authorized exception](manual-fallback.md). Structural evidence supports 262152 bytes. Eight Manual Data bytes still lack structural proof. Rechecked the eight ledger rows, reset jump, saved interrupt registers and descending reflection indices against the [rejection review](redirect/r1-reset/review.md). Neither candidate is established. No leads consumed or produced in round 2. The [lead history](leads.json) retains R1-return and R1-layout as unresolved hypotheses. Disassembly took pass-001 to pass-002. Commentary and redirect both entered and left at pass-002.

The configured binary validated the internal store and portable map and rebuilt [pass-002](pass-002-verification.json) byte-identically after redirect. Source, baseline and checkpoint maps match current state. All 640 [review entries](../commentary/review.json) match map IDs, offsets, lengths, kinds, views, labels and evidence. The [strict audit](../commentary/audit.json) passed for all 979 unit references and freshly [verified](../commentary/verification.json) the annotated source byte-identically. Checked the [reading copy](../commentary/reading-after.asm) against current source expansion. No pending editorial work. Observed execution remains 9408 of 26292 code bytes, including artificial scenarios. No additional gameplay claims.

[Archive options](../archive-options.json) retain the exception, original rejection review and historical commentary conclusions. Only duplicate instructions are omitted. Checked the game profile against the sources in [gameplay](gameplay.md). [NES-001](toolkit-issues.md) remains one confirmed nonblocking input schema mismatch with a buttons-array workaround. No new issues. At handoff 22 GiB free and no scratch directory. No archive, publication or cleanup performed.
