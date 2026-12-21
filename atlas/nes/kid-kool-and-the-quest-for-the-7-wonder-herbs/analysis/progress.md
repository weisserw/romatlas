# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized empty state, 131088 bytes mapper 2. No prior checkpoints or lead IDs. Baseline pending.

## R1 disassembly — incomplete
ROM classification: 82.30% (107889 / 131088 bytes classified; 23199 bytes unknown).
Code 29879 (11182 observed including artificial, 18697 static), other classified 78010. Header 16/16. Effective 8 KiB physical PRG index classified/unknown below.

- 00  8192/0
- 01  8192/0
- 02  8192/0
- 03  8192/0
- 04  6611/1581
- 05  8111/81
- 06  3177/5015
- 07  4802/3390
- 08  8157/35
- 09  4547/3645
- 10  8165/27
- 11  4547/3645
- 12  8165/27
- 13  4547/3645
- 14  6923/1269
- 15  7353/839

Exact half-open file gaps in r1-unknown.json. No initial leads. Inspect and baseline passed. Internal state validated and exported. pass-001 byte-identical, see pass-001-verification.json and ../generated/pass-001. Evidence in scenarios.json, gameplay.md, ../traces and investigation.md. No toolkit issues found, see [toolkit report](toolkit-issues.md).

Next investigate indirect object dispatch in 16 KiB banks 4–6 between $A800 and $AD5B, plus bank 3 scene dispatch and script/code boundaries before $96FD and after $A0ED. Fixed gap near $C2A4 needs caller and layout review. Do not treat failed 7-3 boss spawn as absence.

### Round 1 commentary active

Input pass-001, verified map 9fda49a0, 877 regions. No leads consumed.

### R1 commentary handoff

Completed current-source readability on pass-001, map/state 9fda49a0 unchanged. All 877 classified ranges and 179 unknown notes reviewed, including three world copies. Fresh byte-identical [verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm). See [scope](../commentary/progress.md) and [redirect questions](../commentary/uncertainties.md), especially the short switched calls from $FE80, actor type vectors and story streams. No incoming lead IDs. No toolkit issues found. Whole-ROM classification incomplete and final editorial audit pending. analysis/notes1.py and r1-*.txt are historical first-pass editing inputs only. Do not replay over maintained source.

### R1 redirect active

Input pass-001 with verified commentary 7efaba8b. No incoming lead IDs.

### R1 redirect handoff
pass-001 7efaba8b unchanged. R1-2, R1-3, R1-4, R1-7 ready covering all 23199 remaining bytes for independent review, none accepted yet. See [recipes and evidence](redirect/r1a/handoff.md), especially overlapping audio BIT representation. Assisted bonus and credits in scenarios.json. No toolkit issues found.

## Round 2 disassembly active

Input pass-001. Independent review of R1-2, R1-3, R1-4 and R1-7.

## R2 disassembly complete — pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

All 1233 regions carry evidence. 45352 code bytes and 85736 other bytes. Observed primary code covers 12195 bytes including assisted runs. 33157 code bytes are Static. No gaps or overlaps in physical partition.

| Physical 8 KiB | Code | Other | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 61 | 8131 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 4233 | 3959 | 0 |
| 5 | 1045 | 7147 | 0 |
| 6 | 3331 | 4861 | 0 |
| 7 | 3027 | 5165 | 0 |
| 8 | 1003 | 7189 | 0 |
| 9 | 5259 | 2933 | 0 |
| 10 | 1003 | 7189 | 0 |
| 11 | 5259 | 2933 | 0 |
| 12 | 1003 | 7189 | 0 |
| 13 | 5259 | 2933 | 0 |
| 14 | 7770 | 422 | 0 |
| 15 | 7099 | 1093 | 0 |

Verified from pass-001. [Exact intervals](redirect/r1a/ledger.json) and [contracts](redirect/r1a/handoff.md) retained. Rechecked probe.py against original state (now pass-001-state.json), then independently scanned boundaries, direct transfers within known contexts, new fallthroughs and vector words with [verify2.py](verify2.py). New paths have no direct ROM stores. [apply2.py](apply2.py) records the edits. Use 16 KiB selector b with slots 2b,2b+1,14,15. Fixed static views use selector 2. Verified leads need no further review absent conflicting evidence.

