# Disassembly progress

Coordinator ledger (newest last). Game: Adventure Island II (NES, mapper 4).

| Round | Phase | Status | Input | Output checkpoint |
|---|---|---|---|---|
| 1 | disassembly | complete, 100.00% classified | generated/baseline (verified) | generated/pass-001 (verified) |
| 1 | commentary | complete, audit passed | generated/pass-001 | commentary/source (byte-identical) |
| 1 | redirect | complete; leads L6-L8 ready | commentary/source | analysis/redirect/r1-semantics |
| 2 | disassembly | complete, 100.00% classified | generated/pass-001 + L6-L8 | generated/pass-002 (verified) |
| 2 | commentary | complete, audit passed | generated/pass-002 | commentary/source (byte-identical) |
| 2 | redirect | complete; no research avenue remains; L12 and L14 ready | commentary/source | analysis/redirect/r2-review |
| 3 | disassembly | complete, 100.00% classified (labels and evidence text only) | generated/pass-002 + L14 | generated/pass-003 (verified) |
| 3 | commentary | complete, audit passed (L12 applied) | generated/pass-003 | commentary/source (byte-identical) |
| 3 | redirect | complete; accept as complete; four small comment corrections found (L15, since applied) | commentary/source | analysis/redirect/r3-acceptance |
| final | commentary | complete, audit passed (L15 applied) | generated/pass-003 | commentary/source (byte-identical) |

## Round 1 interruption note (2026-12-17)

An earlier worker was interrupted before writing a handoff. analysis/state.json is
still empty. It left reusable tools in scripts/ (trace.py static tracer, banks.py data
bank parser, refs.py, hunt.py code-likeness scan, mkmap.py map builder, play.py and
rpc.py emulator drivers) and an unreviewed full-ROM candidate map,
scratch/new_map.json. None of it is accepted classification until reviewed.

## Pass 001 (disassembly, round 1)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Bank | Code | Data | Text | Image | Padding | Classified | Unknown | Instruction starts fetched |
|---|---|---|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 | 16 | 0 | - |
| PRG 0 | 0 | 7800 | 16 | 0 | 376 | 8192 | 0 | - |
| PRG 1 | 0 | 8118 | 16 | 0 | 58 | 8192 | 0 | - |
| PRG 2 | 0 | 8168 | 16 | 0 | 8 | 8192 | 0 | - |
| PRG 3 | 0 | 8088 | 16 | 0 | 88 | 8192 | 0 | - |
| PRG 4 | 0 | 8023 | 16 | 0 | 153 | 8192 | 0 | - |
| PRG 5 | 0 | 7912 | 16 | 0 | 264 | 8192 | 0 | - |
| PRG 6 | 0 | 8186 | 6 | 0 | 0 | 8192 | 0 | - |
| PRG 7 | 0 | 8175 | 6 | 0 | 11 | 8192 | 0 | - |
| PRG 8 | 0 | 8062 | 6 | 0 | 124 | 8192 | 0 | - |
| PRG 9 | 0 | 8186 | 6 | 0 | 0 | 8192 | 0 | - |
| PRG A | 4476 | 3219 | 6 | 0 | 491 | 8192 | 0 | 975 / 2101 |
| PRG B | 5878 | 1876 | 327 | 0 | 111 | 8192 | 0 | 1486 / 2714 |
| PRG C | 6793 | 1332 | 6 | 0 | 61 | 8192 | 0 | 969 / 2941 |
| PRG D | 6358 | 1265 | 6 | 0 | 563 | 8192 | 0 | 2240 / 3005 |
| PRG E | 5432 | 2754 | 6 | 0 | 0 | 8192 | 0 | 1987 / 2647 |
| PRG F | 7265 | 675 | 32 | 0 | 220 | 8192 | 0 | 2697 / 3504 |
| CHR (16 x 8K) | 0 | 0 | 0 | 131072 | 0 | 131072 | 0 | - |

Kinds: code 36202, data 91855, text 503, image 131072, padding 2528 bytes; 2632 regions.

Execution coverage (separate metric): 10354 of 16912 traced instruction starts fetched (61.2%). One frame in 8 to 12 was
traced, and many scenarios are RAM-patched, so this shows execution in those scenarios, not natural reachability.
No accepted fetch lies outside the static code map. 40 records from stage ids 60-7E forced out of contract were discarded.

Verification: map.validate ok; checkpoint pass-001 is byte-identical
([report](pass-001-verification.json)). input/game.nes is unchanged.

Scenarios: [scenarios.json](scenarios.json). Findings and open questions: [investigation.md](investigation.md).
Lead outcomes: [leads.json](leads.json). Toolkit: no toolkit issues found ([toolkit-issues.md](toolkit-issues.md)).

Not finished: readable commentary. 235 routines still have address labels. scratch/ (18 MB, disposable) was
not cleaned because the bulk delete was refused by the permission system.

To rebuild the map: python3 scripts/mkmap.py writes scratch/new_map.json; then map.load, map.validate, map.save, map.export.

## Round 1 commentary

Commentary of all classified source is complete: byte-identical verify and audit passed, no generated labels remain.
Scope, review depth and gaps: [handoff-r1-commentary.md](handoff-r1-commentary.md). Open meanings: ../commentary/uncertainties.md.
The map and state were not changed.

## Round 1 redirect (r1-semantics)

