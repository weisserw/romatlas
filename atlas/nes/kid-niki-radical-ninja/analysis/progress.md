# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Initialized workspace, no checkpoint or incoming leads. Baseline pending. Separate phase workers run sequentially. Keep local evidence intact as requested, no cleanup, toolkit changes, archive execution or publication.

## Pass 001 · disassembly incomplete

ROM classification: 81.18% (212810 / 262160 bytes classified; 49350 bytes unknown).

37825 code and 174985 non-code including 16-byte header. All 1037 regions carry evidence. Editorial review pending. [Exact unknown intervals](p1/unknown.json) are half-open file offsets. PRG counts exclude header.

8 KiB bank | Code | Data | Unknown
---|---:|---:|---:
0|7739|141|312
1|2780|5070|342
2|2010|32|6150
3|2033|3384|2775
4|2021|5708|463
5|66|8126|0
6|1352|5796|1044
7|66|7981|145
8|1511|4804|1877
9|494|7546|152
10|5715|1409|1068
11|494|7546|152
12|1910|4541|1741
13|475|7565|152
14|1858|6006|328
15|66|6860|1266
16|1941|5608|643
17|475|6556|1161
18|2557|1674|3961
19|475|7565|152
20|449|548|7195
21|18|4327|3847
22|909|16|7267
23|339|712|7141
24|0|8192|0
25|18|8174|0
26|0|8192|0
27|18|8174|0
28|0|8192|0
29|18|8172|2
30|0|8192|0
31|18|8160|14

No incoming leads or prior classifications. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. map.validate succeeded, state.json saved and maps/current.json exported. [Map](../maps/pass-001.json) SHA256 1c83190a98a63f7bb4f21dc2742fc29a5cb10d7e4dc338d41ef9aac259c48199. [Source](../generated/pass-001/game.asm) has empty diagnostics. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Replay checklist](scenarios.json), [gameplay](gameplay.md), [opening](p1/intro.json), [natural attack](p1/main.json) and [combined contexts](p1/last.json). Trace detail intentionally dropped at capacity zero, no aggregate drops. 7090 observed code bytes in map, including artificial. Natural menu and R1, assisted R2/3/7/8, bosses and ending confirmed by frames and bank changes. Second session aggregate unique instruction counts progressed 1862, 3620, 3711, 4037, 4448 across short attack/final/endtrace/duel/battle windows. Counts include differing artificial contexts. No claim of continuous execution coverage. One opening timeout, subsequent short windows successful.

Physical pages here mean 16 KiB pairs i mapping to [0,1,2i,2i+1] after MMC1 setup. Reset $FFCE [0,1,30,31] static discover_context budget 100 stopped at mapper write after two candidates. Traced alias [0,1,0,1] at $FFD6 includes distinct page 0 LDY encoding. [CFG](p1/cfg.py) and [classification](p1/data.py) use toolkit opcode lengths, observed entries, fixed jump veneers, repeated stage contracts and bounded branch closure. $BF41 serializes control and PRG via $BF86. $855E consumes marker plus LE destination and restores prior bank via $85AA. $868F pops caller into pointer and dispatches through inline words. Accepted handler groups have coherent branches, shared state and returns, adjacent code or masks constrain table slices. $8714/$8724 LDX absolute overlaps $8715/$8725 LDA #0, both observed, map renders longer path. Pages 2–9 use $C051/$C053 callbacks through $A0AB/$8D33 and screen pointers at $C031. Pages 12–15 use $8B83 directory and $8BA6 expansion. Page 13 $E941 crosses next pointer under simple expansion, so only generic data. [Map construction](p1/build.py) records patterns and boundaries. Scripts document original empty-store run, do not rerun over current state.

Redirect priorities after commentary: recover page 10/11 actor dispatch contracts ($BA07 and $BA19, indexed object states) and page 1 presentation callbacks. Check nested stage handlers and repeated residual structures, including page 7/8 copies of page 6 code before packed tails. Distinguish embedded tables from routines via callback and record boundaries. Additional play should target specific unresolved selectors rather than repeat generic stage visits. Keep static reachability open.

## Round 1 · commentary in progress

Input pass-001 validated, classified union independently checked. No lead IDs consumed or produced.

## Round 1 · commentary handoff

[Current-source readability](../commentary/progress.md) completed on pass-001 with all 1,207 regions reviewed, 1,281 units and honest notes on 170 unknown intervals. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No classification changes or deferred classified ranges. Editorial audit pending. [Redirect questions](../commentary/uncertainties.md) cover actor kind bounds, presentation selectors and an anomalous pattern stream. No lead IDs consumed or produced.

