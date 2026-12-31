# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Initialized input 9553c2fc…b25a. No prior checkpoint or lead IDs. Baseline pending.

The verified raw baseline (maps/baseline.json, generated/baseline) compares byte-identically, map SHA-256 b276cebf15f6b6f5a138001a55145857adc32f5a718d4ef236c881557e466647. Mapper 2, 128 KiB PRG, no CHR ROM. Stinger, USA PRG CRC32 c5b0b1ab. Vector pass from $C078/$C000/$C05E found $C182 switch (Y, 16 KiB pair) and return-stack-consuming dispatch $C6BA, so traversal must exclude inline words. Gameplay route under investigation. First startup trace exceeded 15s at frame 38, 653 unique instructions, no aggregate drops. Discarded exploratory run in favor of short sampled windows.

## Pass 001 · disassembly verified

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Code 23,969. Non-code 107,119 including Data 33,237, Image 52,077, Padding 21,798, Text 7. The map covers every physical offset once, including the header. 252/252 structural annotations have Static evidence and 99 labels. Editorial work remains. Internal validation, save and export passed, [pass-001 verification](pass-001-verification.json) confirms [portable map](../maps/pass-001.json) SHA-256 f9c98bf939d77fc6e3e3a48cd4bca2cb4850f3300194c455abbe4092915360e7, [source](../generated/pass-001/game.asm) byte-identical to input 9553c2fc…b25a. No unknown ranges. No supplied lead IDs. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

| Physical 8 KiB PRG | Code | Non-code | Classified | Unknown | Sampled opcode starts |
|---|---:|---:|---:|---:|---:|
| Header |0|16|16|0|0|
|0|0|8192|8192|0|0|
|1|0|8192|8192|0|0|
|2|0|8192|8192|0|0|
|3|0|8192|8192|0|0|
|4|0|8192|8192|0|0|
|5|0|8192|8192|0|0|
|6|0|8192|8192|0|0|
|7|0|8192|8192|0|0|
|8|17|8175|8192|0|0|
|9|1603|6589|8192|0|92|
|10|1744|6448|8192|0|601|
|11|0|8192|8192|0|0|
|12|7402|790|8192|0|252|
|13|109|8083|8192|0|46|
|14|7593|599|8192|0|973|
|15|5501|2691|8192|0|721|

[Scenarios](scenarios.json) and [gameplay](gameplay.md) document visits. Unpatched start to stage 1 then RAM-assisted stages 2–7, bosses 1 and 7, rescue, staff roll, restart as stage 8, game over and continue. 35 short sample windows (trace.py, JSON contexts and PNGs under r1), details intentionally dropped at capacity 0, aggregate drops 0. Deduplicated by physical opcode offset across contexts, 1,265 natural starts (2,588 bytes), plus 1,420 artificial-only starts (2,904 bytes), total 2,685 starts of 10,879 static starts. These counts exclude the exploratory interrupted startup trace. No inference of ordinary reachability beyond sampled play. Reproduction uses input replay, snapshots named in recipes are session-local.

[Static review](r1/review.md) documents vector, dispatch, resource and gap evidence. Next phase should review the entire current source for readable commentary and preserve the overlapping $C4CB branch. No structural lead outstanding. Free space 20 GiB, scratch 188 KiB.

## Round 1 · commentary active

Input pass-001 verified. Coordinator checked contiguous physical coverage and announced percentage. No redirect leads consumed. See r1/review.md and pass-001-verification.json.

## Round 1 · commentary verified

Input pass-001. All 252 current-source regions reviewed, 659 local review units. No incoming lead IDs. [Commentary progress and source examples](../commentary/progress.md) links the fresh byte-identical [verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm). Resource decoder, sound, orbital motion, both scroll pipelines and overlapping score branch inspected. Source hash 55b67f90…69ff. No pending readability ranges. Final editorial audit reserved. [Redirect question](../commentary/uncertainties.md) concerns a likely isolated allocator at fixed $E515 in physical [0x1e525,0x1e544), inside current Data. Also refine the names of the two pair-four directories and the blank layout page based on consumers. No map edits or issued lead IDs.

## Round 1 · redirect active

Coordinator inspected ParseSound, UploadResource, PaintBlock and the attribute path. Local comments follow the command bits, stream advance, layout lookup, scaling and clipping. Verified source and reading hashes against handoff. Review the allocation path and data interpretations from commentary, checking analogous gaps. Input pass-001.

## Round 1 · redirect handoff

Pass-001 f9c98bf9…60e7, exact internal unknown complement [] (0 bytes). [Attempt and evidence](redirect/r01-allocator/handoff.md) supports [R1-shot, R1-layout and R1-records](leads.json). Added E515 as a separate static traversal root, gaining exactly 15 starts in 31 current Data bytes without new collision. Verified neighboring data against complete selector sets, consumers and endpoints. No accepted changes in redirect. Disassembly should independently review the combined batch. No further promising structural conflicts identified. Existing progression checklist retained. [Toolkit report](toolkit-issues.md), no toolkit issues found.

## Round 2 · disassembly active

Input pass-001 and R1-shot, R1-layout, R1-records. Preserve commentary for migration.

