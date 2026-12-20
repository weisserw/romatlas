# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 disassembly evidence and handoff

No incoming leads. This is an easy-gain handoff for commentary then redirect, incomplete.

* Mapper 1, 256 KiB PRG and CHR RAM. Addresses in this ledger are hexadecimal file offsets except $CPU. Effective bank context for low scene pages is [2i,2i+1,30,31] where i is zero-based 16 KiB page. Fixed-only paths can leave low slots null. Traces preserve full aliases, including RAM at $07FD (reset installs JMP $D841), never counted as ROM. Reset $FF00, NMI $07FD and IRQ $FFF9 read at 4000A. Repeated 3FB7+i*4000 copies through page 14 carry vector $BFA7, SEI/CLD, PPU disable, vblank wait and RAM loader copy. Stored loader at $BFE0 uses mapper writes then jumps $FF00, classified as data because execution contract is RAM $0100. No claim that aliases actually reset this way in captured runs.
* Dispatcher 3D950 reinitializes stack and PPU, preserves A across setup, indexes $D99C and calls $FFC4 for bank, doubles selector and jumps via $FE from $D9A8. Twelve bank bytes followed by twelve words ending at nametable code. Selector zero from reset and eleven from 3D94D. 29F84 indexes $9F9E by $14. 29FF9 pushes a return address from 2A002 so targets add one. These establish the scenario contracts in stages.py and scenarios.json. Register edits and RAM flags alone prove no reachability. No prior lead IDs. Gameplay breadth now offers little against isolated remaining bytes.
* Trace files are [trace.summary, analysis.contexts items] from r1.py. Drop counts are expected for capacity zero, aggregate_dropped zero. Report1.py (lowercase filename) checks physical trace union against final code. Ordinary 5,671 opcode locations and 12,463 bytes. Total including artificial 9,986 and 21,706. 21,317 map bytes carry Observed. Post-review trial and sun windows plus alternate entries already represented by overlapping instructions account for differences. 14DB9 and similar branches use BIT abs to consume an alternate immediate load. 14719/14728 and CDFA have both streams observed. Map encodes one physical stream, alternate roots retained in trace JSON. CMP immediate at 1863C skips DEY. 3EB74 is a BRK guard against NMI reentry after BEQ +1. No general BRK traversal.
* class1.py, roots1.py, assemble1.py, refs1.py and save1.py document candidate construction from an initially empty map. Do not run these to overwrite a later map. Static analysis.discover_context reset-only reached 22 candidates before mapper barrier. Multi-root inspection limited to 1,000 visits. The separate finite traversal follows direct control flow inside a supported scene or into fixed ROM, no fixed-to-switchable target inference. Low-page continuations require their own page restored and fixed code assumes upper page fixed. This is structural calling context only. Direct paths join observed instructions or repeated routine families. Additional static roots include parallel controller/PPU helpers, scene initializers, entity comparisons, movie handlers and audio record consumers. scan.py and bounds.py checked unexpected runs against code boundaries, branches and masks. Nonofficial transitions examined as potential data or alternate entries. Pointers alone excluded.
* Page 3 $8A7B-family doubles the object selector for CE07 little-endian callback pairs through CEB9. $8B12 pulls stacked JSR address, reads four inline bytes and saves stacked address plus five into $0650/$0651,X. Repeated script records are bracketed by this exact call signature, coordinate pointers into $B3xx–$B5xx and matching resumptions or control transfers. Parallel initializers store $0654–$0656,X. Movie bytecode reads at 260A5 select 25C45 word pairs before JMP ($6C). Six fixed sound dispatchers at 3C17E, 3C56D, 3C77B, 3C8D7, 3C9F3 and 3C3AA load indexed high/low bytes for RTS. Plane separation sets entry counts 19/19/17/18/13/16. Nonzero pairs plus one reach related stream handlers, which advance channel pointers and return to channel loops.
* Generic Data decisions use repeated masks, low-value record fields, stepped arrays and pointers, ordered tile indices, pattern-plane runs and aligned FF tails in bounded spaces. Inspected bank density, nearby consumers, immediate/absolute references, repeated layouts, opcode runs and trace conflicts (survey.py, bounds.py, scan.py, refs1.py and ../traces/annotate1.log). Page 4 contains delimiter records and address runs, B–D have tile-like patterns and sequences, E begins with a directory followed by repeating event commands. Layout, internal segmentation and graphic encoding not established for broad mixed blocks. Text runs separated where supported. Exact ranges, per-region evidence and views in state.json and ../maps/pass-001.json. Reopen if a later consumer conflicts.
* Residuals in coverage1.txt. Return bytes ($60, $40) next to other returns or stubs may be secondary entrypoints or separators. Try page-crossing callbacks from fixed code, including $8000 jump families and biased selector tables. $EA before paired NOP entries on page 7 may be alignment or live delay. EEA8 reads BPL +0 after a JMP, test for stored continuations into this script. 3FC49–3FC62 uniform $A9 differs from an ordinary data run because 3FC46 directly jumps to $FC52 inside the same immediate-load train by PPU delay loops. Investigate alternate parity and delay entry contracts before deciding prefix data versus code. These small ambiguous fragments need specific redirect work. No rejection of entire ranges inferred from lack of gameplay hits.

