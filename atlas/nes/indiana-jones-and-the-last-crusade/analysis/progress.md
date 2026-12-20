# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no prior checkpoint or leads. Baseline pending.

Baseline verified, see baseline-verification.json. Empty initial state. No inherited leads. Ordinary title and introduction, artificial st1–st9 trace windows collected via stages.py including sunset scene. Reviewing disjoint structural paths using class1.py and bank boundaries. No intermediate classification saved yet.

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

## Round 1 — commentary active

Input pass-001 verified. No inherited lead IDs. Full initial review required.

## Round 1 commentary handoff

[Scope and examples](handoffs/round1-commentary.md). Current-source readability covered. 2,402 entries including uncertainty notes on the 16 unknown intervals. [Verification](../commentary/verified-round1.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Classification unchanged at 262,117 / 262,160. One new [lead](leads.json), R1-frame-hook at E1C0. No toolkit issues found. Redirect and eventual editorial acceptance remain separate.

## Round 1 — redirect active

Checkpoint pass-001 and verified round 1 commentary. Input R1-frame-hook and remaining 16 intervals.

Redirect r1-contracts, pass-001. [Plan](redirect/r1-contracts/plan.md), [index](redirect/r1-contracts/index.txt), [callback comparisons](redirect/r1-contracts/refs.txt). E1C0 matches the bare hook type despite overwrite. EE6D stores the two-byte motion pointer EEA8 in its inline record. Both advance to independent review. Testing the two-parity timing model and temple $17 grid gate. No classifications changed.

[Redirect handoff](handoffs/round1-redirect.md), r1-contracts complete. R1-frame-hook, R1-motion, R1-delay proposed 28 static bytes, accepted 0 pending disassembly. Unchanged 68,916 code and 193,201 non-code, 43 unknown. Temple clue and timeout experiments extended artificial evidence with no conflicts. No toolkit issues found. [Report](toolkit-issues.md).

## Round 2 — disassembly active

Input pass-001, r1-contracts ready R1-frame-hook, R1-motion, R1-delay. Preserve observed entry and previous review.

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

## Round 2 — commentary active

Input verified pass-002, all three round 1 leads accepted. See [handoff](handoffs/round2-disassembly.md).

[Round 2 commentary](handoffs/round2-commentary.md) completed unchanged pass-002, 2402 reviewed entries and 3058 units, [byte-identical](../commentary/verified-round2.json). No new lead IDs. Editorial acceptance pending.

## Round 2 — redirect active

Input pass-002 and round 2 commentary. All R1 leads accepted. Review exact residuals against primary evidence and the corrected scene dispatcher names.

[Round 2 redirect](handoffs/round2-redirect.md) r2-scene complete on unchanged pass-002. [New slot, distance and IRQ comparison](redirect/r2-scene/review.md) proposes 18 Static code bytes (17 from data and one unknown), accepted 0 here. R2-irq-fixed and R2-irq-copies have explicit vector evidence. R2-scene-pair is inferential. Still 68,942 code, 193,203 non-code and 15 unknown. Reused scenario and verification evidence. No new inputs. [No toolkit issues found](toolkit-issues.md).

## Round 3 — disassembly active

Input pass-002, R2-irq-fixed, R2-irq-copies, R2-scene-pair from r2-scene.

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

## Round 3 — commentary active

Input verified pass-003. All three R2 leads accepted. See [handoff](handoffs/round3-disassembly.md).

## Round 3 commentary complete

[Handoff](handoffs/round3-commentary.md). Verified pass-003 commentary byte-identical after updating page tails, scene returns, tank distance and rider branches. All classified ranges reviewed. Structural classification remains incomplete at 14 unknown bytes in 12 gaps. Counts and evidence unchanged from pass-003. No new toolkit issues. Final editorial acceptance pending.

## Round 3 — redirect active

Input verified pass-003 and [round 3 commentary](handoffs/round3-commentary.md), no new leads from commentary. Check remaining claims against accepted scene pair.

## Round 3 redirect review

[r3-seams](redirect/r3-seams/review.md) on verified pass-003. [Ledger](redirect/r3-seams/results.txt) retains 14 bytes in 12 gaps. Compared service, selector, flag and NOP entry contracts. Movie and quest descriptors independently resolve the packed resource start immediately after 19E33. No discriminating structural proposal, no map changes, zero ready leads. Reused scenarios, no new inputs or toolkit issues. Incomplete pending coordinator review.

## Coordinator rejection review and editorial acceptance input

Checked the [r3 primary ledger](redirect/r3-seams/results.txt), [r2 scene comparisons](redirect/r2-scene/evidence.txt), [r1 placements](redirect/r1-contracts/index.txt), [writers](redirect/r1-contracts/probe.txt) and source against the [review](redirect/r3-seams/review.md). The two incoming tank jumps land on the second EA and single and double NOP starts both occur elsewhere. Either extra prefix remains indistinguishable from a separator. Castle has the same initialization prefix as ship but lacks the immediate interrupt adjacency of both accepted cases. Its alignment alternative is specific to five jump slots. The carry correction makes a bare actor return possible, but the two matching strings straddle different control boundaries. The three neighboring accepted returns at 189D8 have distinct transfers, while 29B96 shows adjacent data as well. Thus neither the three-byte run nor any individual return uniquely favors code or data. The descriptor pair anchors 19E34 without reaching back to 19E33. The other single-byte gaps lack a discriminating transfer or format even when considered separately, as detailed in r3-seams. No live caller requirement imposed. No corrected inference or useful test outstanding. Accept terminal incomplete classification on pass-003. Final editorial checks pending, including the new packed resource explanation.

## Terminal handoff — incomplete classification

ROM classification: 99.99% (262146 / 262160 bytes classified; 14 bytes unknown).

[Terminal report and exact residuals](handoffs/terminal.md). Final input and output pass-003, both maps validated, six leads verified and zero outstanding. [Rejection review](redirect/r3-seams/review.md) accepted. [Final commentary](handoffs/round3-editorial.md) and [audit](../commentary/audit.json) passed, reading refreshed. No toolkit issues found. Archive options preserve the additional handoffs, research plans, reviews and earlier progress and uncertainty notes. Only superseded copies of workflow instructions are omitted. No archive or publication performed.
