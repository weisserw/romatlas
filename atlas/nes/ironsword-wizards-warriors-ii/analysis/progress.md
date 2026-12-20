# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input initialized empty state, no prior checkpoints or leads. Inspection and baseline pending. Free space 23 GiB, no prior scratch.

### Pass 1 measurements — incomplete
Static structural analysis plus bounded gameplay samples in [scenarios.json](scenarios.json), no incoming leads. See [investigation](investigation.md) for dispatch evidence, bank handling, residuals and limits. All classified regions have evidence. 4364 distinct sampled ROM instruction starts including artificial state, separate from classification. Observed region count in bytes excludes some alternate entries. Code 54742, data including header and padding 207387. Editorial review pending.
 
Bank, code, data, classified, unknown, unknown physical file offsets in hex
1211 regions, 9159 Observed bytes
header 0 16 16 0 
0 27247 5514 32761 7 03155 03D13 04F8D 04F8E 04F8F 052C3 0584E
1 4335 28430 32765 3 0FFF3 0FFF4 0FFF5
2 4091 28672 32763 5 10FD3 10FD4 17FF3 17FF4 17FF5
3 1561 31204 32765 3 1FFF3 1FFF4 1FFF5
4 2757 30008 32765 3 27FF3 27FF4 27FF5
5 893 31872 32765 3 2FFF3 2FFF4 2FFF5
6 496 32269 32765 3 37FF3 37FF4 37FF5
7 13362 19402 32764 4 3B686 3FFF3 3FFF4 3FFF5
ROM classification: 99.99% (262129 / 262160 bytes classified; 31 bytes unknown).

[Baseline](baseline-verification.json), [first map](pass-001-verification.json) at 262110 classified and [current verified checkpoint](pass-001b-verification.json) after RAM template annotation all rebuilt byte-identically to ee026cae8fb9953cb22cef92313d429aa4c8600f05c699ef47e22061518f691e. map.validate, save, export succeeded. [Toolkit](toolkit-issues.md) one documented missing feature NES-1, no bugs or blocker. Disk 23 GiB free, scratch about 200 KiB.

### Round 1 — commentary in progress

Input pass-001b. Coordinator confirmed unique classified count and map digest. No lead IDs consumed or produced in disassembly. [Handoff](disassembly-1.md).

### Round 1 — commentary handoff

Input and output map pass-001b unchanged. [Commentary](commentary-1.md) covers the current source, including 14 uncertainty notes. The [fresh rebuild](../commentary/verification.json) matched ee026cae8fb9953cb22cef92313d429aa4c8600f05c699ef47e22061518f691e and reading-after.asm was refreshed. No leads consumed or produced. No new toolkit findings. [NES-1](toolkit-issues.md) is a nonblocking missing feature. Final editorial audit pending. Continue to redirect with the [open questions](../commentary/uncertainties.md).

### Round 1 — corrected commentary handoff

Coordinator feedback exposed a faulty condition-naming rule in the initial commentary. Replaced inferred branch conditions throughout the source, clarified nontrivial handlers and data consumers, and regrouped the reviewed units while preserving the scaffold. [Corrected handoff](commentary-1.md), [review details](../commentary/progress.md), [fresh byte-identical build](../commentary/verification.json) and refreshed reading copy ready. No map, lead, classification or toolkit changes.

### Round 1 — redirect in progress

Input pass-001b and corrected commentary 53862666, 31 unknown bytes. No previous lead IDs. Review isolated exits, palette boundary, mapper tails and other promising questions.

### Round 1 — redirect handoff

pass-001b unchanged. [Handoff](redirect-1.md), [ledger and checks](redirect/r1/check.txt), [review](redirect/r1/review.md). Added R1-NMI, R1-PLAYER, R1-PROBE, R1-HUD using replicated templates, matching downstream transfers, stack and flag contracts. Added blocked R1-COLOR, R1-DOUBLE, R1-WAIT. 27 proposed static bytes, zero newly accepted. No new toolkit findings. Disk 23 GiB free, scratch 4.8 MiB.

