# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly underway

Initialized input per workspace.json, no prior checkpoint or leads. Baseline pending.

## Round 1 disassembly · pass-001

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Internal state 118 Static regions all with evidence. 21484 code, 175140 non-code. Header file 0..15 data. PRG file 16 + 8192 × bank. CHR from 65552, pages 0..31 each 0 code / 4096 image / 0 unknown. No lead IDs supplied.

PRG | Code | Data incl padding and text | Unknown
---|---:|---:|---:
0|939|7253|0
1|0|8192|0
2|2863|5329|0
3|1808|6384|0
4|3886|4306|0
5|6400|1792|0
6|4564|3628|0
7|1024|7168|0

[Verified checkpoint](pass-001-verification.json) and [map](../maps/pass-001.json) rebuilt byte-identical to workspace SHA. No unknown complement. Independent review and full commentary remain. [Toolkit](toolkit-issues.md) — no toolkit issues found.

Evidence in pass1/{graph,check,meta,build}.py. Graph positions are PRG offsets (add 16 for physical file). Static discover_context at reset stopped on mapper write after SEI, INC. Followed analysis.decode successors with explicit MMC1 contract after reset and $D312 control $1F. $D34E serializes PRG, selectors 4,5,6 alias pairs 0/1,2/3,4/5 at $8000/A000. Fixed slots 6/7 at $C000/E000, null lower context on shared fixed code. $C76C multiplies scene by six and $C799 dispatches via 20 records ending at $C814. $D3F5 switches for audio then restores according to $0646 bit 1, matching NMI menu calls $D39D/A0 vs road calls. Audio indirect $81E8 parser and seven handlers verified by stream/counter contracts returning to $81CB or matching parameter updates. No assumption all masked selectors valid. Independent $9D26, $9D2F and $9E94 routines have state and return contracts per map, natural use unresolved. No conflicting instruction boundaries or unexplained unofficial paths. Data intervals checked against indexed references, tile script alphabets, repeated records and boundary runs. Generic blocks may combine adjacent structures, no exact individual record schemas inferred. CHR physical extent by header and banked pattern-table organization.

[Routes](scenarios.json) and [research](gameplay.md). Artificial branch sampled counts grew from 551 startup to 1412 briefing, 2890 first road, 3085 weapon trial, 4008 final-stage traffic, 4828 truck, 4963 after alternate failure. Reset ending separate 644. Counts are toolkit keys, distinct physical opcodes below. No aggregate drops. Detail drops 436 and 26 respectively with zero capacity. No claim all instructions reached.

Natural fresh start reached scene 4 dashboard frame 1808, 2396 sampled instruction keys, default detail dropped 1657629, aggregate dropped 0. Across all runs pass1/{all,end,natural}.json contextual roots match 5126 unique physical instruction starts and 11476 code bytes, verified against static graph. These samples include artificial states. No observed provenance assigned to unsampled paths. Next review code/data boundaries and shared bank calls independently before editorial work.

## Round 1 · commentary underway

Input pass-001, no lead IDs produced. Coordinator checked contiguous inventory and verification.

Round 1 commentary complete at pass-001. [Handoff](../commentary/progress.md), 118 regions, 423 units reviewed, source verified byte-identical and reading refreshed. No lead IDs consumed or issued.

## Round 1 · redirect underway

Input pass-001 and [questions](../commentary/uncertainties.md). Zero unknown bytes, independent structural review pending.

### Redirect r1 in progress, pass-001
Current-source review complete. Rechecking physical complement, license prefix, helper and vector entry contracts, bank and gameplay coverage against source and primary evidence. Evidence in analysis/redirect/r1.

### Redirect r1 completed • pass-001

[Handoff](redirect/r1/handoff.md) and [leads](leads.json). R1-license ready, 21 Data bytes proposed as Text, zero changed. Unknown complement empty. [Drive](scenarios.json) confirmed stage progression with edits. Including artificial samples 5223 physical starts / 11707 instruction bytes. No toolkit issues found ([report](toolkit-issues.md)). Next disassembly reviews R1-license.

