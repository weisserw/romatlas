# Disassembly progress

Whole-ROM classification and editorial acceptance are complete at pass-002. See [terminal handoff](#terminal-handoff) below. Earlier entries describe each checkpoint as it stood at the time.

## Round 1 • Disassembly in progress

Input is the initialized workspace, no baseline or prior checkpoint. No incoming leads. Worker d1 owns the first pass.

## Round 1 • pass-001 • Incomplete

ROM classification: 100.00% (393226 / 393232 bytes classified; 6 bytes unknown).

44803 code and 348423 non-code bytes across 1107 evidenced regions. Physical offsets include header. Execution covers 5,695 distinct PRG opcode locations (12,357 instruction bytes), including 4,262 naturally fetched locations (9,233 bytes). Map provenance separates the 3,124 additional bytes observed under RAM edits. No claim of natural reachability for these or static-only routines. Full editorial review pending.

|Physical bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|5894|2298|8192|0|
|PRG 1|7434|758|8192|0|
|PRG 2|2254|5938|8192|0|
|PRG 3|862|7330|8192|0|
|PRG 4|5527|2665|8192|0|
|PRG 5|3641|4551|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|4010|4182|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|3222|4970|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|2204|5988|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|3913|4279|8192|0|
|PRG 15|5842|2344|8186|6|
|CHR 0–31 each|0|8192|8192|0|

No incoming lead IDs. [Scenarios](scenarios.json) records real controller routes, stage initializer and ending experiments. [Instruction origins](instruction-origins.json) gives the first supporting path per physical instruction in decimal (integer predecessor or named root). [Candidate inspection](candidate-gaps.txt) records half-open non-code candidates, head/tail, reference counts and first indexed bases before role subdivision. Reproduce the review with survey.py and map1.py without the save flag. [Toolkit finding NES-01](toolkit-issues.md) covers the input schema mismatch.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. Internal map.validate and portable validation passed, [map](../maps/pass-001.json) SHA-256 3f9f44f095d5ec3b985dfe759cf983efacf15725a76589b3ec5a2f4cdd4bc5d3. [Assembly](../generated/pass-001/game.asm) retains raw emission for both unresolved spans.

Redirect should review $1E699–$1E69B (PRG 15, $E689 JMP $E546 beside a preceding unconditional transfer) and $1FFED–$1FFEF (PRG 15, $FFDD JMP ($FFFE) immediately before padded cartridge title). Both have plausible entry contracts but their short length and absent direct dispatch edge leave residual code-versus-data uncertainty. Check parallel object cleanup exits and the cartridge trailer convention, respectively. Reusing nearby branch and metadata structure is more promising than replaying stages. The two uncovered intervals alone explain the rounding to 100.00%.

## Round 1 • Commentary in progress

Worker c1 starts from verified pass-001. No incoming redirect IDs. Preserve the two unresolved spans for review.

## Round 1 • Commentary verified and redirect active

[Commentary handoff](../commentary/progress.md) from pass-001 covers all 1,109 inventory entries and 1,058 distinct units. [Verification](../commentary/verification.json) passed byte-identically and the reading copy was refreshed. No lead IDs consumed or issued. Worker r1 investigates the [remaining questions](../commentary/uncertainties.md) against unchanged pass-001.

## Redirect 1 • r1-fixed from pass-001

[Handoff](redirect/r1-fixed/handoff.md) and [evidence](redirect/r1-fixed/results.txt). Exact internal complement unchanged, 393226/393232 classified. Added [R1-contact and R1-vector](leads.json) as ready Static Code proposals, file $1E699–1E69B / CPU $E689 and $1FFED–1FFEF / CPU $FFDD, both bank 15. Six proposed, zero accepted here. Compared paired damage paths and exact duplicate exits, verified title and checksum boundaries independently of vector mechanics. Also established fixed sprite definitions, demo address ceiling and pair 3 crossing. Screened data transfers, service preconditions and biased references. No further plausible structural target identified. No new execution claims. [NES-01](toolkit-issues.md) remains one nonblocking confirmed issue. Next phase is independent disassembly review.

## Round 2 • Disassembly active

Input pass-001, R1-contact and R1-vector. Review both against the fixed-bank source and preserve reached-state evidence.

## Round 2 • pass-002 • Structural classification complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

All 1,109 internal regions have evidence and cover the image exactly once. 44,809 code and 348,423 non-code bytes. Both [leads](leads.json) verified as Static in PRG 15 with [null,null,14,15]. The two new roots supplement the unchanged pass-001 instruction origins. [Review script](pass2.py) checks the original pass-001 state, the fixed contracts and both decoded instructions. No gameplay rerun. [Prior scenarios](scenarios.json) cover ordinary play, password entry and gravity reversal, plus artificial later-stage, boss and ending visits. Further credits or expert play has no identified connection to either entry. Fetch counts remain 5,695 locations / 12,357 bytes, including 4,262 locations / 9,233 bytes in ordinary play and 3,124 additional bytes after edits.

|Physical bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|5894|2298|8192|0|
|PRG 1|7434|758|8192|0|
|PRG 2|2254|5938|8192|0|
|PRG 3|862|7330|8192|0|
|PRG 4|5527|2665|8192|0|
|PRG 5|3641|4551|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|4010|4182|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|3222|4970|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|2204|5988|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|3913|4279|8192|0|
|PRG 15|5848|2344|8192|0|
|CHR 0–31 each|0|8192|8192|0|

R1-contact at file $1E699–$1E69B joins $E546 via JMP from $E689. R1-vector at $1FFED–$1FFEF jumps indirectly from $FFDD through $FFFE to $FC00. Natural entry remains unknown for both. [Redirect evidence](redirect/r1-fixed/handoff.md) also supports refined data descriptions at $0FF14, $1C010 and $20000. Existing classifications and execution provenance preserved.

Internal map.validate passed, analysis.unknown returned zero and exported [map](../maps/pass-002.json) validated. [Verification](pass-002-verification.json) confirmed a byte-identical [rebuild](../generated/pass-002/game.asm). Map SHA-256 c99dc7abe0f11e01b727485bd52f841ce22fce8eaadc76d1a05680f908ab1681. [NES-01](toolkit-issues.md) remains one nonblocking input documentation issue. No new findings. Final completion awaits full current-source commentary, editorial audit and verification.

## Round 2 • Commentary active

Carry forward the reviewed source from pass-001 onto verified pass-002. Both R1 leads accepted, no new lead IDs.

## Round 2 • Commentary verified and redirect active

[Handoff](../commentary/progress.md) covers 1,109 regions and 1,065 distinct units from pass-002. [Verification](../commentary/verification.json) passed byte-identically. Reading copy refreshed. No new leads. Redirect checks the zero residual and remaining structural caveats on this checkpoint.

## Round 2 • Redirect complete

[pass-002 handoff](redirect/r2-check/handoff.md) confirms 393,232 classified bytes, 44,809 code and 348,423 non-code, zero residual. Both prior leads remain verified. No new proposals or accepted bytes. Frame selectors and copy sizes explain the two nonlocal sprite words as shared zero cells. Carry to editorial review. Reused existing scenarios and control-flow checks. [NES-01](toolkit-issues.md) remains nonblocking. No new issues.

## Final editorial acceptance active

Input pass-002 after r2-check. Recheck both shared zero reads, update the current commentary and perform final audit.

## Terminal handoff

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Final checkpoint [pass-002](pass-002-verification.json) contains 44,809 code bytes and 348,423 non-code bytes. The configured release binary validated the internal store and portable map. Both match the checkpoint and frozen commentary baseline, SHA-256 c99dc7abe0f11e01b727485bd52f841ce22fce8eaadc76d1a05680f908ab1681. Independent interval checks found no gaps or overlapping map entries. [R1-contact and R1-vector](leads.json) remain verified Static with no known callers. [Redirect 2](redirect/r2-check/handoff.md) found no remaining structural lead. The final source incorporates its shared sprite reads.

[Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed across 1,109 regions and 1,066 distinct units. The [source](../commentary/source/game.asm) rebuilt exactly to 0c38fe5bf1d049b868f4d746cf804b18852ad8b2724c58603bed85e22418c0d6. Checked the source hash, continuous unit coverage and [reading copy](../commentary/reading-after.asm) against current files. [Uncertainties](../commentary/uncertainties.md) concern semantics and use. Observed execution still covers 12,357 code bytes including 3,124 additional bytes after RAM edits. [Scenarios](scenarios.json) reached the ending animation artificially. Full credits and expert play remain unverified. [NES-01](toolkit-issues.md) is one confirmed nonblocking input documentation mismatch.

[Archive options](../archive-options.json) account for all 19 Markdown paths under the selection contract. Both redirect plans and handoffs and the prior commentary progress and uncertainties are selected. Only duplicate round-1 instruction files are explicitly omitted. All local evidence remains in place. No archive or publication performed.
