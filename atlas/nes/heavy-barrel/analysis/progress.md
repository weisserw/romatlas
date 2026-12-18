# Disassembly progress

**Terminal handoff • pass-002.** All physical bytes classified and current commentary verified. See [final checks](#final-checks) and the [remaining uncertainties](../commentary/uncertainties.md). Entries below follow the two rounds in order.

## Round 1 · Disassembly in progress

Input is the initialized workspace (SHA-256 in workspace.json), no prior checkpoint or leads. Baseline pending.


## Round 1 – disassembly pass-001 verified

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The baseline was verified once. The initially empty store was loaded, annotated and validated. [Internal state](state.json), [export](../maps/current.json), [frozen checkpoint](../maps/pass-001.json), [generated source](../generated/pass-001/game.asm) and [verification](pass-001-verification.json) agree. Byte-identical rebuild SHA-256 95fff1464595e45dd36db814ace2d1d79905749db7d653fbfc7d8fed0109f869, map 88e95bed8f87f8323ab03c13853df8c70b6be4768bf089c29bf0cddfacd21cc6. No leads supplied, consumed or rejected. No new classification leads. [Toolkit report](toolkit-issues.md) – no toolkit issues found, no blockers.

| Physical group | Code | Data incl. image/text | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 1797 | 6395 | 8192 | 0 |
| PRG 01 | 1558 | 6634 | 8192 | 0 |
| PRG 02 | 5236 | 2956 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 2100 | 6092 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 8192 | 0 |
| PRG 06 | 2201 | 5991 | 8192 | 0 |
| PRG 07 | 0 | 8192 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 8192 | 0 |
| PRG 09 | 4128 | 4064 | 8192 | 0 |
| PRG 10 | 428 | 7764 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 7375 | 817 | 8192 | 0 |
| PRG 14 | 7783 | 409 | 8192 | 0 |
| PRG 15 | 6511 | 1681 | 8192 | 0 |
| CHR 00–15, each | 0 | 8192 | 8192 | 0 |

39,117 code and 223,043 non-code bytes. All 1,081 regions have evidence, 54 have labels. Commentary and editorial review remain pending across the entire source. All PRG addresses below use physical offsets with the 16-byte header unless prefixed CPU. Sorted instruction starts and predecessor evidence in [static-flow](r1/static-flow.json) accompany [the walker](r1/walk.py) and [annotation logic](r1/map.py). The latter is a record of the initial pass and deliberately refuses a nonempty store.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) separate natural beach progression from RAM-assisted stages, final encounter and victory. Named snapshots are local to the session. Each retained trace file is a paged analysis.contexts aggregate with exact aliases, slot banks and hit counts. 3,855 distinct physical instruction starts cover 7,954 instruction bytes including artificial scenarios. RAM trampoline fetches excluded. Detail capacity zero intentionally drops individual events. The four-frame run retained 4,139 contextual roots, 34,866 detail drops and zero aggregate drops. A preliminary full-trace 180-frame attempt timed out after 61 frames and was discarded before clean restart. Small traced windows thereafter completed. No claim of exhaustive execution or hardware compatibility.

