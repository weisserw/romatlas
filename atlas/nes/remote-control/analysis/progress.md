# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly in progress

Input initialized analysis/state.json, no baseline or prior checkpoint. No leads consumed.

## Round 1 disassembly · pass-001 incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Only physical $1F6C0 remains, PRG 15 CPU $F6B0. A fifth RTS beside four called hooks is structurally ambiguous. See [audit](pass1-notes.md) and [scenarios](scenarios.json). No leads were pending. Baseline and [pass-001 verification](pass-001-verification.json) passed. map.validate, map.save and map.export succeeded. [Checkpoint](../maps/pass-001.json) regenerated [source](../generated/pass-001/game.asm) byte-identically. ROM SHA-256 9ead7cf790212da63eb649e9d733b33e3e694f1f6a89b8435a101fc57b8b9ff0. [NES-01](toolkit-issues.md) documents the buttons-array workaround.

All 546 regions carry evidence, 104 have labels. Commentary pending. Natural play to quiz choices, artificial second round, elimination, lightning board and winner display. Accepted observed coverage counts 2417 instruction starts across both kinds of route. The table includes header, graphics and padding as data. PRG units are 8 KiB and CHR pages 4 KiB.

| Bank | Code | Data | Observed code | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 01 | 9 | 8183 | 0 | 8192 | 0 |
| PRG 02 | 973 | 7219 | 612 | 8192 | 0 |
| PRG 03 | 3896 | 4296 | 1536 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 05 | 9 | 8183 | 0 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 07 | 9 | 8183 | 0 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 09 | 9 | 8183 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 11 | 9 | 8183 | 0 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 13 | 9 | 8183 | 0 | 8192 | 0 |
| PRG 14 | 6687 | 1505 | 830 | 8192 | 0 |
| PRG 15 | 6714 | 1477 | 2096 | 8191 | 1 |
| CHR 00 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 01 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 02 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 03 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 04 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 05 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 06 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 07 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 08 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 09 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 10 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 11 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 12 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 13 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 14 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 15 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 16 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 17 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 18 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 19 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 20 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 21 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 22 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 23 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 24 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 25 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 26 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 27 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 28 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 29 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 30 | 0 | 4096 | 0 | 4096 | 0 |
| CHR 31 | 0 | 4096 | 0 | 4096 | 0 |
| Total | 18324 | 243835 | 5074 | 262159 | 1 |

## Round 1 · Commentary in progress

Input pass-001 verified. Disassembly produced no lead IDs. Exact internal complement independently confirmed at $1F6C0.

## Round 1 · Commentary handoff

Input and output structural checkpoint pass-001 unchanged, no lead IDs consumed or created. [Readable source and scope](../commentary/progress.md) cover all classified ranges. All 547 scaffold entries reviewed including the [single unknown](../commentary/uncertainties.md). [Fresh verification](../commentary/verification.json) rebuilt byte-identically and [reading copy](../commentary/reading-after.asm) refreshed. No new toolkit issue. Redirect should review the text hook contract at physical $1F6C0. Final editorial audit is reserved for acceptance.

## Round 1 · Redirect in progress

Pass-001 and verified commentary, no ready lead IDs. Review the single residual and progression evidence.

## Round 1 · Redirect r01-text handoff

Pass-001 unchanged. 262159/262160 classified. Proposed and newly accepted 0. Added text-return-f6b0 blocked, none ready. [Review and exact gap](redirect/r01-text/review.md) compare hook families, transformed dispatches, bank aliases and padding. Physical $1F6C0 PRG 15 CPU $F6B0 remains ambiguous. [Progression](scenarios.json) now includes artificial computer-only ending. Reported escape f/p/q commentary mismatch to coordinator. No new toolkit issue. Incomplete pending coordinator review.

## Round 1 · Final commentary acceptance after r01-text

Pass-001 unchanged. [Corrections](../commentary/progress.md) cover escape f, p and q and the shared setup calls. Rechecked twelve handler pointers and three split NMI tables. [Audit](../commentary/audit.json) passed with 547 regions and 655 unit slices, a fresh byte-identical rebuild and [refreshed reading copy](../commentary/reading-after.asm). No structural edits or lead changes. Physical $1F6C0 remains unknown.

## Round 1 · Terminal incomplete handoff

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Final checkpoint [pass-001](pass-001-verification.json), [current map](../maps/current.json) and [state](state.json) unchanged through commentary and redirect. Both configured store and map validators returned ok. All 546 classified regions have evidence. [Commentary](../commentary/progress.md) passed [final editorial audit](../commentary/audit.json) with byte-identical source. Natural play reached the quiz. [Artificial progression](scenarios.json) covered round two, elimination, lightning play, victory and computer-only defeat, with some stale graphics. One missing feature [NES-01](toolkit-issues.md), no toolkit blocker.