## Round 2 — disassembly in progress

Input pass-001b, four ready proposals R1-NMI, R1-PLAYER, R1-PROBE, R1-HUD. Check structural contracts independently.

### Round 2 — disassembly handoff, incomplete

[Pass 2 evidence and remaining questions](disassembly-2.md). Verified R1-NMI, R1-PLAYER, R1-PROBE and R1-HUD, adding 27 Static code bytes. R1-COLOR, R1-DOUBLE and R1-WAIT remain blocked. Reused prior scenarios. Commentary next.
[Checkpoint](pass-002-verification.json) validated, saved and exported. Byte-identical rebuild ee026cae8fb9953cb22cef92313d429aa4c8600f05c699ef47e22061518f691e. Map SHA256 8e9966cd91f4a8dd757a19358372d143586aa6437458cc1954bf35ca9c19a68c. [NES-1](toolkit-issues.md) one existing missing feature, no bugs or blockers. Disk 23 GiB free, scratch 4.8 MiB before and after.

54,769 code and 207,387 data including header and padding. All regions have evidence, unique byte union checked. Execution unchanged at 4364 sampled ROM starts including artificial routes. Bank, code, data, classified, unknown and remaining physical offsets follow.

```
1221 regions, 9159 Observed bytes
header 0 16 16 0 
0 27251 5514 32765 3 03155 052C3 0584E
1 4338 28430 32768 0 
2 4096 28672 32768 0 
3 1564 31204 32768 0 
4 2760 30008 32768 0 
5 896 31872 32768 0 
6 499 32269 32768 0 
7 13365 19402 32767 1 3B686
ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).
```

### Round 2 — commentary in progress

Input pass-002. Preserve pass-001b commentary, carry valid credit and explain the four newly accepted leads.

[Round 2 commentary](commentary-2.md) verified byte-identically, pass-002 unchanged, reading refreshed, prior round preserved. No new lead IDs.

### Round 2 — redirect in progress

Input pass-002, source baa01157. Review R1-COLOR, R1-DOUBLE, R1-WAIT, including cohort and alignment evidence.
## Redirect 2 on pass-002 — incomplete

Map SHA256 8e9966cd91f4a8dd757a19358372d143586aa6437458cc1954bf35ca9c19a68c. [Review and methods](redirect/r2/review.md), [exact ledger](redirect/r2/result.txt), [lead history](leads.json). The control-flow gap comparison and stack contracts reopen R1-WAIT ($0584E) and R1-DOUBLE ($3B686 and more weakly $052C3) for independent static RTS review. Three proposed, zero newly accepted. R1-COLOR ($03155) remains blocked within a nine-byte gap. New area 15 selector constraint in review for commentary. Prior gameplay reused through credits. No new toolkit issues. Continue to disassembly.

54,769 code, 207,387 data. ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

### Round 3 — disassembly in progress

Input pass-002, independent assessment of reopened R1-WAIT and R1-DOUBLE.

### Pass 003 measurements — incomplete

[Evidence and decisions](disassembly-3.md). R1-DOUBLE verified both Static returns, R1-WAIT blocked after correcting the caller attribution, R1-COLOR unchanged. Reused progression. 54,771 code and 207,387 data including header and padding. Every region has evidence and unique physical coverage checked. No new execution, 4364 sampled ROM instruction starts including artificial cases. [Checkpoint](pass-003-verification.json) validated, saved, exported and rebuilt byte-identically to ee026cae8fb9953cb22cef92313d429aa4c8600f05c699ef47e22061518f691e. Map SHA256 3458880a7e008968dcdfa545fb327ecb51881ac79a093688ff8001402dd94456. [Toolkit](toolkit-issues.md) one existing missing feature NES-1, no bugs or blockers. Disk 24 GiB free and scratch 4.8 MiB before and after. Commentary next.