[Structural evidence and handoff](investigation.md#structural-basis-and-handoff) covers the dispatch and bank contracts, gap inspections and limits. Round 1 disassembly is complete for classification. Next phase is full-source commentary on pass-001.

## Round 1 · Commentary in progress

Input pass-001. Coordinator checked all 1,081 contiguous evidence-bearing regions, checkpoint hash and byte-identical report. No lead IDs pending. Full readability and final acceptance review required.

## Round 1 • commentary handoff

Pass-001 [readability review](../commentary/progress.md) covers all current source, 1,081 regions and 783 distinct reviewed units. [Audit](../commentary/audit.json) passed, [reading copy](../commentary/reading-after.asm) refreshed and [rebuild](../commentary/verification.json) byte-identical to SHA-256 95fff1464595e45dd36db814ace2d1d79905749db7d653fbfc7d8fed0109f869. [C1-motion-loop](leads.json) requires structural review of nine bytes. The current inventory assigns all bytes but this disputed range prevents terminal acceptance. No toolkit issues found. [Toolkit report](toolkit-issues.md).

## Round 1 redirect underway

Input pass-001 and completed commentary. [Method and frontier](redirect/r1-motion/plan.md) for C1-motion-loop and comparable dispatch omissions.

## Round 1 redirect handoff on pass-001

[Investigation and exact complement](redirect/r1-motion/handoff.md) and [leads](leads.json) return C1-motion-loop improved by [artificial stage 2 fetches](redirect/r1-motion/sample.json), plus R1-ending-copy from a same-address comparison with the active text decoder. Two Data to Code proposals, 9 observed artificial bytes and 179 static fragment bytes. None accepted during redirect. [Read-only checks](redirect/r1-motion/check.log) confirm 262,160 assigned, 39,117 Code, 223,043 other, zero unknown. Original state, maps, source and verification unchanged. Next phase is independent disassembly review of both leads. No toolkit issues found. See [report](toolkit-issues.md).

## Round 2 – disassembly pass-002 verified

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Restored pass-001 and verified both [leads](leads.json) against the [redirect evidence](redirect/r1-motion/handoff.md), physical bytes, decoded instructions and retained fetches. [Review script](r2/review.py) and [results](r2/review.log) include the full corrected instruction listing. Run `python3 analysis/r2/review.py --audit` for read-only verification. All 1,079 unaffected regions remain identical. Seven replacements give 1,086 contiguous evidence-bearing regions, 39,305 Code and 222,855 other bytes.

| Physical group | Code | Other | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 1797 | 6395 | 8192 | 0 |
| PRG 01 | 1558 | 6634 | 8192 | 0 |
| PRG 02 | 5236 | 2956 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 2100 | 6092 | 8192 | 0 |
| PRG 05 | 179 | 8013 | 8192 | 0 |
| PRG 06 | 2201 | 5991 | 8192 | 0 |
| PRG 07 | 0 | 8192 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 8192 | 0 |
| PRG 09 | 4128 | 4064 | 8192 | 0 |
| PRG 10 | 428 | 7764 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 7384 | 808 | 8192 | 0 |
| PRG 14 | 7783 | 409 | 8192 | 0 |
| PRG 15 | 6511 | 1681 | 8192 | 0 |
| CHR 00–15, each | 0 | 8192 | 8192 | 0 |

**C1-motion-loop verified.** Physical [$1B495,$1B49E) in [0,13,14,15] is Observed Code. The first word at $1B340 selects CPU $B485. JSR $B843 parks $B487 in fields $1E/$1F. The reverse push at $B84D and RTS resume at $B488 to call $C00F, then JMP $B485 closes the loop before $B48E. This contradicts the earlier generic record inference. The [artificial stage 2 sample](redirect/r1-motion/sample.json) confirms all three starts four times each, plus four more first-instruction hits in [3,13,14,15]. Natural selection remains unverified.

**R1-ending-copy verified.** PRG 5 in [4,5,14,15] retains three Static Code fragments. Physical [$AB5D,$AB8C) has the 20-instruction attribute transfer tail with BPL to the first STA and fixed $C045/$C04B calls. [$AB8C,$AC04) contains 60 line-decoding instructions with aligned control branches and three calls to CPU $ABF4. [$AC04,$AC10) has seven cursor instructions ending after the low-byte store. All 87 starts match PRG 2 at identical CPU addresses. The matching preceding zero is a detached immediate operand in this copy, bounded by the $BF sound byte and the STA loop. Keep it as Data. The DAC loop independently starts at CPU $AC00 and reads through $BFFF, replacing the counterpart’s carry, PLA and RTS suffix. The aligned internal flow and exact copy contradict the earlier all-audio description. Missing initialization and unbalanced stack at the cut rule out assuming a functioning duplicate. No execution or build-history claim.

[Gameplay](gameplay.md) and [scenarios](scenarios.json) retain natural beach play, assisted stages 2, 3, 6 and 7, the encounter and victory scroll. Stage 2 contributed 1,994 physical ROM starts, 292 new relative to pass-001, covering 607 additional bytes. Of these, 598 bytes were already Static Code and retain their original map evidence. Combined execution evidence covers 4,147 unique ROM starts and 8,561 instruction bytes, excluding RAM aliases. The stage 2 sample has zero aggregate drops. Reused the recorded runs because no further boundary question depended on additional play. No ready leads or structural blockers remain.

[Internal state](state.json), [export](../maps/current.json) and [frozen map](../maps/pass-002.json) share SHA-256 d3aee7936f08c66c6381b9287fd858036f0c70e87b20b1502869d74eff4fab95. Map validation passed. The [generated source](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json) to SHA-256 95fff1464595e45dd36db814ace2d1d79905749db7d653fbfc7d8fed0109f869. [Toolkit report](toolkit-issues.md) – no toolkit issues found. Prior commentary is unchanged and pertains to pass-001. Full current-source commentary and editorial review are pending for pass-002.

## Round 2 commentary handoff on pass-002

[Full readability review](../commentary/progress.md) and [editorial audit](../commentary/audit.json) complete for 1,086 regions and 1,423 unit intersections, including all seven replacements. [Reading copy](../commentary/reading-after.asm) refreshed. [Rebuild](../commentary/verification.json) byte-identical to SHA-256 95fff1464595e45dd36db814ace2d1d79905749db7d653fbfc7d8fed0109f869. [Remaining uncertainties](../commentary/uncertainties.md) concern meaning and reachability. No pending ranges or new structural conflicts. [Prior commentary](round-1/commentary/) preserved intact. No toolkit issues found. See [report](toolkit-issues.md).

## Round 2 redirect on pass-002

[Transfer and boundary review](redirect/r2-boundaries/handoff.md) checked the updated 18,922 starts, 4,046 direct transfers, both apparent fallthroughs and uncertain groups. No additional corrections. Both verified leads stand, 188 bytes previously accepted, zero proposed here. Exact unknown complement empty. No pending redirect work. No toolkit issues found. See [report](toolkit-issues.md).

## Final checks

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Round 2 ends at [pass-002](../maps/pass-002.json). The coordinator independently verified contiguous evidence-bearing coverage of 39,305 code, 90,946 other data, 837 text and 131,072 image bytes. Both configured store and portable map validators returned ok. The current map, state, frozen commentary references and checkpoint have the same SHA-256 recorded above. The [generated rebuild](pass-002-verification.json) and [commented rebuild](../commentary/verification.json) match the original ROM. The source hashes agree with the [editorial audit](../commentary/audit.json), the [reading copy](../commentary/reading-after.asm) matches the source, and the current scaffold has 1,086 reviewed regions and 1,423 reviewed unit intersections.

[Round 1 findings](redirect/r1-motion/handoff.md) C1-motion-loop and R1-ending-copy were both consumed and verified in round 2. The [final transfer review](redirect/r2-boundaries/handoff.md) produced no new leads. The [lead ledger](leads.json) has no pending corrections. Recorded execution covers 8,561 bytes including assisted scenarios. Stages 4 and 5, two-player differences, natural completion and the last credits frame remain unverified. See [uncertainties](../commentary/uncertainties.md) for semantic limits. [No toolkit issues found](toolkit-issues.md).

The [document selection](../archive-options.json) retains both redirect handoffs, the original research plan and the previous commentary findings. Only superseded copies of phase instructions are omitted from the extra Markdown. The US title and year match the cartridge record in [gameplay research](gameplay.md). The workspace remains local. No archive, publication or cleanup was performed.