ROM classification unchanged: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Map, state, source, ROM and toolkit were not changed.
Results: 168 object names, 29 corrections, 27 sound names, boss 8 and ending reached by axe hits. Ready leads L6, L7, L8.
Handoff: [handoff-r1-redirect.md](handoff-r1-redirect.md). Notes: [redirect/r1-semantics/notes.md](redirect/r1-semantics/notes.md).
No toolkit issues found. scratch/ was not cleaned (bulk delete is not permitted).

## Pass 002 (disassembly, round 2)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Per-bank bytes are the same as in the pass-001 table. 2642 regions (2632 before): code 36202, data 91855, text 503, image 131072, padding 2528 bytes.
Execution coverage is unchanged, 10354 of 16912 instruction starts; no new runtime work was needed.

- Leads L6, L7 and L8 were checked against the ROM and the pictures and applied to the map. Their source part is ready for commentary. L11 is the second search for hidden code: no new case.
- Ten regions were split: A:AF37, and nine where an uncalled or spare entry shared a region with a called routine.
- All labels are unique and contain no addresses. 1002 regions changed label or evidence; 1630 are unchanged.

Verification: map.validate ok; checkpoint pass-002 is byte-identical ([report](pass-002-verification.json)); input/game.nes is unchanged.
Changes: [handoff-r2-disassembly.md](handoff-r2-disassembly.md), [pass-002-changes.json](pass-002-changes.json). No toolkit issues found ([toolkit-issues.md](toolkit-issues.md)).
The map is still built by scripts/mkmap.py, which now also uses scripts/review2.py and scripts/reviewed_names.json. scratch/ was left as it is.

## Round 2 commentary

ROM classification unchanged: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Map, state, ROM and toolkit were not changed.

The commentary was prepared again from generated/pass-002. L6, L7 and L8 are applied, all 837 routines were reread and about 40 statements corrected.
Verify is byte-identical and the audit passed. Round 1 is kept in [round-1/commentary](round-1/commentary/progress.md).
Handoff: [handoff-r2-commentary.md](handoff-r2-commentary.md). Open meanings: ../commentary/uncertainties.md. No question needs another redirect round.

## Round 2 redirect (r2-review)

ROM classification unchanged: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Map, state, commentary, ROM and toolkit were not changed.
Results: independent second read of samples, 17 runtime checks, classification challenge without a contradiction. 18 corrections for the commentary, 6 of them material (lead L12).
Recommendation: one commentary correction pass, no map change, no further research round. Handoff: [handoff-r2-redirect.md](handoff-r2-redirect.md).
No toolkit issues found. scratch/ was not cleaned.

## Pass 003 (disassembly, round 3)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Per-bank bytes are the same as in the pass-001 table, 0 unknown in each bank; 2642 regions. Execution coverage is unchanged, 10354 of 16912 instruction starts; no new runtime work.
Lead L14 is applied: 10 labels renamed, evidence corrected in 54 regions, 55 regions changed in all. No boundary or kind changed. L12 stays ready for commentary.

Verification: the map scripts reproduced pass-002 before the edit; map.validate ok; checkpoint pass-003 is byte-identical ([report](pass-003-verification.json)); input/game.nes is unchanged.
Naming table and changes: [handoff-r3-disassembly.md](handoff-r3-disassembly.md), [pass-003-changes.json](pass-003-changes.json). No toolkit issues found ([toolkit-issues.md](toolkit-issues.md)).

## Round 3 commentary

ROM classification unchanged: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Map, state, ROM and toolkit were not changed.

Lead L12 (D01-D18) and the pass-003 names are applied. A closing spot check of 18 random code units led to three corrected comments and to new names for 42 spare jump entries that carried their low address byte.
Verify is byte-identical and the audit passed. Round 2 is kept in [round-2/commentary](round-2/commentary/progress.md).
Handoff: [handoff-r3-commentary.md](handoff-r3-commentary.md). Open meanings: ../commentary/uncertainties.md. No question needs another redirect round. No toolkit issues found.

## Round 3 redirect (r3-acceptance)

ROM classification unchanged: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Map, state, commentary, ROM and toolkit were not changed.
Results: 60 fresh routines without a material error, three minor ones; one wrong fact found outside the sample. Hidden eggs, warps, bonus areas, egg pick and CONTINUE were run as connected transitions.
Recommendation: accept; apply the four comment corrections of lead L15 in the final editorial pass; no further round. Handoff: [handoff-r3-redirect.md](handoff-r3-redirect.md).
No toolkit issues found.

## Final commentary pass

ROM classification unchanged: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Map, state, ROM and toolkit were not changed.

The four corrections of lead L15 are applied; no other source line changed. Verify is byte-identical and the audit passed (2642 regions, 2806 units).
The uncertainty list, editorial audit, investigation ledger and gameplay notes were checked for outdated statements and corrected.
Handoff: [handoff-final-commentary.md](handoff-final-commentary.md). Open meanings: ../commentary/uncertainties.md. No toolkit issues found.

## Terminal handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Checkpoint: generated/pass-003. Workflow finished: whole ROM complete.

- The coordinator checked the rejection review of [handoff-r3-redirect.md](handoff-r3-redirect.md) against the ROM (checksums) and the evidence listed there; it is sound, no useful next step remains.
- The source writes text as hex bytes with comments, because the archive format rejects string literals. Verify, reading copy, audit and a dry run of the archive reconstruction all passed on source sha256 5729740a.
- archive-options.json selects the handoffs and redirect notes and omits the superseded commentary copies of rounds 1 and 2. No archive was made.
- Limits: natural play of later stages was not done; most routines have had no independent second reader. See [editorial-audit.md](../commentary/editorial-audit.md) and [uncertainties.md](../commentary/uncertainties.md).
