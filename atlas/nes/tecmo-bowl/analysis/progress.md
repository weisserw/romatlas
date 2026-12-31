# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Initialized workspace input, no checkpoint or prior leads. Baseline pending. Disk 19 GiB available, no scratch present.

### Baseline, gameplay and structural batch

Inspection and raw [baseline](baseline-verification.json) succeeded. The [scenario record](scenarios.json) covers ordinary one-player and Coach inputs and an artificial route to the Tecmo Bowl, championship and 1989 roster presentation. The [static graph](static1.py) and [annotation plan](map1.py) have been applied to the initial empty state via map.load and map.annotate. Validation and [pass-001 rebuild](pass-001-verification.json) succeeded. No incoming leads. No raw fallback counted. Full per-bank ledger below.

### Pass 001 totals

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Internal map covers 41,558 code bytes in 20,252 instructions and 220,602 non-code bytes including header and CHR. All 126 regions have evidence. Traced 3,876 physical opcode starts covering 7,569 instruction bytes across mixed, natural and artificial windows. These are sampled observations. No unknown complement. Structural classification complete for this pass. Full commentary and editorial review pending.

| Physical bank | Code | Non-code | Unknown | Traced instruction bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 00 | 1242 | 6950 | 0 | 1026 |
| PRG 01 | 24 | 8168 | 0 | 0 |
| PRG 02 | 7837 | 355 | 0 | 1271 |
| PRG 03 | 24 | 8168 | 0 | 0 |
| PRG 04 | 2122 | 6070 | 0 | 355 |
| PRG 05 | 24 | 8168 | 0 | 0 |
| PRG 06 | 8192 | 0 | 0 | 722 |
| PRG 07 | 2236 | 5956 | 0 | 326 |
| PRG 08 | 816 | 7376 | 0 | 327 |
| PRG 09 | 24 | 8168 | 0 | 0 |
| PRG 10 | 7998 | 194 | 0 | 1105 |
| PRG 11 | 6607 | 1585 | 0 | 267 |
| PRG 12 | 0 | 8192 | 0 | 0 |
| PRG 13 | 24 | 8168 | 0 | 0 |
| PRG 14 | 4364 | 3828 | 0 | 2170 |
| PRG 15 | 24 | 8168 | 0 | 0 |
| CHR 00–15 each | 0 | 8192 | 0 | 0 |

[Checkpoint](pass-001-verification.json) validated and rebuilt byte-identically. [Map](../maps/pass-001.json) and [assembly](../generated/pass-001/game.asm) are local. No incoming leads, no unresolved classification ranges. See [investigation](investigation.md) for bank, static graph and data checks and [scenarios](scenarios.json) for trace evidence. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free disk 19 GiB, scratch 12 KiB.

### Phase handoff

Use pass-001 as the full-source commentary base. [Investigation](investigation.md) lists task, bank, control-flow, dispatch and gameplay contracts. In Python with PYTHONPATH=analysis, static1.C indexes each physical instruction start by length, cpu(i) gives its alias, bank(i) gives the 16 KiB page, and refs includes fallthrough. The map views use 8 KiB indices. Do not run map1.py again on the populated store. No remaining structural lead required. Per-record semantics, exhaustive gameplay and natural reachability of individual static routines remain open.

## Round 1 — commentary active
Input pass-001, verified identical, 0 unknown. No redirect leads consumed or produced. Classification percentage reported to user.

### Round 1 — commentary completed

Input pass-001, frozen baseline identical. Output [commentary source](../commentary/source/game.asm) with [fresh verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm) and [scope and review examples](../commentary/progress.md). All 126 regions and 713 reviewed units cover 262160 bytes. No unreviewed classified ranges. Lead IDs consumed and produced — none. [Uncertainties](../commentary/uncertainties.md) concern behavior and grouped data semantics. No structural gap identified. Final editorial audit pending. No toolkit issues found. Disk 19 GiB free and analysis scratch 1.1 MiB.

