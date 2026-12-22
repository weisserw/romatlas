# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Input initialized workspace, no baseline checkpoint or incoming leads. Separate worker D1 assigned.

## Round 1 D1 disassembly, incomplete
ROM classification: 100.00% (40974 / 40976 bytes classified; 2 bytes unknown).

| Physical segment | Code | Data incl. Image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|16|0|
| PRG 0 |3479|4713|8192|0|
| PRG 1 |6368|1822|8190|2|
| PRG 2 |6526|1666|8192|0|
| PRG 3 |1062|7130|8192|0|
| CHR |0|8192|8192|0|
| Total |17435|23539|40974|2|

59 regions with Static evidence throughout. Code annotations use shared graph rationale, detailed source commentary pending. No incoming leads. Fixed NROM [0,1,2,3], offset = CPU minus $7FF0 for PRG. [Discovery roots](d1/batch.py) and [direct traversal](d1/static1.py) use reset $8258 (SEI, CLD, PPU wait) and NMI $82D6 (DMA, timers and RTI). IRQ $FFF0 overlaps sound data, excluded. First vector sweep 886 candidates. $83D6 active/setup dispatch via $8000 and $800E/$801C lists expands to 5421. $8AE5 clear states, $A844 pose, $A93B floor-specific and $ADE7 actor updates expand to 8007. $AE9E object and $D325 boss actions complete [8351 hypotheses](d1/candidates.json), seven indirect diagnostics, no budget exhaustion. Indexed consumers, adjacent table boundaries, handler-specific RAM access and returns into matching update loops support static entries independently of runtime selection. Candidate listing checked for conflicting targets, gaps and anomalous opcodes. $F87D LDX #8 makes BNE mandatory. Exclude spurious $F881/$F883/$F886, paired noise parameters before independently branched $F887. Add $D59F-D5A8 alternate random timer setup after RTS. Exact masked four-value lookup, all nonzero and BNE to shared $D5BA timer write, echoing adjacent selector. No live caller established. [Annotation record](d1/map1.py) details consumer and pattern checks including DMC, PPU and object records. Generic groups make no claim about unproven internal layouts.

[Scenarios](scenarios.json) and [local evidence](d1/) document ordinary menu/combat, all floors via shortcuts, final boss, ending and game over. 1783 normal and 2087 edited distinct sampled instruction starts, union 2344 (4840 instruction bytes) in recorded windows, all consistent with static map. Aggregate drops zero, individual events intentionally discarded at capacity zero. Initial 100-frame continuous trace exceeded 30 s and was discarded. Two-frame windows sufficed. Session-local snapshots, replay recipes preserved. Further similar play unlikely to resolve remaining pair.

Only gap file $3A44-$3A45 inclusive (PRG 1, CPU $BA34-$BA35). Both EA. Two parallel comparison arms end in JMP $BA36 before DEX/BPL at $BA36. Adjacent $BA15 is an executed-path NOP structurally. Skipped pair may be patch padding or separate executable no-ops. No direct edge to pair in static traversal. Redirect should compare local EA placement and alternate references to distinguish these possibilities. Classification of a skipped spacer may be supportable without assigning a specific original purpose.

[Baseline](baseline-verification.json), [first checkpoint](pass-001-verification.json) and [current pass-001b](pass-001b-verification.json) verified byte-identical. Corrected $FA36 label from pulse to DMC sequencing after checking $FB22. map.validate and exported map validation passed, [current source](../generated/pass-001b/), [map](../maps/current.json), [state](state.json). No blockers, [no toolkit issues found](toolkit-issues.md).

## Round 1 commentary active
Input pass-001b, no lead IDs. Current-source review assigned to C1.

## C1 commentary handoff, pass-001b

Current-source readability complete across all 59 classified regions, plus an explanatory review of the two-byte gap. [Scope and examples](../commentary/progress.md), [291 units](../commentary/review.json), [fresh byte-identical verification](../commentary/verification.json), [refreshed reading copy](../commentary/reading-after.asm). No classified-source gaps. Classification unchanged, editorial audit pending. Redirect question [C1-gap](../commentary/uncertainties.md) concerns the skipped pair at file $3A44..$3A45 inclusive, CPU $BA34..$BA35, fixed [0,1,2,3]. No other structural lead IDs. [No toolkit issues found](toolkit-issues.md).

## Round 1 redirect active
Input pass-001b and [C1](../commentary/progress.md), verified identical and reading copy refreshed, 60 ranges / 291 units. Investigate C1-gap.

## R1 redirect handoff, pass-001b after C1

[C1-gap ready](leads.json) for independent disassembly review. [Evidence and recipe](redirect/r1/review.md) combine exact shared jump destination, loop consumers, EA comparisons, indirect and stack checks, and saved trace counts. Propose Static Data at file $3A44–45, PRG 1 CPU $BA34–35 fixed [0,1,2,3]. Two proposed, zero accepted in redirect. D1 per-bank counts unchanged, 40,974 of 40,976 classified. No additional actionable avenues. Internal validation passed, no map changes. [No toolkit issues found](toolkit-issues.md).