### Round 1 verified checkpoint

Incomplete. Internal state.json and ../maps/current.json validated. [pass-001 verification](pass-001-verification.json) confirms byte-identical generation from [checkpoint map](../maps/pass-001.json) to [source](../generated/pass-001/game.asm). 2,386 evidence-bearing annotations cover 68,916 code and 193,201 non-code bytes (187,756 Data, 4,928 Text, 517 Padding). The 16-byte cartridge header is additional to the bank rows and included in non-code. Commentary review pending. No incoming leads. [Gameplay](gameplay.md), [scenarios](scenarios.json), [coverage](coverage1.txt) and [investigation](investigation.md) record ordinary and artificial evidence and residuals. 9,986 unique fetched physical opcode locations including shortcuts, 5,671 ordinary. [Toolkit report](toolkit-issues.md) — no toolkit issues found, no blockers.

unknown C010-C011 C104-C107 C399-C39A C5E4-C5E5 CC64-CC65 E1C0-E1C1 EEA8-EEAA 1462A-1462B 1801F-18020 190EC-190ED 19E33-19E34 1D171-1D172 1D28A-1D28B 1D297-1D298 3FB83-3FB84 3FC49-3FC62

ROM classification: 99.98% (262117 / 262160 bytes classified; 43 bytes unknown).
| PRG 8KiB | Code | Data incl text and padding | Unknown |
|---:|---:|---:|---:|
|0|6275|1917|0|
|1|221|7971|0|
|2|2218|5974|0|
|3|57|8135|0|
|4|6706|1486|0|
|5|186|8006|0|
|6|6642|1543|7|
|7|3827|4362|3|
|8|0|8192|0|
|9|57|8135|0|
|10|4906|3285|1|
|11|1187|7005|0|
|12|4967|3222|3|
|13|57|8135|0|
|14|5205|2984|3|
|15|57|8135|0|
|16|6167|2025|0|
|17|2127|6065|0|
|18|662|7530|0|
|19|1597|6595|0|
|20|2819|5373|0|
|21|141|8051|0|
|22|0|8192|0|
|23|57|8135|0|
|24|0|8192|0|
|25|57|8135|0|
|26|0|8192|0|
|27|57|8135|0|
|28|0|8192|0|
|29|57|8135|0|
|30|5893|2299|0|
|31|6714|1452|26|

## Pass-002

Incomplete. [Checkpoint map](../maps/pass-002.json), [verification](pass-002-verification.json), [generated](../generated/pass-002/game.asm), [map edits](save2.py). Restored pass-001 state, validated, saved and exported. Byte-identical rebuild, ROM SHA-256 2fe09f78f30c2eb4f6cc929fa4956241027327a2cc2504a47bd7b8e7ae212540. All 2,389 annotations have evidence. 68,942 code and 193,203 non-code including 16 header bytes. [No toolkit issues found](toolkit-issues.md).