## Round 2 disassembly · pass-002

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

R1-license verified. In [2,3,6,7], file [$686B,$6880) moves from Data to Text. [Check](pass2/license.py) with PYTHONPATH=analysis/pass1 python3 analysis/pass2/license.py. Disassembly at $A5D4 zeros $0648 and sets $31/32 to $A85B. $A633 indexes that base, $A664 selects the first row ($2060), $A695 skips each of 20 FF before glyphs 9D 9E. The earlier account of 21 spaces missed a row control. Logo index 25 down through 1 reads $A7C7 words and copies 32 bytes each. Highest source $A83B precludes extending palette data into that row control. Three independent script setups match consecutive starts and controls 01/02/01 at file $69D8/$6B00/$6C2B, followed by $AC1C code. Row selections 23/20/20 fit respective 27 address pairs. One ending run includes trailing FF past column 32, so no fixed row width assumed. No new execution claim. Revisit only on competing boundary evidence.

Only regions 49 and 50 changed. Commentary should retire LicenseSpaces, target LicenseAndEndingText at $A85B, describe the initial row selection and update splits, index and uncertainty record. Review full current source and verify. [R1 review](redirect/r1/handoff.md) still applies to unresolved natural helper callers, IRQ and page 27. [Scenarios](scenarios.json) cover natural first road, artificial later traffic, truck and Drive transition, and reset ending. Replaying would not test another structural boundary. Reused 5223 sampled physical starts / 11707 bytes including artificial states. No other ready leads.

118 Static regions with evidence tile the full file. 21484 code / 175140 non-code. Header 0/16/0 and each CHR page 0–31 0/4096/0 in code/data/unknown order.

PRG | Code | Data | Unknown
---|---:|---:|---:
0|939|7253|0
1|0|8192|0
2|2863|5329|0
3|1808|6384|0
4|3886|4306|0
5|6400|1792|0
6|4564|3628|0
7|1024|7168|0

Internal map.validate passed. Saved state matches [checkpoint](../maps/pass-002.json). [Rebuild](pass-002-verification.json) byte-identical to workspace SHA. Structural classification complete, editorial review pending. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 2 · commentary underway

Input pass-002 after R1-license. [Handoff](pass2/handoff.md).

Pass-002 [commentary](../commentary/progress.md) reconciled R1-license, 118 regions / 422 units reviewed, byte-identical and reading refreshed. No new leads.

## Round 2 · redirect underway

Input pass-002, prior R1-license verified.

[Redirect r2](redirect/r2/handoff.md) complete on pass-002. Rechecked script rollover and CHR tile identity against bank writers. R1-license stands, no leads added or outstanding. Empty unknown complement. No toolkit issues found.

## Round 2 · final acceptance

Input pass-002. Incorporating page 27 evidence and checking all current artifacts.

## Terminal handoff · Knight Rider · pass-002

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Whole-ROM structural classification complete. All 118 regions carry Static evidence. Code 21484, Data 22151, Text 5160, Padding 16757, Image 131072. The pass-002 bank ledger above applies. Store and portable map validation passed. [Checkpoint](pass-002-verification.json), [current map](../maps/current.json) and frozen commentary baseline agree on map SHA-256 63587b7e4c4e727a2c5a58851f21a5429819056fdd08615217ab9bd06319d5a7. The [editorial audit](../commentary/audit.json) accepted 422 reviewed units and rebuilt the source byte-identically to the input. [Reading copy](../commentary/reading-after.asm) refreshed.

[Lead history](leads.json) closes R1-license in pass-002. [Redirect](redirect/r2/handoff.md) leaves no ready leads. [Scenarios](scenarios.json) include edited RAM and a reset shortcut to the ending. Combined samples cover 5223 starts and 11707 code bytes. Natural campaign completion, callers for three helpers, page 27 selection and hardware audibility remain unproven. See [uncertainties](../commentary/uncertainties.md). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Document selection](../archive-options.json) preserves the phase handoffs and previous review findings. The omitted first-pass notes are duplicated here, and the other omissions are superseded instruction copies. No archive or publication performed.