Round 1 commentary output [handoff](../commentary/progress.md) · [verification](../commentary/verification.json). Frozen state and map match pass-001. Verified source 74b092f0… is present in reading copy. Reviewed 1207 regions and 1281 units, including shared branch corrections. No lead IDs exchanged.

## Round 1 · redirect in progress

Input pass-001 and round 1 [questions](../commentary/uncertainties.md). No existing lead IDs.

## Round 1 redirect handoff

Input pass-001 unchanged, 49,350 unknown across 170 intervals. [Exact ledger](redirect/r1/ledger.json) and [combined findings](redirect/r1/handoff.md). [Ready](leads.json) R1-actors, R1-scenes, R1-stages, R1-tails, R1-repair. 24,993 code and 24,354 non-code proposed plus a 13-byte data-to-code correction in region 779. No annotation changes. Corrected the $8074 veneer handling, checked scene, stage and actor selector bounds, bank copies, independent entry contracts and record structure. [Starts](redirect/r1/starts.json) includes 388 distinct previously unknown instruction starts fetched after artificial stage changes. [Scenarios](scenarios.json) adds rounds 4–6. Three isolated bytes held at file 27679, 174871, 183950 pending stronger evidence. No toolkit findings. Next phase independently validate the full batch.

## Round 2 · disassembly in progress

Input pass-001, all five R1 leads for independent evaluation. Preserve commentary and R1 evidence.

## Pass 002 · disassembly incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

62831 code and 199326 non-code including the 16-byte header. All 1834 annotations have evidence. 7981 code bytes have Observed provenance including assisted sessions. [Independent checks](p2/check.py) on frozen pass-001, [map construction](p2/build.py), [ledger](redirect/r1/ledger.json), [contracts](redirect/r1/handoff.md). Physical 16 KiB page i maps [0,1,2i,2i+1], fixed page zero leaves upper slots unspecified where independent. All five [leads](leads.json) verified, retry only on conflict.

8 KiB PRG | Code | Data | Unknown
---|---:|---:|---:
0|7883|309|0
1|2780|5412|0
2|3649|4543|0
3|3190|5001|1
4|2021|6171|0
5|66|8126|0
6|2033|6159|0
7|114|8078|0
8|3205|4987|0
9|494|7698|0
10|6287|1905|0
11|494|7698|0
12|2788|5404|0
13|475|7717|0
14|1858|6334|0
15|542|7650|0
16|1987|6205|0
17|951|7241|0
18|3860|4332|0
19|475|7717|0
20|4187|4005|0
21|2667|5524|1
22|5695|2496|1
23|5058|3134|0
24|0|8192|0
25|18|8174|0
26|0|8192|0
27|18|8174|0
28|0|8192|0
29|18|8174|0
30|0|8192|0
31|18|8174|0

R1-actors verified. $BF86 maps 8/9 to 10/11. $BA19 subtracts 39 and $BA07 uses lower kinds directly. Two 39-word dispatches end before separate bodies. Record walk from $C68F and $CA0B gives 112 and 22 terminated lists ending at $C993 and $CB61, maximum kinds 77 and 71. Page 11 $C3FD has eight 40-byte rows ending at selected RTS $C54D. $CC4E matches repeated double-pop exits and $EA12 matches the $EA81 case separator with same tail and next comparison.

R1-scenes verified. Paired indexed loads and indirect jump through $00 at six scene directories. $A7 and $67 state paths, masked subdispatches, $EB74 coordinate boundary and shared exits support extents. $F34D requires Y and $0A/B pointing to a word. Caller open.

R1-stages verified. $0379 slot and $3E phase selectors feed paired reads. Adjacent scans and handlers constrain 5/10 slot and eight phase counts. Page 9 five-byte seeds and repeated banner patterns distinguish data. $C4A6 increments $3B and returns before paired positions, matching sibling phase exits.

R1-tails verified. Pages 14 and 15 yielded exact 3264, 64 and 16 byte expansions ending at $FFCC, $E068 and $FFC4 respectively. Residues match nearby compressed patterns, including shared bank suffix, without assigning ownership.

R1-repair verified. Region 779 retained from 142576 onward. Reclassified [142563,142576) as static code. Page 8 $ECB0..$ECDF matches page 7 $ECA3..$ECD2 exactly. $ECBC branches to $ECD3 and three branches join at $ECD9 before stores and return.