## Pass 002 · disassembly verified

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Structural classification complete. Current source commentary and final audit pending. [Pass-002 map](../maps/pass-002.json), internal state and export share SHA-256 2a9a29ab4d65aa1309e58fed09744a8841cc858f7df864bed2fb5cad0c11c8b6. Loaded pass-001, used [API edits](r2/apply.py), validated, saved and exported. [Verification](pass-002-verification.json) confirms [assembly](../generated/pass-002/game.asm) rebuilt byte-identically. Sorted by physical offset, every interval abuts the next. All 253 annotations carry Static evidence, 108 labels. Code 24,000. Non-code 107,088 includes Data 33,206, Image 52,077, Padding 21,798 and Text 7. No unknown intervals.

| Physical 8 KiB PRG | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|16|0|
|0–7 each|0|8192|8192|0|
|8|17|8175|8192|0|
|9|1603|6589|8192|0|
|10|1744|6448|8192|0|
|11|0|8192|8192|0|
|12|7402|790|8192|0|
|13|109|8083|8192|0|
|14|7593|599|8192|0|
|15|5532|2660|8192|0|

[Leads](leads.json) verified against [redirect evidence](redirect/r01-allocator/handoff.md) and pass-001 consumers. Context is [*,*,14,15] for fixed code with [8,9], [10,11] or [12,13] in lower slots for pairs 4, 5 or 6.

- R1-shot verified. Only [124197,124228) changed kind. Both AND 7 indices exhaust 204's first 16 bytes. Fresh decode from E515 adds 15 starts through RTS E533. E51D scans 17..31 like SpawnFan, E52C retries or restores X. Success supplies frame $94, offset index one and parent Y to E572, sharing aim and restoration. E534 begins separate setup. This corrects the overextended lookup interpretation. ID 253 is appended in store order. Sort by offset when migrating. No caller established.
- R1-layout verified. Single-index attribute loads E218/FA16 versus four shifts for patterns E1BA/FA3E agree with all seven adjacent 1:16 spans and page indices. E28C selects zero. EF1C and EF6A confirm the 28 boss IDs and two planes. F468 and stage cell decoding confirm counted pairs, leaving [F74B,F750) as distinct unassigned Data inside 240.
- R1-records verified. Checked animation and wave pair increments and FF loops, sprite count and four reads per part, FD continuation versus FE/FF stops, and duration before demo mask against the parsed intervals. E440 and B0B6 remain extra FF bytes of uncertain use. FD1D can supply duration. Preserve shared tails and interleaving in commentary.

No retry warranted absent a new caller, reference or boundary conflict. [Prior gameplay](scenarios.json) covers stages 1–7, bosses, ending and restart. No new play or patches. Sampled starts unchanged at 1,265 natural plus 1,420 artificial-only (5,492 bytes combined) of 10,894 static starts. [Toolkit report](toolkit-issues.md), no toolkit issues found. Free space 20 GiB and scratch 188 KiB.

## Round 2 · commentary active

Pass-002 hash and physical coverage checked. Percentage announced. Migrate pass-001 commentary and update affected dependencies.

## Round 2 · commentary verified and redirect active

Input and output pass-002. [Commentary](../commentary/progress.md) carries physical reviews with the previous baseline preserved under round-1/commentary. All 253 regions and 660 units reviewed. [Verification](../commentary/verification.json) byte-identical. Checked hashes c3035621…d4c4 source and 1b4254cc…7645 reading. Coordinator traced TryOffsetShot through both exits and ReadDemoButtons page carry, duration, mask and termination. Prior sound, graphics and scroll reviews stand. No new lead IDs. Redirect to assess remaining [questions](../commentary/uncertainties.md).

## Round 2 · redirect complete

[Source flow review](redirect/r02-flow/handoff.md) on pass-002 2a9a29ab…c8b6 checked all symbolic transfers, inline word spans and physical boundaries. Both exceptional transfers explained. No new leads, accepted changes, execution claims or remaining classification conflicts. Internal complement [] across 131088 bytes. [Prior gameplay](scenarios.json) includes ending and restart. [Toolkit report](toolkit-issues.md), no toolkit issues found. Final editorial audit and verification next.

## Round 2 · terminal handoff, whole ROM complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Pass-002](r2/handoff.md) is final. The internal store, [portable map](../maps/current.json), checkpoint and frozen commentary inputs match SHA-256 2a9a29ab4d65aa1309e58fed09744a8841cc858f7df864bed2fb5cad0c11c8b6. Revalidated store and map with configured release binary. [Generated assembly](pass-002-verification.json) and [maintained source](../commentary/source/game.asm) both rebuilt byte-identically. [Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for all 253 regions and 660 units. [Reading copy](../commentary/reading-after.asm) refreshed. No pending reviews.

All three [leads](leads.json) verified in round 2. [Redirect](redirect/r02-flow/handoff.md) found no further conflicts or ready leads. Structural totals are 24,000 code and 107,088 non-code bytes. [Gameplay samples](scenarios.json) cover 2,685 distinct starts including 1,420 seen only with RAM edits. Natural use of the offset shot entry and several isolated helpers remains unresolved. See [interpretation limits](../commentary/uncertainties.md). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain the phase handoffs, redirect plans and prior interpretations. Omitted documents are superseded instruction copies only. 20 GiB free, scratch 188 KiB. No archive, publication or workspace cleanup performed.