Bank, code, data, classified, unknown, remaining physical offsets in hex

```
1223 regions, 9159 Observed bytes
header 0 16 16 0 
0 27252 5514 32766 2 03155 0584E
1 4338 28430 32768 0 
2 4096 28672 32768 0 
3 1564 31204 32768 0 
4 2760 30008 32768 0 
5 896 31872 32768 0 
6 499 32269 32768 0 
7 13366 19402 32768 0 
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
```

### Round 3 — commentary in progress

Input pass-003. Retain prior review and update R1-DOUBLE and corrected R1-WAIT findings.

### Round 3 — redirect in progress

Input pass-003, [verified commentary](commentary-3.md). Review R1-WAIT after corrected stack contract and R1-COLOR.

### Round 3 — terminal redirect review and final acceptance pending

Pass-003 unchanged. [Handoff](redirect-3.md), [rejection review](redirect/r3/review.md), [lead history](leads.json). R1-COLOR and R1-WAIT reviewed, neither ready. No new proposals. Coordinator independently checked the [probe outcomes](redirect/r3/result.txt), [split targets and palette bytes](redirect/r3/split.txt), [reference tests](redirect/r1/check.txt), [incoming edges](redirect/r2/result.txt) and pass-003 reading copy.

The $BEAF and $CD8E exits have three and two bypass branches respectively. That supports return code beside a nonreturning jump only where a separate path or routine contract supports that return. At $D83E the self-loop has no fallthrough, the earlier scene call returns before the intervening palette, and independent calls anchor $D83F. Unlike the accepted paired exits, the local path has no preserved caller frame. Position favors a spare RTS but leaves a separate scalar plausible. At $B145, adjacent area selectors $1D–1F start at $B146. The four stepped pairs support data through $B144. Triple controls have real stride-three consumers and lack any counterpart to the high bits of $60. This weakens a ninth plain color without excluding a different field. No supported dispatch slot like the accepted HUD stub. The split tests cover the cited bases only. Neither case depends on proving natural use. No further discriminating route identified. Accept terminal incomplete after final editorial checks. Existing NES-1 nonblocking. No leads consumed or produced by round 3 commentary.

## Terminal handoff — incomplete ROM classification

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

The percentage rounds up. [Pass-003](pass-003-verification.json) is final, with 54,771 code and 207,387 data bytes including header and padding. Physical $03155 and $0584E remain unknown. [Lead outcomes](leads.json) are verified for R1-NMI, R1-PLAYER, R1-PROBE, R1-HUD and R1-DOUBLE. R1-COLOR and R1-WAIT remain unresolved for the reasons in the coordinator review above. No ready leads or interrupted phases. [Scenarios](scenarios.json) document 12 milestones, including artificial progression through credits. Execution samples cover 4,364 distinct ROM starts, with 9,159 bytes in Observed regions. Static classification implies no execution claim.

[Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed after targeted repairs, 1,225 regions and 1,545 units. [Source](../commentary/source/game.asm) SHA256 0a4adad4d0dc45fee91dc76753d259a972d509341e0c48348ecbb493702aa5d7 matches [verification](../commentary/verification.json). [Reading copy](../commentary/reading-after.asm) matches the source body. The configured store and map validators passed. Frozen comparisons match current state and map. Input digest unchanged, byte-identical rebuild. See [uncertainties](../commentary/uncertainties.md) and [toolkit report](toolkit-issues.md), one nonblocking missing feature NES-1, no reported bugs.

[Archive options](../archive-options.json) account for 36 Markdown files under analysis and commentary. Nineteen additional documents preserve all phase handoffs, redirect plans and reviews, and prior progress and uncertainties. Seven omission choices cover six identical instruction copies and a superseded scratch handoff. Remaining ten are standard or explicitly recognized. No archive, publication, toolkit change or workspace cleanup performed by the coordinator. Free space 24 GiB, scratch 4.8 MiB.

## Round 4 — pass-004 complete under the user’s two-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user explicitly authorized generic Data for this batch only. Independent evidence still supports 262,158 bytes. The two additional bytes have Manual provenance, confidence zero and unknown meaning. Neither classification establishes execution or rules out code.

[Preflight and edit](pass4.py) matched state and current map to [pass-003](../maps/pass-003.json), verified input identity and found exactly [[12629,1],[22606,1]] uncovered, below the ten-byte limit. Both are $60 in AxROM bank 0 with effective slots [0,1,2,3]. The [terminal review](redirect-3.md) still applies.

- File $03155 (12629), CPU $B145, R1-COLOR. The stepped pairs end at $B144. A separate field or RTS could precede the selectors at $B146.
- File $0584E (22606), CPU $D83E, R1-WAIT. The self-loop has no fallthrough or established bypass preserving a caller frame. A spare RTS or scalar could precede the independent entry at $D83F.

Both [lead hypotheses](leads.json) remain blocked pending new evidence. No ready leads, new research or gameplay. Execution totals remain 4,364 sampled starts and 9,159 Observed bytes. All prior regions preserved. Internal validation and export passed, [pass-004 rebuild](pass-004-verification.json) byte-identical. Map SHA256 1cf2584dd065da4a933f219a0a61b6dba76ae2e1affe010dc1b585a0ff8e38d6. [NES-1](toolkit-issues.md) remains nonblocking. Ready for commentary.

Physical bank counts include both Manual bytes in bank 0. Total 54,771 code and 207,389 data including header and padding.

```
Bank     Code   Data   Classified Unknown
header      0     16      16       0
0       27252   5516   32768       0
1        4338  28430   32768       0
2        4096  28672   32768       0
3        1564  31204   32768       0
4        2760  30008   32768       0
5         896  31872   32768       0
6         499  32269   32768       0
7       13366  19402   32768       0
```

[Round 4 handoff](disassembly-4.md)

## Round 4 commentary complete

[Pass-004 handoff](commentary-4.md). Editorial audit passed for all 1,225 regions and 1,547 units. Fresh rebuild byte-identical, reading copy refreshed. Both Manual bytes remain ambiguous. No deferred source ranges.

## Round 4 redirect closed

[Pass-004 closure](redirect-4.md) verified gap-free coverage of 262,160 bytes including two authorized Manual Data bytes of unknown meaning. Prior rejection review unchanged. No pending structural leads or new proposals.

## Round 4 terminal handoff under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Disassembly](disassembly-4.md) moved pass-003 to [pass-004](pass-004-verification.json). [Commentary](commentary-4.md) and [redirect closure](redirect-4.md) retained pass-004. No ready leads consumed or produced. The earlier rejection review stands. The two authorized Manual Data bytes [[12629,1],[22606,1]] close the map only. Structural evidence covers 262,158 bytes. The possible field and spare return interpretations above remain unresolved. All 12 prior scenario milestones retained. [NES-1](toolkit-issues.md) remains the sole missing feature, with no reported bugs or blockers.

Coordinator verified the input digest, both validators, prior regions and metadata except the incremented ID counter, full partition, checkpoint and both frozen comparisons. [Strict audit](../commentary/audit.json) passed 1,225 regions and 1,547 units. [Verification](../commentary/verification.json) matched the original byte for byte. [Source](../commentary/source/game.asm) SHA256 aef7ec758827be190bfac3b71f481bd07617f05a847c8b73f8c8926dbdceffbd matches both reports and the [reading copy](../commentary/reading-after.asm) matches the source expansion.

[Archive options](../archive-options.json) retain the fallback record and checked NES profile. Of 45 Markdown files, ten are standard or recognized, 25 selected explicitly and ten omitted (nine duplicate instructions and one superseded scratch handoff). All final handoffs and prior editorial conclusions retained. Ready for archive. No archive, publication, toolkit change or cleanup performed. Free space 23 GiB, scratch 4.8 MiB.