## Round 2 disassembly active
Input pass-001b, R1 lead C1-gap for independent verification.

## Round 2 D2 disassembly, structural classification complete

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

| Physical segment | Code | Data including Image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|16|0|
| PRG 0 |3479|4713|8192|0|
| PRG 1 |6368|1824|8192|0|
| PRG 2 |6526|1666|8192|0|
| PRG 3 |1062|7130|8192|0|
| CHR |0|8192|8192|0|
| Total |17435|23541|40976|0|

[C1-gap](leads.json) verified. Reloaded pass-001b state and reproduced [R1 checks](redirect/r1/check.txt) before editing. Independently decoded 25 instructions from file $3A1D CPU $BA0D and each mapped code region in batches of up to 200 with analysis.decode under [0,1,2,3]. Only $BA22 and $BA31 feed $BA36, after parallel $04EA,X writes. DEX/BPL advances all eleven slots. Neither skipped EA has a mapped predecessor, unlike $BA15 entered from $BA13. A separate delay would require an alternate entry with X and a return frame. [Dispatch and stack checks](redirect/r1/review.md) support no such route. Accepted only the exact intervening file $3A44–45 inclusive, PRG 1 CPU $BA34–35, Static Data SkippedPair. Original intent unresolved. Reopen on conflicting entry or fetch evidence.

Reused [D1 gameplay](scenarios.json) including all floors, boss and edited ending. Sampled 2,344 starts covering 4,840 instruction bytes, unchanged. No new reachability claim. All 59 earlier annotations preserved, 60 Static regions with evidence and exact unique coverage in [state](state.json). Internal and exported validation passed. [Checkpoint pass-002](pass-002-verification.json) rebuilt [source](../generated/pass-002/) byte-identically. [Current map](../maps/current.json) hash matches [checkpoint map](../maps/pass-002.json). Next refresh commentary including former Unknown and finish editorial gates. [no toolkit issues found](toolkit-issues.md).

## Round 2 commentary active
Input pass-002, C1-gap accepted. Preserve C1 and migrate review.

## Round 2 C2 commentary handoff, pass-002

[C2](../commentary/progress.md) complete across 60 ranges and 291 units. Preserved [C1](round-1/commentary/) and updated SkippedPair and comparison semantics. Byte-identical verification passed and reading copy refreshed. No structural questions or deferred ranges. Redirect next, editorial audit pending. [No toolkit issues found](toolkit-issues.md).

## Round 2 redirect active
Input pass-002 and C2, C1-gap accepted. Check for remaining structural issues before final acceptance.

## R2 redirect handoff, pass-002 after C2

[Structural review](redirect/r2/review.md) confirmed D2 counts unchanged across all banks, 40976/40976 classified, empty unknown complement, 60 Static regions reviewed. Checked current transfer targets, dispatch, former gap and semantic uncertainties. [C1-gap](leads.json) remains verified. Zero new proposals or acceptances, no ready leads. Existing execution sample unchanged. [Checkpoint](pass-002-verification.json) and [C2 verification](../commentary/verification.json) hashes match. Proceed to final editorial audit and verification. [no toolkit issues found](toolkit-issues.md).

## Round 2 final editorial acceptance active
Input pass-002 C2 and R2. Zero unknown and no open lead IDs.

## Round 2 final editorial handoff, pass-002 after C2 and R2

[Editorial review](../commentary/editorial-audit.md) accepted all 60 ranges and 291 units. Clarified the IRQ word as SampleLengths+4 without inferring a handler. [Audit](../commentary/audit.json) passed with fresh byte-identical verification and checked reading copy. [Semantic limits](../commentary/uncertainties.md) remain. No deferred work, new leads or changes to C1-gap. [No toolkit issues found](toolkit-issues.md).

## Terminal handoff — round 2, pass-002

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and editorial acceptance complete. The 60 annotated regions partition the image into 17,435 Code, 15,349 Data and 8,192 Image bytes. The [validated map](../maps/current.json), internal state, pass-002 map and frozen commentary inputs match exactly. The [checkpoint](pass-002-verification.json) and [final audit](../commentary/audit.json) both confirm byte identity. The [reading copy](../commentary/reading-after.asm) contains the audited assembly. All 291 reviewed units partition their regions. [C1-gap](leads.json) verified, no remaining proposals. Runtime samples cover 4,840 instruction bytes. [Edited progression](scenarios.json) includes the ending. Natural completion and [uncertain semantics](../commentary/uncertainties.md) remain distinct from structural coverage.

[Archive options](../archive-options.json) preserve six additional research and handoff documents. Only the three superseded round-one instruction copies are excluded from the additional Markdown selection. No archive or publication performed. [No toolkit issues found](toolkit-issues.md).