### Commentary handoff accepted
Pass-001 unchanged. [Commentary](../commentary/progress.md) and [verification](../commentary/verification.json) cover 126 regions, 713 units, identical reconstruction. No lead IDs consumed or produced. Coordinator checked reading copy season bit packing and checksum split, flight axis choice and zero divisor branch, 17-byte field address calculation and nametable attributes, signed movement page correction and callback timing, wide peer masks and task wake selection. Local comments and operand names explain these stages. [Semantic limits](../commentary/uncertainties.md) remain. Editorial audit pending.

## Round 1 — redirect active
Input pass-001 and commentary 96ac28ec, zero unknown. Disk 19 GiB available, scratch 1.1 MiB.

### Round 1 redirect handoff

Pass-001 map b72218fb and commentary 96ac28ec unchanged. [Research](redirect/round1-banks/findings.md) and [checks](redirect/round1-banks/results.txt) include the exact empty complement, dispatch and bank contracts, actor questions, sound command walk and a localized competing interpretation in SampleData. [Leads](leads.json) added R1-FE00 for independent disassembly review, 17 already classified bytes at [$1FE10,$1FE21), no new bytes accepted. The two following possible NOPs remain outside the proposal. Editorial correction needed for AdjustShortRange and uncertainty bullet 2. Coverage unchanged, 41,558 code, 220,602 non-code, 0 unknown. No additional gameplay needed to distinguish the writable-origin hypothesis. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 19 GiB free, scratch 1.1 MiB.

## Round 2 — disassembly active
Input pass-001. Consume R1-FE00, independently assess physical role. Carry forward editorial findings including short-kick correction.

## Round 2 disassembly — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

R1-FE00 verified as a static 17-byte embedded code fragment [$1FE10,$1FE21), CPU $FE00 through $FE10 in [*,*,14,15]. [Independent check and edits](pass2.py) used the pass-001 input and [redirect evidence](redirect/round1-banks/findings.md). The two absolute STX destinations minus operand offsets 3 and 6 give the same origin. INX sets Z across both stores and BNE targets the load. With writable backing the low operands advance together from 0 through 255 and wrap, copying $FF00–FFFF to zero page. On this cartridge writes go to MMC1. Relocating the bytes alone cannot fix those addresses. All eight CopyFromPage callers select display or play records with no supporting relocation. No NES execution, development origin or return path inferred. Page 0 $A9D4 programs a DMC interval ending at $FE00 inclusive, overlapping the first opcode. The two following $EA bytes at $FE11–12 may be padding before patterned data, with no independent continuation beyond the loop. Keep them in PatternTail. Revisit use only with new evidence of relocation or a supported entry.

Internal store has 128 evidence-bearing regions, 41,575 code bytes (20,259 instructions), 220,585 non-code. [Scenarios](scenarios.json) reused unchanged, including Coach and artificial championship and roster. Other modes do not resolve writable origin. No new fetches. Prior mixed natural and edited samples cover 3,876 starts and 7,569 instruction bytes. Prior graph checks apply to pass-001, excluding the fragment with no established continuation.

| Physical bank | Code | Non-code | Unknown | Traced instruction bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 00 | 1242 | 6950 | 0 | 1026 |
| PRG 01 | 24 | 8168 | 0 | 0 |
| PRG 02 | 7837 | 355 | 0 | 1271 |
| PRG 03 | 24 | 8168 | 0 | 0 |
| PRG 04 | 2122 | 6070 | 0 | 355 |
| PRG 05 | 24 | 8168 | 0 | 0 |
| PRG 06 | 8192 | 0 | 0 | 722 |
| PRG 07 | 2236 | 5956 | 0 | 326 |
| PRG 08 | 816 | 7376 | 0 | 327 |
| PRG 09 | 24 | 8168 | 0 | 0 |
| PRG 10 | 7998 | 194 | 0 | 1105 |
| PRG 11 | 6607 | 1585 | 0 | 267 |
| PRG 12 | 0 | 8192 | 0 | 0 |
| PRG 13 | 24 | 8168 | 0 | 0 |
| PRG 14 | 4364 | 3828 | 0 | 2170 |
| PRG 15 | 41 | 8151 | 0 | 0 |
| CHR 00–15 each | 0 | 8192 | 0 | 0 |

