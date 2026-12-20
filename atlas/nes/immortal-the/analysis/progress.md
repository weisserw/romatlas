# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace with no checkpoint or prior leads. Baseline pending.

## R1 disassembly result — pass-001 (incomplete)

ROM classification: 99.99% (393197 / 393232 bytes classified; 35 bytes unknown).

1243 regions with evidence. 42821 code, 350376 data including header and CHR. Observed instruction spans 16616 bytes, sampled in natural and artificial scenarios.

Bank | Code | Data | Unknown
---|---:|---:|---:
Header | 0 | 16 | 0
PRG 0 | 1590 | 6602 | 0
PRG 1 | 137 | 8055 | 0
PRG 2 | 0 | 8192 | 0
PRG 3 | 0 | 8192 | 0
PRG 4 | 0 | 8192 | 0
PRG 5 | 0 | 8192 | 0
PRG 6 | 0 | 8192 | 0
PRG 7 | 0 | 8192 | 0
PRG 8 | 0 | 8192 | 0
PRG 9 | 0 | 8192 | 0
PRG 10 | 6063 | 2129 | 0
PRG 11 | 5545 | 2647 | 0
PRG 12 | 7545 | 644 | 3
PRG 13 | 7568 | 622 | 2
PRG 14 | 7825 | 364 | 3
PRG 15 | 6548 | 1617 | 27
CHR 0–31 each | 0 | 8192 | 0


