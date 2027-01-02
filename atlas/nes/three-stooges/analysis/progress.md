# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly underway

Input initialized workspace 0b663a44, no prior checkpoint or leads. Baseline pending.

## Pass 001 counts from internal regions

|Physical group | Code | Data incl. images/text | Unknown |
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|0|8192|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|2251|5941|0|
|PRG 5|6559|1633|0|
|PRG 6|0|8192|0|
|PRG 7|0|8192|0|
|PRG 8|0|8192|0|
|PRG 9|0|8192|0|
|PRG 10|0|8192|0|
|PRG 11|0|8192|0|
|PRG 12|0|8192|0|
|PRG 13|0|8192|0|
|PRG 14|5966|2224|2|
|PRG 15|3714|4476|2|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|
|Total|18490|243666|4|

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

3411 distinct sampled opcode offsets, 7061 instruction bytes with Observed provenance, including operands. 681 annotations carry evidence. No execution claim for Static bytes.

## Pass 001 handoff — incomplete

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. Internal [state](state.json) validated, [map](../maps/pass-001.json) validated, generated [source](../generated/pass-001/game.asm) awaits commentary. No incoming leads. [Investigation](investigation.md) documents mapper contracts, static decoder, inline barriers, callback and dispatch analysis. Static confidence 0.98, Observed 1.0. [Gameplay](gameplay.md), [routes with incremental gains](scenarios.json), [sampled execution contexts](d1/play.json). Natural menu, board and oyster play gained 1644 unique opcode offsets. Patched day and job routes added 1767, covering the wedding and low-cash End, pies, boxing, hospital, trivia and slap screens. Extended pie test added zero. Exact presses, releases and budgets in ledger. No natural late progression claimed.

Unclassified physical offsets 0x1D9E1–0x1D9E2 inclusive near controller dispatch, 0x1F889 isolated RTS, 0x20009 zero before vectors. See investigation for alternatives and test ideas. Rounding does not satisfy completion. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk check at handoff about 19 GiB free, local first-pass analysis files 21 MiB, no dedicated scratch dumps.

## Round 1 — commentary underway

Input pass-001, verified identical. Four residual bytes independently counted. No incoming redirect leads.

## Round 1 — commentary handoff