Coordinator decision on [r01-text](redirect/r01-text/review.md) and [lead](leads.json) text-return-f6b0, no ready leads. Replayed check.py with identical results and inspected the parser, text calls, table, hook boundaries and accepted static helper evidence. The predecessor words establish e/f/p/q at $F65D through $F660. They establish no fifth slot in the second run. Two cursor limits and two character hooks account for $F6AC through $F6AF. The printable path calls $F6B1 directly. No identified dispatcher or bank alias consumes physical $1F6C0. This narrows the transfer evidence only. Unlike the static timer and formatter, the isolated return has no independently constrained state transformation. An extra stub and an intervening spare byte fit equally. The preceding returns are code, so they cannot establish a non-code run, and the FF padding model does not apply. Additional quiz inputs reuse those interfaces. No discriminating test remains on current evidence. Reopen for independent interface, pointer or spacer evidence. Editorial corrections do not change this decision.

[Preservation options](../archive-options.json) select the pass evidence and redirect plan and review. All additional Markdown records are durable. No archive operation performed.

## Round 2 · Disassembly handoff from pass-001 to pass-002

Map coverage including the exception follows.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence-backed classification alone remains 262159 / 262160 bytes, with one unresolved structural role. The user authorized generic Data with Manual provenance solely for the independently verified complement `[[128704, 1]]`, physical [128704, 128705), $1F6C0, PRG 15 CPU $F6B0. A fifth return stub and a spare byte remain plausible. [Region 547](pass2-notes.md) carries zero confidence and unknown meaning. No new reachability claim. No gameplay or research. No lead IDs consumed or produced. [text-return-f6b0](leads.json) remains blocked.

All 546 earlier regions are unchanged. The round 1 bank table still applies except PRG 15 now has 6714 code, 1478 mapped data including the exception, 2096 observed code, 8192 classified and zero gaps. Totals are 18324 code, 243836 mapped data and 5074 observed code. All 547 regions carry notes and 104 have labels.

[State](state.json) and [current map](../maps/current.json) validated and match [pass-002](../maps/pass-002.json). [Fresh rebuild](pass-002-verification.json) was byte-identical. One existing missing feature [NES-01](toolkit-issues.md), no new issues or blockers. Next phase is commentary on pass-002.

## Round 2 · Commentary and final editorial handoff on pass-002

Preserved [round 1 commentary](round-1/commentary/progress.md) before preparing the fresh baseline. [Full review](../commentary/progress.md) carried 546 unchanged regions and documented [region 547](../commentary/source/game.asm#L10799) as Manual Data of unknown meaning. The exception leaves one byte structurally unresolved. No readability backlog. [Strict audit](../commentary/audit.json) passed for 547 regions and 655 unit slices. Fresh rebuild byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. ROM, maps, state and lead status unchanged.

## Round 2 · Redirect r02-closeout handoff

[Pass-002](../maps/pass-002.json) unchanged. Verified contiguous coverage of 262160/262160 bytes, zero gaps, including one user-authorized Manual Data exception at physical $1F6C0 (128704), PRG 15 CPU $F6B0. This redirect proposed and accepted zero bytes. No [leads](leads.json) added, updated or ready.

Reused the [r01-text review](redirect/r01-text/review.md) and [results](redirect/r01-text/results.txt). Four called hooks and direct entry at $F6B1 leave the intervening $60 consistent with either a fifth stub or a spare byte. The Manual annotation supplies no new structural or reachability evidence. text-return-f6b0 remains blocked pending an independent slot, pointer producer or spacer convention. No further research or gameplay.

## Round 2 · Terminal coordinator handoff under the manual exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) is final for this batch. Structural evidence supports 262159 bytes. The user authorized [Manual Data](pass2-notes.md) solely for decimal [[128704, 1]]. The four preceding hook targets and the call past this byte leave both a stub and a spare byte possible. Its meaning and execution remain unresolved. No ready [leads](leads.json) or pending editorial work.

The state, map, checkpoint and frozen commentary inputs agree. Both validators passed. The checkpoint and [commented assembly](../commentary/source/game.asm) rebuilt byte-identically. The [strict audit](../commentary/audit.json) passed again after redirect for 547 regions and 655 unit slices. [Reading copy](../commentary/reading-after.asm) refreshed. One existing missing feature [NES-01](toolkit-issues.md) has a workaround. No toolkit blocker.

[Archive options](../archive-options.json) retain the exception, game profile and six additional final documents. Only three identical copies of commentary instructions are marked for omission. The workspace retains all prior work. No archive, publication or cleanup performed.