Independent checks of [r1-contracts](redirect/r1-contracts/review.md) against ROM, source and traces. All three [leads](leads.json) verified, 26 new code bytes and 2 data, all Static. Physical hex ranges end exclusive.

* R1-frame-hook E1C0..E1C1 (.98), [6,7,30,31]. Three A1B0 writes use the same $46 slot and paired $0654/5 destinations as the fourth $92FF installation. CB99 reads both into $2E/F then jumps indirectly, leaving the CB2A call return intact. RTS alone fits between JMP and installer and preserves the reader. Overwrite limits reachability only.
* R1-motion EEA8..EEAA (.99), same banks. EE6D JSR stacks EE6F in physical terms. +3/+4 gives $AE98, +5 resumes EE74. Two indexed reads at Y=0,1 supply motion and saved copies. Prior JMP and next hook set both boundaries. Zero-displacement branch lacks comparable support.
* R1-delay 3FC49..3FC62 (.95), fixed bank 31. Reproduced [timing.py](redirect/r1-contracts/timing.py) exactly. PPU paths differ by three cycles (untaken branch and two NOPs versus taken on same page, plus the same JMP cost in each path). The train supports single-cycle tuning with no stack or carry change and no live A,N,Z through $FC60. The distinctive dual terminator and adjacent cycle corrections favor a skipped timing extension over separate filler. Actual play2 and play3 roots 3FC62,64,66,68,6A,6C,6E rejoin at 3FC70. For complete instructions the Static linear view spans 3FC49..3FC70. Retained the alternate entry in map evidence and comment, and Observed suffix from $FC60. Prior 14 overlapping bytes remain observed in traces. No earlier entry claimed.
 
Reused [scenarios](scenarios.json) through temple, Grail and sunset. No new inputs or edits to emulator state. [Coverage](coverage2.txt) via report2.py gives 11,726 physical opcode starts and 25,374 instruction bytes across mixed natural and artificial scenarios, zero conflicts, 21,303 bytes labeled Observed. Unconfirmed leap supplies no new link to the remaining gaps. Connected installers, reader and split loop already classified. Reviewed [residual windows](redirect/r1-contracts/index.txt) with the prior competing explanations. The C104 triplet after RTS could itself be adjacent returns as at 189D8, and the two skipped tank NOPs lack the parity or timing endpoint distinguishing the split train. Other single RTS/RTI sites lack a discriminating frame or data contract. No new easy route. Preserve these uncertainties for commentary and redirect.

unknown C010-C011 C104-C107 C399-C39A C5E4-C5E5 CC64-CC65 1462A-1462B 1801F-18020 190EC-190ED 19E33-19E34 1D171-1D172 1D28A-1D28B 1D297-1D298 3FB83-3FB84
ROM classification: 99.99% (262145 / 262160 bytes classified; 15 bytes unknown).
| PRG 8KiB | Code | Data incl text and padding | Unknown |
|---:|---:|---:|---:|
|0|6275|1917|0|
|1|221|7971|0|
|2|2218|5974|0|
|3|57|8135|0|
|4|6706|1486|0|
|5|186|8006|0|
|6|6642|1543|7|
|7|3828|4364|0|
|8|0|8192|0|
|9|57|8135|0|
|10|4906|3285|1|
|11|1187|7005|0|
|12|4967|3222|3|
|13|57|8135|0|
|14|5205|2984|3|
|15|57|8135|0|
|16|6167|2025|0|
|17|2127|6065|0|
|18|662|7530|0|
|19|1597|6595|0|
|20|2819|5373|0|
|21|141|8051|0|
|22|0|8192|0|
|23|57|8135|0|
|24|0|8192|0|
|25|57|8135|0|
|26|0|8192|0|
|27|57|8135|0|
|28|0|8192|0|
|29|57|8135|0|
|30|5893|2299|0|
|31|6739|1452|1|

## Pass-003