All 92 dispatch slices target instruction boundaries. 90 stacked descriptors skipped, banked calls resolved via selector, direct edges close including the known overlapping $8715/$8725 entries. Reviewed entry contracts and residual data with ledger references, recurring sprite, color, coordinate and parameter groups. Generic Data retains uncertain internal formats. No claim all indices occur. Reused [scenarios](scenarios.json) spanning eight rounds, boss encounters and ending, with [assisted routes](redirect/r1/routes.jsonl) and fetch4/5/6.json confirming 388 new starts (891 bytes) by physical offset and bank context. No new gameplay or edits to RAM. No selector indication for residuals.

Held single bytes at 27679 (1:$EC0F NOP after sound tail), 174871 (10:$EB07 second RTS) and 183950 (11:$CE7E RTS after draw tail). Checked adjacent instructions and sibling JMP/return layouts. Page 11 $E7DB goes straight into sprite data after the same drawing jump. No matching alternate path, distinctive repeated case layout like $EA12, or terminal directory entry. Inert code versus separator remains open. Seek an independent template or indirect entry before retrying. Forcing PC cannot discriminate. Commentary and editorial review pending on new source.

map.validate passed, analysis/state.json and maps/current.json identical. [Checkpoint verification](pass-002-verification.json) byte-identical, [map](../maps/pass-002.json) SHA256 1a5a7795235c083e213623d11d6a10f80233956f0f09436846a2c6aa14da252f. [Assembly](../generated/pass-002/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · commentary in progress

Input pass-002, union checked. All R1 leads verified, no pending IDs. Preserve round 1 before preparing the changed baseline.

[Pass-002 commentary](../commentary/progress.md) verified byte-identical, 1837 reviewed regions and 2210 units. Reading copy matched source 1b88c541… and frozen map/state matched checkpoint. No lead IDs exchanged. [Area return finding](../commentary/uncertainties.md) feeds redirect.

## Round 2 · redirect in progress

Input pass-002 unchanged, three single-byte gaps. All five R1 IDs verified. Review exact premises before a terminal decision.

R2 [plan](redirect/r2/plan.md) compares synthetic returns, full task dispatch order and actual frame consumption against the three holds. R1 checked direct pointers and local branches.

R2 [rejection review and ledger](redirect/r2/handoff.md) complete for coordinator inspection. Three holds unchanged. $858C stacks an operand address, tasks 4/5 share $EAB7 and $CE84 consumes forward quartets. No distinct role proved for 27679, 174871 or 183950. Zero proposals or accepted changes. No ready IDs. Incomplete.

## Coordinator rejection review · pass-002

Accepted [R2](redirect/r2/handoff.md) as terminal incomplete for classification. Reproduced compare.py against input/game.nes and compared its entire output to results.txt. Inspected assembly at the stack pairs, scene sound tail, task state and carry exits, freeze and draw paths and the frame reader. At 27679 a numerical return predecessor can even be an operand as in the fixed trampoline. Its use establishes no instruction or spacer role. At 174871 tasks 4 and 5 share the same start, BCC returns earlier and the increment reaches the first RTS. The second lacks the independent target of the other double returns. At 183950 the matching draw tail can directly precede a one-part frame and the four-part reader starts six bytes later. Extending the adjacent frame backward fails quartet alignment. No broader rejection follows. An isolated return, NOP or unrelated one-byte data separator fits these boundaries without deciding among them. No credible discriminating test remains on present evidence. No ready leads. No toolkit issues found.

## Round 2 · final editorial acceptance in progress

Input pass-002 and reviewed commentary. Preserve all three holds.

## Terminal handoff · round 2 · classification incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

The percentage rounds up. Verified unique coverage from 1834 evidence-bearing annotations, 62831 code and 199326 other classified bytes. Unknown physical offsets 27679, 174871 and 183950. [Pass-002](pass-002-verification.json) is final. Current map, state and frozen inputs match. Configured binary map validation passed. [R2 decision](redirect/r2/handoff.md) stands after [stage parity correction](investigation.md). No remaining ready [leads](leads.json). All eight rounds represented across [routes](scenarios.json) including assisted encounters and victory. A separate full credits sequence remains unconfirmed.

[Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed on all 1837 regions and 2549 units. [Verification](../commentary/verification.json) byte-identical. Verified current [reading copy](../commentary/reading-after.asm) contains source e330c817a9eedf9565fd646e51ea1c8bf98a5565db0c66299736a232426d0e47. [Limits](../commentary/uncertainties.md) remain. No toolkit issues found in [report](toolkit-issues.md). [Archive options](../archive-options.json) account for all 19 Markdown paths, retaining six additional records and excluding only three superseded instruction copies beyond standard rules. No archive or cleanup executed. 23 GiB free.

## Round 3 · pass-003 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This count includes the user's three manual exceptions. Evidence independently supports 262157 bytes (62831 code including 7981 Observed, 199326 non-code including the header). The other 3 bytes are generic Data with Manual provenance, zero confidence and unknown meaning. The code versus data distinction remains unresolved for those bytes.

Before edits the saved state and current map matched pass-002. The physical complement including the header was exactly [[27679,1],[174871,1],[183950,1]] in decimal offset and length. The user waived structural proof only for those ranges. [R2 review](redirect/r2/handoff.md) still applies.

Physical half-open range | PRG bank | CPU alias | Ambiguity retained
---|---:|---|---
[27679,27680) | 3 | $EC0F | Possible NOP after the sound tail or isolated data. A stacked return predecessor need not be an instruction.
[174871,174872) | 21 | $EB07 | Possible second RTS or isolated data. Both tasks select the same earlier entry.
[183950,183951) | 22 | $CE7E | Possible RTS after the drawing jump or isolated data. The later frame reader gives no backward extent.

All 32 physical 8 KiB banks each have 8192 classified and 0 unknown. Banks 3, 21 and 22 each include one manual byte. The header has 16 classified and 0 unknown. All 1834 prior annotations survived unchanged. Only IDs 1835–1837 were added via map.annotate. No new execution or reachability claims. Five R1 [leads](leads.json) remain verified, none ready.

Validation passed before and after annotation. State, current export and [pass-003 map](../maps/pass-003.json) match SHA256 0916b1d5b520fd6e4057e8db7dfaaeaa9bde52509a0f6ec1a9a20970fdf23f88. [Verification](pass-003-verification.json) confirmed a byte-identical rebuild and unchanged ROM hash. Hand off [pass-003 source](../generated/pass-003/game.asm) for commentary and editorial review. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

## Round 3 · commentary in progress

Input pass-003. No lead IDs exchanged. Coordinator verified the state, export, checkpoint and preserved annotations against pass-002. See the [bank breakdown](investigation.md#pass-003-physical-coverage). Reconcile the three new manual regions against prior commentary.

[Commentary handoff](../commentary/progress.md) verified on pass-003. Checked the complete scaffold including evidence and views against current state. Only three review entries changed. All 1837 regions and 2549 units reviewed, no deferred ranges. [Rebuild](../commentary/verification.json) byte-identical, reading copy matched, no leads.

## Round 3 · redirect in progress

Pass-003 unchanged. Carry forward R2 rejection review and the manual exception. No ready lead IDs.

## Round 3 · redirect closure

[Pass-003 review](redirect/r3/handoff.md) verified 262160 / 262160 bytes mapped once, including the three user-authorized Manual Data exceptions at 27679, 174871 and 183950. Evidence supports 262157 bytes. The R2 reasoning with the stage correction still leaves those three roles unresolved. No further proposals or map changes. [Ledger](leads.json) has five verified leads and none ready. Hand off for final editorial acceptance.

## Round 3 · final editorial acceptance in progress

Input pass-003. Reproduced the archived R2 comparison output from pass-002 and checked the stacked return, task table, stage rows and draw boundary against the source and ROM. The [R3 closure](redirect/r3/handoff.md) preserves those limits. No lead changes.

## Terminal handoff · round 3 · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Map coverage is complete under the user-authorized exception. Independent structural evidence covers 262157 bytes. Manual Data accounts for [[27679,1],[174871,1],[183950,1]] only. Each byte retains zero confidence and unknown meaning. See [conclusions and bank counts](investigation.md#pass-003-physical-coverage), [redirect closure](redirect/r3/handoff.md) and [leads](leads.json). No new lead IDs consumed or produced. The existing [scenarios](scenarios.json) cover eight rounds and assisted victory. Separate credits remain unconfirmed.

The configured binary validated both the saved state and portable map. [Checkpoint](pass-003-verification.json) and [commented build](../commentary/verification.json) both rebuilt byte-identically. [Final editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed across 1837 regions and 2549 units. [Reading copy](../commentary/reading-after.asm) matches source SHA256 15ad1a79ffebb2805b59de8acdfde7361619f2f752c297335c3c04df237bf2b7. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

[Archive options](../archive-options.json) preserve the exception and verified [game profile](gameplay.md). All 26 Markdown paths accounted for under scripts/archive.py, including ten additional records selected and six superseded instruction copies omitted. No archive, cleanup or publication performed.