Input and output structural checkpoint pass-001 unchanged. [Source review](../commentary/progress.md) covers all 684 entries and 841 unit records, including the four unexplained bytes. [Rebuild](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. [Redirect questions and two static trigger contracts](../commentary/uncertainties.md). No incoming or newly assigned lead IDs. No pending current-source ranges. Final editorial audit deferred. Structural classification still incomplete.

## Round 1 — redirect underway

Input pass-001 with verified commentary. Coordinator checked PlayVoice, OysterFrame, DecodeScreenToken and NextVideoRecord in the reading copy for stage explanations, packed fields, bounds and names. No blocking gaps found. Empty incoming lead ledger.

## Round 1 redirect handoff — pass-001 unchanged

[Attempt r01-fixed](redirect/r01-fixed/review.md) checked all mapped instructions and three residual intervals against local data conventions, alternate execution and return contracts. [Ledger](leads.json) adds R1-ring and R1-vector ready for independent review, R1-sound blocked. Proposed 3 Static Data bytes, accepted 0, still 4 unknown. No new runtime observations. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No scratch generated.

## Round 2 — disassembly underway

Input pass-001. Review R1-ring and R1-vector. Preserve R1-sound reasoning and all prior evidence.

## Pass 002 — incomplete

|Physical group|Code|Data incl. images/text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|0|8192|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|2251|5941|0|
|PRG 5|6559|1633|0|
|PRG 6|0|8192|0|
|PRG 7|0|8192|0|
|PRG 8|0|8192|0|
|PRG 9|0|8192|0|
|PRG 10|0|8192|0|
|PRG 11|0|8192|0|
|PRG 12|0|8192|0|
|PRG 13|0|8192|0|
|PRG 14|5966|2226|0|
|PRG 15|3714|4477|1|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|
|Total|18490|243669|1|

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

[State](state.json) and [export](../maps/current.json) validated. [Pass-002 verification](pass-002-verification.json) byte-identical. [Source](../generated/pass-002/game.asm) ready for commentary. All 681 prior records retained, two Static Data additions at confidence 0.95. All 683 have evidence. Execution unchanged at 3411 sampled opcode offsets and 7061 Observed bytes. [Routes](scenarios.json) cover all four jobs, slap, trivia and both extreme endings. Deferred multiplayer and intermediate tier variations offer no specific test of the remaining sound byte. No additional runtime or artificial inputs. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 19 GiB free, no scratch output.

[Independent verification](d2/verify.py) from pass-001 and [prior reference audit](redirect/r01-fixed/results.txt). Fixed slots [*,*,14,15], [4,5,14,15] for lower game examples. [Lead outcomes](leads.json) follow.

* R1-ring verified as generic data [0x1D9E1,0x1D9E3). JMP ($1F) ends before the pair and BCS $D9D3 enters CLC/RTS after it. Dispatch reads from $D9D5. Compare TravelLeg increment and exit at two, paired biases indexed at $B80F and horizontal mask at $B314/$B31B. All 32 gated transformations agree with 00/0C. A preliminary assumption that opposing bits always yield neutral failed. On return $0D/$0E become up/down, exactly as EOR predicts. A BRK here could resume at CLC but has no supported service or calling convention. A $0C NOP overlaps the known return and continues into words. No claim of mask use.
* R1-vector verified as generic data [0x20009,0x2000A). Final STA $012E and RTS close initialization before zero and vectors. BRK would RTI immediately via $E8DA to $FFFB. INX, SRE $DAE4,X and INX wrap into zero page with no supported RAM continuation. No alignment claim.
* R1-sound remains blocked [0x1F889,0x1F88A), bank 15 $F879. Reused [rejection review](redirect/r01-fixed/review.md). The branch at $F866 resumes at PLA, unlike the four branches to neighboring double returns. An independent RTS stub and data separator both lack positive support. Reopen only with an independent convention, consumer or transfer. No direct PC test can decide this. No other unknown ranges.

## Round 2 — commentary underway

Input verified pass-002. R1-ring and R1-vector accepted. Review changed ranges and reuse verified credit.

## Round 2 — redirect underway

Input pass-002 with verified commentary. Reviewed RingInput, StartEffect and StartSound in reading copy including carry, leg masks, stacked IDs and pointer planes. No new source gaps. R1-sound remains to assess under rejection policy.

## Round 2 redirect — incomplete

[Pass-002 counts and verification](pass-002-verification.json) and per-bank breakdown above unchanged. [R1-sound review](redirect/r02-sound/review.md) and [results](redirect/r02-sound/results.txt) confirm the sole residual [0x1F889,0x1F88A), bank 15 $F879. Pattern reads end by $F848 and local spacing does not establish a separator. Independent RTS and data remain plausible. No ready [leads](leads.json), zero bytes proposed or accepted this redirect. No new emulator inputs, reachability claims, source or map changes. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 19 GiB free, no scratch generated.

## Coordinator terminal handoff — round 2, pass-002, incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

The percentage rounds up. Of 683 evidence-backed map regions, 18,490 bytes are code and 243,669 are non-code. The per-bank counts and separate sampled execution coverage above stand. Round 2 commentary preserved [round 1](round-1/commentary/progress.md) and incorporated the accepted R1-ring and R1-vector changes before redirect. No new IDs. [Lead outcomes](leads.json) are summarized here because the JSON ledger stays local.

I checked the [control analysis](redirect/r01-fixed/review.md), its [primary output](redirect/r01-fixed/results.txt), the ROM bytes and final source. At fixed bank 15 $F879 (physical 0x1F889), the second $60 has no entry from StartEffect. The branch over SaveMusic must recover the stacked ID before calling StartSound. All four nearby audio bypasses instead branch over a JSR and RTS straight to the second RTS. This rules out the same bypass here, leaving an independent stub possible. The opcode alone gives no separate routine contract. I inspected the [revised traversal](redirect/r02-sound/check.py) and reproduced its [output](redirect/r02-sound/results.txt). All 17 selections stop by $F848 for pattern reads. The failure of the proposed spacing rule and absence of supported data access leave no affirmative grounds to call the $60 a separator either. Unlike the vector gap, a single RTS would be coherent code. The [rejection review](redirect/r02-sound/review.md) supports stopping. R1-sound remains unresolved. Reopen with a supported entry, consumer or independent convention distinguishing those alternatives. There is no pending concrete test or unfinished phase.

[Final commentary](../commentary/progress.md) covers the new audio bounds and all current source. Checked [reading copy](../commentary/reading-after.asm) and [editorial audit](../commentary/audit.json), 684 intervals and 845 units accepted, including the explained unknown. [Checkpoint](pass-002-verification.json) and [commented source](../commentary/verification.json) rebuilt identically. Store and portable map validated, current and frozen inputs agree. [Document options](../archive-options.json) retain both redirect plans and reviews and the old commentary conclusions. Only duplicate round 1 procedural files omitted from the additional documents. No archive or cleanup performed. 19 GiB available, no scratch batch pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 disassembly — pass-003, user-authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The saved state, current export and frozen pass-002 agreed on the exact physical complement [[129161,1]]. All 683 prior regions remain unchanged, covering 262159 evidence-backed bytes. Execution coverage is unchanged.

The user expressly authorized a batch exception to structural proof for [0x1F889,0x1F88A) only. Region 684 maps that single byte as generic Data, Manual, confidence 0.0. Its meaning remains unknown. At fixed PRG 15 $F879, [R1-sound](redirect/r02-sound/review.md) could not distinguish an independent RTS from data. No new structural or reachability evidence. PRG 15 now has 3714 code, 4478 non-code including the exception, 0 unknown. All other bank counts stand.

[State](state.json) validated and matched the [export](../maps/current.json) and [checkpoint](../maps/pass-003.json). [Verification](pass-003-verification.json) confirmed a byte-identical rebuild. Hand off [pass-003 source](../generated/pass-003/game.asm) with the ambiguity preserved. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 commentary in progress

Input pass-003. Carry forward pass-002 review credit and reconcile the former R1-sound gap with the Manual annotation. No new structural leads.

## Round 3 commentary accepted, redirect closure

[Pass-003 review](../commentary/progress.md) reconciled the former gap and preserved all other source explanations. Fresh verification passed. Checked RingInput's horizontal bit test and indirect dispatch, BeginPattern's relative word lookup, ScheduleNote's nibble and page handling, DecodeScreen's bounded runs and the two paths through StartEffect. The [reading copy](../commentary/reading-after.asm) differs from round 2 only at the four lines explaining the exception. No new leads. Pass-003 proceeds to closure with no map gaps and no further research requested.

## Round 3 redirect closure — pass-003

Current and frozen maps match with zero gaps. Both [generated](pass-003-verification.json) and [commented](../commentary/verification.json) rebuilds report byte identity. Closure reused the [R1-sound review](redirect/r02-sound/review.md). The user-authorized Manual Data byte at physical [129161,129162), fixed PRG 15 $F879, remains ambiguous between data and an independent RTS. Its role and reachability remain unknown. No new investigation, ready [leads](leads.json), proposed changes or revised evidence claims. Strict audit passes to the coordinator.

## Round 3 terminal handoff — pass-003, complete under the batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence supports 262159 bytes. The sole exception is [[129161,1]], generic Manual Data by explicit user authorization. The [retained conclusion](investigation.md#round-3-disposition-of-r1-sound) preserves the unresolved RTS versus data question. No new structural proof or execution claims.

The configured binary validated both store and portable map. The [checkpoint](pass-003-verification.json) and [commentary](../commentary/verification.json) rebuilt byte-identically. Current and frozen inputs match pass-003. The [strict audit](../commentary/audit.json) passed for all 684 regions and 845 units. Editorial status confirmed completion without outstanding reasons. See the [reading copy](../commentary/reading-after.asm) and [review handoff](../commentary/progress.md).

Checked all 23 Markdown paths against the archive contract. [Options](../archive-options.json) retain the exception, verified game profile, both redirect plans and reviews, and the prior commentary handoffs and uncertainties. Only six historical copies of procedural instructions are marked for omission. No archive, publication or cleanup performed. 19 GiB available with no scratch batch pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