Incomplete. Restored pass-002, [validated, saved and exported](save3.py) analysis/state.json and maps/current.json. [Map](../maps/pass-003.json), [byte-identical verification](pass-003-verification.json), [generated source](../generated/pass-003/game.asm). 2,423 annotations all with evidence. 68,960 code, 193,186 non-code including 16 header bytes. [Leads](leads.json) all three R2 verified as Static. 17 bytes corrected from data and one prior gap. [No toolkit issues found](toolkit-issues.md). Commentary refresh pending.

[Independent checks](check3.py) over pass-002 and ROM, cross-checked against [scene comparisons](redirect/r2-scene/review.md). Physical hex intervals end exclusive.

* R2-irq-fixed 40009 $FFF9 [?, ?,30,31]. Reset sets control $1F. BIT uses $FFF8 and $FFFA begins the vectors. IRQ/BRK at $FFFE supplies both the exact target and frame consumed by the intervening RTI. No actual IRQ or successful BRK resumption claimed.
* R2-irq-copies 4009 + i*4000 for i=0..14. Identical 89-byte tails with their own local IRQ words under conditional MMC1 mode 2 [0,1,2i,2i+1]. $FFF9 only. Bootstrap and vector data preserved. No game switch to those views asserted.
* R2-scene-pair 1462A $861A [10,11,30,31] and 1C5AD $859D [14,15,30,31]. Ship release RTS and tank planes independently bound the preceding objects. ID 508 shortened to 1C59F..1C5AD. Loads seven apart feed a carry-linked counter checked against $06 and $DC. Index six gets explicit stage handling and gives $0300. Seven aliases plane two and jumps to $4000. No global index cap inferred. Among fifteen JMP slots only two predecessors have $40 and both specifically serve slot zero interrupt processing. All three isolated $40 bytes immediately before pass-002 code regions occur on these related stage pages, one per page. Distinct preceding layouts and nonaligned service positions make a coincident spacer or extra constant less compelling for the pair than the demonstrated single-byte interrupt return idiom. Moderate confidence .84. Requires intact interrupt frame. Normal StageNmi JSR bypasses both and its RTS cannot supply it. No known direct invocation.
* Castle 1801F [12,13,30,31] shares the page pattern but aligns $8010 initialization after five JMPs. This admits a concrete alignment byte and the service itself follows RTS with no $40. Retain unknown. No new constraints on other [residuals](redirect/r2-scene/review.md). Reused [scenarios](scenarios.json) through temple grid, timeout, Grail and sunset. No new input or RAM edits. Successful leap unconfirmed with no identified connection to gaps. [Coverage](coverage3.txt) via report2.py gives 11,726 physical opcode starts, 25,374 bytes including shortcuts, no conflicts, 21,303 Observed annotation bytes. No unchanged retries recommended. [Handoff](handoffs/round3-disassembly.md).

unknown C010-C011 C104-C107 C399-C39A C5E4-C5E5 CC64-CC65 1801F-18020 190EC-190ED 19E33-19E34 1D171-1D172 1D28A-1D28B 1D297-1D298 3FB83-3FB84
ROM classification: 99.99% (262146 / 262160 bytes classified; 14 bytes unknown).
| PRG 8KiB | Code | Data incl text and padding | Unknown |
|---:|---:|---:|---:|
|0|6275|1917|0|
|1|222|7970|0|
|2|2218|5974|0|
|3|58|8134|0|
|4|6706|1486|0|
|5|187|8005|0|
|6|6642|1543|7|
|7|3829|4363|0|
|8|0|8192|0|
|9|58|8134|0|
|10|4907|3285|0|
|11|1188|7004|0|
|12|4967|3222|3|
|13|58|8134|0|
|14|5206|2983|3|
|15|58|8134|0|
|16|6167|2025|0|
|17|2128|6064|0|
|18|662|7530|0|
|19|1598|6594|0|
|20|2819|5373|0|
|21|142|8050|0|
|22|0|8192|0|
|23|58|8134|0|
|24|0|8192|0|
|25|58|8134|0|
|26|0|8192|0|
|27|58|8134|0|
|28|0|8192|0|
|29|58|8134|0|
|30|5893|2299|0|
|31|6740|1451|1|