Round 1 disassembly from initialized empty map via [baseline](baseline-verification.json) to [pass-001](pass-001-verification.json). Validated internal state and [export](../maps/pass-001.json), byte-identical [assembly](../generated/pass-001/game.asm). No lead IDs consumed or produced. [Investigation](investigation.md#r1-methods-and-limits) records paired MMC3 contexts, static flow, dispatcher analysis, table evidence and exact residuals. [Scenarios](scenarios.json) includes demo, player controls, seven stage IDs via first-level start and later RAM certificates, transition and artificial completion. Boss, epilogue and credits unconfirmed. [Toolkit report](toolkit-issues.md) lists NES-01, one nonblocking missing validation feature. No toolkit edits.

Next phase commentary on pass-001. Readability and editorial review outstanding. Redirect should assess [remaining intervals](investigation.md#r1-exact-unresolved-file-intervals-hexadecimal-half-open), especially shifted sound wrapper, paired inventory overflow markers, isolated returns, and stack-dependent store path. Historical scripts under r1 assume the original empty map. Resume with state.json.

## Round 1 — commentary active

Input [pass-001](../maps/pass-001.json) matches current map. Coordinator confirmed ten gaps and the verification digest. No incoming redirect leads.

## Round 1 — commentary handoff

[Pass-001 commentary](../commentary/progress.md) complete for all current classified source. [Reading copy](../commentary/reading-after.asm) refreshed after [fresh byte-identical verification](../commentary/verification.json). Ten unknown intervals (35 bytes) explained and preserved. Redirect questions C1-TASK, C1-FULL, C1-EXIT, C1-STACK and C1-VOICE in [uncertainties](../commentary/uncertainties.md). No incoming leads. No map changes or final audit. [Toolkit issues](toolkit-issues.md) retains NES-01, a nonblocking missing feature.

## Round 1 — redirect active

Input pass-001 and verified round 1 commentary. Follow the five C1 questions and remaining progression opportunities.

## Round 1 redirect handoff — pass-001

[r1a plan](redirect/r1a/plan.md) and [findings](redirect/r1a/findings.md) extend [unchanged ten-interval ledger](investigation.md#r1-exact-unresolved-file-intervals-hexadecimal-half-open). Six [ready leads](leads.json) covering 35 bytes proposed, zero accepted in redirect. R1-VOICE displaced truncated wrapper and R1-TASK bounded triple propose 26 data bytes. R1-FULL paired error paths, R1-STACK bypassed slot setup, R1-HOOK and R1-EXIT recurring stubs propose nine code bytes. Independently assess weaker RTS and triple claims. 393197 / 393232 remain classified. [Scenarios](scenarios.json) adds artificial story, completion, final response with damaged room graphics and separate demo credits. No natural ending inferred. [Toolkit issues](toolkit-issues.md) unchanged. Next disassembly review batch, then current-source commentary and redirect. Historical records.py is append-only in intent and must not be rerun.

## Round 2 — disassembly active

Input pass-001, six R1 proposals from r1a. Reuse progression evidence including artificial endgame with damaged room graphics.

## Round 2 disassembly — pass-002 incomplete

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

1252 annotated regions. 42829 code and 350402 data. Observed spans unchanged at 16616 bytes. [Scenarios](scenarios.json) reused across natural play, later certificates, artificial final encounter with corrupted room graphics, epilogue, completion and separate demo credits. No new execution needed to discriminate these structural questions.

Bank | Code | Data | Unknown
---|---:|---:|---:
Header | 0 | 16 | 0
PRG 0 | 1590 | 6602 | 0
PRG 1 | 137 | 8055 | 0
PRG 2–9 each | 0 | 8192 | 0
PRG 10 | 6063 | 2129 | 0
PRG 11 | 5545 | 2647 | 0
PRG 12 | 7545 | 647 | 0
PRG 13 | 7570 | 622 | 0
PRG 14 | 7828 | 364 | 0
PRG 15 | 6551 | 1640 | 1
CHR 0–31 each | 0 | 8192 | 0

[Independent review and exact bounds](r2/review.md) and [lead history](leads.json). Verified R1-FULL paired BRK, R1-STACK index reset, R1-HOOK clustered RTS, R1-VOICE displaced copy data, R1-TASK small constants. R1-EXIT verified three of four RTS with analogous called stubs between routines. Only file 0x1F9E5 fixed $F9D5 remains blocked between debug RTS and mask table, where padding competes. No reachability inferred. Next commentary should update affected source including stale overflow and page comments, then redirect should review that single exception against independent layout evidence.

map.validate OK, state saved and [export](../maps/pass-002.json) verified by run.py checkpoint pass-002. [Byte-identical result](pass-002-verification.json) for [assembly](../generated/pass-002/game.asm). [Toolkit issues](toolkit-issues.md) unchanged, one missing request validation feature NES-01, nonblocking.

## Round 2 — commentary active

Input pass-002. Coordinator verified the map digest and one-byte complement. Carry pass-001 review with changed dependencies updated.

## Round 2 — commentary handoff

Pass-002 [current-source readability complete](../commentary/progress.md), [verified byte identical](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) refreshed. [Prior commentary](round-1/commentary/) preserved. All 393,231 classified bytes reviewed and the sole unknown explained. Redirect [C2-MASK](../commentary/uncertainties.md) at file 0x1F9E5, fixed $F9D5. No map change, new toolkit issue or final audit.

## Round 2 — redirect active

Input pass-002, verified commentary and C2-MASK. Assess the single deferred R1-EXIT case against the accepted cases.

## Pass-002 redirect R2a

[Reopened R1-EXIT](redirect/r2a/findings.md) at the sole unknown, fixed $F9D5. Matched mapper restore before odd palette table, odd displaced mapper and stage copy, and directly called returns of both parities. [Lead](leads.json) ready for independent disassembly review of one Static RTS. Zero accepted here. [Scenarios](scenarios.json) reviewed through completion and credits. No new toolkit issues, NES-01 nonblocking.

## Round 3 — disassembly active

Input pass-002, R1-EXIT reopened by r2a on comparative layout evidence.

## Round 3 disassembly — pass-003 structural classification complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

1253 evidence-backed regions, 42830 code and 350402 data. Observed spans unchanged at 16616 bytes. Reused [scenarios](scenarios.json) through later certificates, artificial final responses with damaged graphics, epilogues, completion and demo credits. No additional play could distinguish a redundant exit from a spacer through a known route.

Bank | Code | Data | Unknown
---|---:|---:|---:
Header | 0 | 16 | 0
PRG 0 | 1590 | 6602 | 0
PRG 1 | 137 | 8055 | 0
PRG 2–9 each | 0 | 8192 | 0
PRG 10 | 6063 | 2129 | 0
PRG 11 | 5545 | 2647 | 0
PRG 12 | 7545 | 647 | 0
PRG 13 | 7570 | 622 | 0
PRG 14 | 7828 | 364 | 0
PRG 15 | 6552 | 1640 | 0
CHR 0–31 each | 0 | 8192 | 0

[R1-EXIT verified](r3/review.md) at fixed $F9D5 [0x1F9E5,0x1F9E6) as Static redundant RTS by comparison with called exits and variable mapper/table alignment. Entry unresolved. [Lead history](leads.json) closed. [Checks](r3/pass3.py) preserve all prior regions. map.validate OK, state saved and exported, [pass-003 map](../maps/pass-003.json) matches state and [assembly](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json). [Toolkit report](toolkit-issues.md) retains NES-01, one nonblocking missing request validation feature. No new issues.

Next update commentary including the former unknown before BitMasks. Current-source review and final editorial verification remain outstanding.

## Round 3 — commentary active

Input pass-003. Coordinator verified the contiguous internal classification and exported checkpoint digest. Update the prior C2-MASK explanation.

## Round 3 — commentary handoff

[Pass-003 commentary](../commentary/progress.md) resolved C2-MASK with a static interpretation. No deferred ranges or new leads. [Verified](../commentary/verification.json) byte identical with refreshed [reading copy](../commentary/reading-after.asm). Prior source preserved under round-2.

## Round 3 — redirect active

Input pass-003 and verified commentary. Review closed R1-EXIT and empty physical complement before final acceptance.

## Round 3 — redirect handoff

[R3a](redirect/r3a/findings.md) matched internal state to pass-003 and checked current source targets and anonymous includes against prior evidence. Unknown complement [] across 393,232 bytes. Zero bytes proposed or accepted this redirect. R1-EXIT remains Static with no confirmed entry. [Leads](leads.json) unchanged, six verified and none ready. Patched later milestones covered, natural completion unverified. No new issue or actionable contradiction. Final editorial audit and verification pending.

## Round 3 — final editorial acceptance active

Input pass-003 and R3a closure. Check current naming and commentary, inventory, maps and fidelity.

## Terminal handoff — round 3, pass-003

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and final editorial acceptance complete. Internal regions span the image without overlaps or gaps. 42,830 code bytes and 350,402 data bytes include 16,616 observed code bytes in the combined natural and patched scenarios. [Checkpoint](pass-003-verification.json), [internal state](state.json), [export](../maps/current.json) and frozen commentary map checked against the original identity. Both configured store and map validation returned ok. [Six leads](leads.json) verified through [R3a](redirect/r3a/findings.md). No pending proposal.

[Editorial acceptance](../commentary/editorial-audit.md) corrected interpreter names and shared constants. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) matched the current [source](../commentary/source/game.asm) and original ROM byte for byte. Coordinator confirmed 1,253 reviewed regions, 1,665 unit records, coverage of every code byte, and an up-to-date [reading copy](../commentary/reading-after.asm). [Limits](../commentary/uncertainties.md) include the static spare return, some resource meanings and natural play through the ending. [Scenarios](scenarios.json) distinguish artificial endgame tests with incomplete room setup from ordinary play. [NES-01](toolkit-issues.md) remains one nonblocking missing input-validation feature.

[Archive options](../archive-options.json) preserve eleven additional reports and handoffs. Six superseded instruction copies are excluded from selection and remain on disk. All 27 Markdown paths accounted for under the toolkit selection rules. [Game metadata evidence](gameplay.md#release-and-readme-verification) checked. No archive, publication, toolkit changes or workspace cleanup performed.