- R1-2 verified. 556 ordinary code bytes, 2 BIT prefixes and 1104 data. Confirmed paired PPU contracts and $A248 vector to $A321, both alternate branch entries preserved.
- R1-3 verified. 4521 code and 3884 data. All three vector runs agree with instruction starts. $B11C uses $8E2D to advance stream pointer after header and payload. FF checks passed.
- R1-4 verified. 9450 code and 1574 data. All three copies match. $FE80 restores stage before $9C37. $B65A saves X before active-slot transfer and $B667 restores it. 21 slots at $BB18 split from existing object data.
- R1-7 verified. 944 code and 1164 data. Confirmed doubled $0500/$CB vector reads and targets, PPU siblings and $FB7D/$FB8C pointer producer and consumer.

The short $90FF row in selector 2 has low bits 5 throughout. Fixed $EEC6 has step-eight and signed rows. $FFF0 is a packed trailer between signature and vectors. No clear consumer or crossing flow for these, so retained as generic data. Other mixed lookup spans use indexed operand references and neighboring code boundaries without claiming every element is read.

Reused [scenarios](scenarios.json) including ordinary menu and play, assisted bosses and ending, credits, title, lives and wheel. Redirect captures add 447 opcode starts covering 1015 bytes with matching context and no aggregate drops. Alternate LDA $74 at 2:$A3B1 remains assisted observed in evidence, its two bytes now operands of Static BIT. No new gameplay run. Bonus supersedes earlier deferral. Additional bosses and continue lack a distinct unresolved structural question. Forced lives and title instability limits route claims. Full natural reachability and precise selection of every vector remain open.

[pass-002 verification](pass-002-verification.json) confirms byte-identical rebuild and validated map e3e086d7. Empty generation diagnostics. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next worker should review full generated/pass-002/game.asm, especially alternate ADC #4 at SkipPitchAdd+1 and LDA $74 at SkipVolumeLoad+1. Commentary verification pending.

### R2 commentary active

Input pass-002 e3e086d7, 1233 regions. All four leads verified. Preserve R1 review and integrate changes.

### R2 commentary handoff

Current-source readability complete on e3e086d7. [Scope and verification](../commentary/progress.md) and [interpretation limits](../commentary/uncertainties.md). Preserved analysis/round-1/commentary. All 1,233 entries reviewed and 45,352 code bytes covered. Switch services, both alternate audio entries, story and wheel dispatch, actor callbacks and fixed helpers integrated. Fresh byte-identical verification at source 040b343e and reading copy refreshed. No new structural question. Ready for redirect. Editorial audit pending.

### R2 redirect active

Input pass-002 with full current commentary. Check residuals, prior lead outcomes and any contrary evidence.

### R2 redirect r2a complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Handoff](redirect/r2a/handoff.md) on pass-002 e3e086d7 and commentary 040b343e. Crossed all retained instruction contexts with final map boundaries and paired fixed scene targets with their bank selectors. No conflicting entry, missing interval or ready lead. Reused broad progression. No classification change. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Final editorial review pending.

### R2 final acceptance active

Input pass-002 e3e086d7, commentary 040b343e. No open structural leads after r2a.

## Terminal handoff — round 2 accepted

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Whole-ROM structural and editorial acceptance passed. The [pass-002 checkpoint](pass-002-verification.json), internal state, current map and frozen commentary inputs agree at e3e086d7. Both store and portable map validation passed. R1-2, R1-3, R1-4 and R1-7 verified, no outstanding proposals in [leads](leads.json). [Final redirect](redirect/r2a/handoff.md) found no conflicting captured starts or unresolved physical intervals. No rejection-based stop.

Final acceptance revised terrain names and scene dispatch explanations without changing the map. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) cover source 9d0a876e and a byte-identical rebuild. Independently checked all 1,233 regions, contiguous reviewed units across every code range (1,907 records), and the [reading copy](../commentary/reading-after.asm) against [source](../commentary/source/game.asm). See [editorial findings](../commentary/progress.md) and [remaining uncertainties](../commentary/uncertainties.md).

Of 45,352 code bytes, 12,195 carry Observed provenance including assisted scenarios. The other 85,736 physical bytes are non-code. Assisted ending, credits and wheel visits do not establish ordinary reachability. Final boss spawning, some selector routes and finer data roles remain unresolved. [Scenario history](scenarios.json) preserves failed shortcuts. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) preserve both redirect plans and conclusions plus R1 commentary findings. Only three superseded R1 instruction copies are omitted among nine additional Markdown paths. The US manual supplies the water mechanic, which was not tested locally. No archive, publication or cleanup performed.