map.validate, save, export and [checkpoint verification](pass-002-verification.json) passed byte-identically. [Map](../maps/pass-002.json) ea793e8f and [assembly](../generated/pass-002/game.asm) are the new base. No new leads. Structural classification complete. Commentary must cover the split of SampleData, update AdjustShortRange and uncertainty 2 with the nibble-dependent increment from redirect, and verify the full current source. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 19 GiB free, scratch 1.1 MiB.

## Round 2 — commentary active
Input pass-002. R1-FE00 verified, classification percentage reported. Carry sound reviews and repair changed evidence.

### Round 2 commentary handoff

Pass-002 map and state ea793e8f match the new frozen base. [Round 1 preserved](round-1/commentary/progress.md). [Current scope and examples](../commentary/progress.md) cover all 128 regions and 715 contiguous reviewed units. R1-FE00 incorporated with DMC overlap, corrected short kick and actor dispatch behavior, and revised palette operands. No leads produced. No pending classified source or unknown bytes. [Semantic limits](../commentary/uncertainties.md) remain. [Verification](../commentary/verification.json) byte-identical, source 5c07a195, [reading copy](../commentary/reading-after.asm) refreshed. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 19 GiB free, scratch 1.1 MiB.

## Round 2 — redirect active
Input pass-002, source 5c07a195. Coordinator accepted commentary after checking transfer low operand patching and termination, short kick arithmetic, palette preparation and carried flight explanations. R1-FE00 consumed.

## Round 2 redirect handoff

Pass-002 ea793e8f, source 5c07a195. [Delta review and directory evidence](redirect/round2-delta/findings.md) confirms exact empty complement and bounds the play and replacement rows within existing PlayData. R1-FE00 remains verified. Zero bytes proposed or accepted here. [Ledger](leads.json) has no ready leads. Final editorial audit and verification pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 19 GiB free, scratch 1.1 MiB.

### Final editorial repair handoff

[PlayData refinement](../commentary/progress.md#final-editorial-repair-after-round-2-redirect) applied from redirect within the same Data region. Pass-002 unchanged. Source 0e0fcedc [verified identical](../commentary/verification.json), reading refreshed, 731 reviewed units with checked anchors. Script endpoints unresolved. No leads, no toolkit issues found. Coordinator audit pending. Disk 19 GiB free, scratch 1.1 MiB.

## Terminal handoff — round 2 complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) is the final checkpoint. The current store and [portable map](../maps/current.json) match the checkpoint and commentary baseline. Both configured validators passed. Physical totals are 41575 Code, 85461 Data, 4052 Text and 131072 Image. All have evidence. Sampled instruction coverage remains 7569 bytes. [Scenario records](scenarios.json) distinguish natural play from the assisted championship and roster sequence. No claim of exhaustive execution or exact revision.

[Lead history](leads.json) closes R1-FE00 as a static embedded loop. The [second redirect](redirect/round2-delta/findings.md) produced no ready leads. Its directory findings were incorporated at [final editorial review](../commentary/editorial-audit.md). [Audit](../commentary/audit.json) passed on source 0e0fcedc with 128 regions and 731 reviewed units, refreshed [reading copy](../commentary/reading-after.asm) and byte-identical rebuild. [Semantic limits](../commentary/uncertainties.md) do not leave a physical gap. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Selection](../archive-options.json) preserves the investigation plans, findings and historical review handoffs alongside standard documents. Only duplicate historical instructions are omitted. Current commentary supersedes the historical short kick explanation. Local evidence remains in place. No archive, cleanup or publication performed. Free space 19 GiB and scratch 1.1 MiB at acceptance.
