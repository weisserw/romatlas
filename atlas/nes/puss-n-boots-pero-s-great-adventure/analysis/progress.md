# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is initialized workspace without baseline or incoming leads. Output checkpoint and verification pending.

## Round 1 · disassembly pass-001 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

27,755 code and 103,331 non-code bytes across 933 evidence-bearing annotations. Unreviewed editorial quality. Sampled execution separately covers 3568 distinct physical opcode starts (7,287 bytes including operands, natural and patched combined). [Scenarios](scenarios.json) retain gains in lexical trace order, full inputs, snapshot recipes and results. [Trace helper](d1/api.py) uses zero retained detail, so dropped detail is expected. Aggregate drops zero and frame budgets completed. Natural title → map → horseback. Patched map stage selections reached submarine, aircraft, balloon, London, castle, boss fights and staff credits. No incoming leads. [Gameplay notes](gameplay.md). [Toolkit report](toolkit-issues.md) records NES-001, one suspected input documentation/API issue with working workaround.

[Baseline](baseline-verification.json) verified once. [Internal map](state.json) validated, [export](../maps/current.json) and [checkpoint](../maps/pass-001.json) rebuilt [byte identically](pass-001-verification.json), map SHA-256 19bb272ffc8ed648331396de71564bb9b57ad0cbf90e56a6f6edba761dd94c1b, ROM ccf653ae372207fdbf2b8fa95a442c164686adce82a8e49aecdd4cb51ad158d8. [Source](../generated/pass-001/game.asm).

8 KiB bank | code | data | classified | unknown
---|---:|---:|---:|---:
header | 0 | 16 | 16 | 0
0 | 0 | 8192 | 8192 | 0
1 | 0 | 8192 | 8192 | 0
2 | 0 | 8192 | 8192 | 0
3 | 0 | 8192 | 8192 | 0
4 | 0 | 8192 | 8192 | 0
5 | 0 | 8192 | 8192 | 0
6 | 0 | 8192 | 8192 | 0
7 | 0 | 8192 | 8192 | 0
8 | 1109 | 7083 | 8192 | 0
9 | 0 | 8192 | 8192 | 0
10 | 6267 | 1925 | 8192 | 0
11 | 0 | 8192 | 8192 | 0
12 | 6925 | 1267 | 8192 | 0
13 | 550 | 7642 | 8192 | 0
14 | 6972 | 1219 | 8191 | 1
15 | 5932 | 2259 | 8191 | 1

[Static traversal](d1/cfg.py), [region construction](d1/map1.py), [candidate and reference review](d1/map.log). Residuals physical 0x1C401 ($C3F1 RTS after unconditional tail jump) and 0x1FE20 ($FE10 zero after BCC in record parser). Redirect should test independent return-stub structure or adjacent helper variants for the first, and parser format versus intentional trap for the second. Neither isolated opcode nor vector alone settles the role. See [ledger](investigation.md).

## Round 1 · commentary active

Input pass-001 verified, no lead IDs consumed or produced. See [handoff](investigation.md).

## Round 1 · commentary handoff

Pass-001 classification unchanged. [Commentary](../commentary/progress.md) covers all 933 classified regions and both unknown notes. [Verification](../commentary/verification.json) byte-identical, reading refreshed. [Redirect questions](../commentary/uncertainties.md) concern physical 0x1C401 and 0x1FE20, especially the parallel player pose reader. No lead IDs changed, no new scenarios or toolkit issues. Final editorial audit pending.

## Round 1 · redirect active

Input pass-001, 935 reviewed regions including two unknown notes, 1246 reviewed units. No incoming lead IDs.

## Round 1 · redirect r1 handoff

[Pass-001](../maps/pass-001.json) unchanged, 27,755 code / 103,331 non-code / 2 unknown, counts and [verification](pass-001-verification.json) above. [Findings](redirect/r1/handoff.md) and [leads](leads.json) add R1-box-guard ready (0x1FE20, one Static BRK proposal from parallel readers, guard and directory bounds) and R1-frame-return blocked (0x1C401, no independent alternate return after comparison with sibling tails). Zero accepted changes, no new execution or toolkit issues. [NES-001](toolkit-issues.md) suspected input issue still bypassed. Disassembly review next.

## Round 2 · disassembly active

Input pass-001, R1-box-guard independent review. R1-frame-return deferred per r1 evidence.

## Round 2 · disassembly pass-002 · incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

27,756 code and 103,331 non-code bytes, 934 annotated regions. [Independent review](d2/handoff.md) verified R1-box-guard as Static BRK at 0x1FE20. R1-frame-return remains blocked at 0x1C401. [Leads](leads.json). All prior regions preserved. Reused [scenarios](scenarios.json), sampled execution unchanged at 3,568 starts and 7,287 instruction bytes. [NES-001](toolkit-issues.md) one suspected input issue, workaround available, no blockers. Commentary refresh pending.

[State](state.json) and [export](../maps/current.json) validated. [Checkpoint](../maps/pass-002.json) SHA-256 80f09cd5157f98f7a5af7465a86ac35da5c899b2cdaa39bba79cc4bb58066ab8. [Source](../generated/pass-002/game.asm) [byte-identical](pass-002-verification.json).

8 KiB bank | code | data | classified | unknown
---|---:|---:|---:|---:
header | 0 | 16 | 16 | 0
0 | 0 | 8192 | 8192 | 0
1 | 0 | 8192 | 8192 | 0
2 | 0 | 8192 | 8192 | 0
3 | 0 | 8192 | 8192 | 0
4 | 0 | 8192 | 8192 | 0
5 | 0 | 8192 | 8192 | 0
6 | 0 | 8192 | 8192 | 0
7 | 0 | 8192 | 8192 | 0
8 | 1109 | 7083 | 8192 | 0
9 | 0 | 8192 | 8192 | 0
10 | 6267 | 1925 | 8192 | 0
11 | 0 | 8192 | 8192 | 0
12 | 6925 | 1267 | 8192 | 0
13 | 550 | 7642 | 8192 | 0
14 | 6972 | 1219 | 8191 | 1
15 | 5933 | 2259 | 8192 | 0

## Round 2 · commentary active

Input pass-002 verified, R1-box-guard accepted, R1-frame-return unresolved. [Disassembly handoff](d2/handoff.md).

## Round 2 · commentary accepted and redirect active

[Handoff](../commentary/progress.md) for pass-002. Prior commentary preserved, 935 reviewed entries and 1246 units, refreshed reading and [verified](../commentary/verification.json) source ead248c7fad61c0ce4d7a4585669d0ddbd332f91b2bc23175c8e98c69f96bde6. No lead changes. Redirect input pass-002, R1-frame-return remaining.

## Round 2 · redirect r2 incomplete

[Pass-002 rejection review](redirect/r2/handoff.md). Compared all one-byte Static returns and new BRK against R1-frame-return. No independent return slot or affirmative data pattern at fixed $C3F1, 0x1C401, sole unknown. Empty proposal, no productive continuation identified. Coordinator review pending.

## Round 2 · coordinator rejection decision and final editorial acceptance in progress

Accepted [r2 reasoning](redirect/r2/handoff.md) for terminal incomplete. I reproduced [controls](redirect/r2/controls.txt), inspected [r1 pair and reference measurements](redirect/r1/results.txt) and checked WaitFrame, RunSoundBank, SelectObjects and the adjacent fade loop in source. The nine conditional fallthroughs and two branch targets locate their returns independently. Even the apparently similar JMP/60 pairs have other paths. The parser guard has a conditional boundary. The frame jump supplies neither fallthrough nor a separate slot contract. The return address goes to the sound tail and cannot localize a second RTS. The isolated byte has no discriminating data pattern either. This leaves both spacer and residual RTS plausible without requiring a live caller as a general rule. No actionable new test or ready lead remains. No change to pass-002. Final source acceptance pending.

## Round 2 · terminal handoff · ROM classification incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 byte unknown).

The percentage rounds up. Final checkpoint pass-002 has 27,756 code and 103,331 non-code bytes. The sole residual is physical [0x1C401,0x1C402) in fixed PRG bank 14 at $C3F1, byte $60. See [rejection review](redirect/r2/handoff.md) and coordinator decision above. [Lead history](leads.json) ends with R1-box-guard verified Static and R1-frame-return unresolved. No ready proposals. Reopen for independent evidence locating a return slot, transfer or data use. [Scenarios](scenarios.json) include patched progression through credits. Sampled execution remains 3,568 starts and 7,287 bytes. [NES-001](toolkit-issues.md) is one suspected input API issue, bypassed using full button arrays. No workflow blocker.

The configured store and map validators passed. [Checkpoint verification](pass-002-verification.json), [commentary verification](../commentary/verification.json) and [editorial audit](../commentary/audit.json) are byte-identical. [Final editorial changes](../commentary/editorial-audit.md) supersede the pre-audit source digest. [Assembly](../commentary/source/game.asm) SHA-256 47ef07233e10c99eaaca181427ed484587ccd97feca7649b96a76b68d9bd46f0. [Reading copy](../commentary/reading-after.asm) matches current source. All 935 entries and 1,246 unit intersections reviewed including the unknown. [Remaining semantic limits](../commentary/uncertainties.md). [Archive selection](../archive-options.json) retains both redirect reviews, plans, disassembly handoff and prior commentary findings in addition to automatic documents. Only duplicate prior instructions omitted. No archive, cleanup or publication performed by coordinator.

## Round 3 · disassembly pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This map count includes one user-authorized batch exception. Independent structural support remains 131087 bytes (27756 code and 103331 non-code). Before editing, the internal state matched pass-002 byte for byte. Its exact physical complement including header was [[115713,1]] (decimal offset and length), within the ten-byte limit. The final complement is empty.

Only [0x1C401,0x1C402), decimal [115713,115714), byte $60 at fixed PRG bank 14 CPU $C3F1 [null,null,14,15], received generic Data via map.annotate, ID 935, Manual provenance, confidence 0, unknown meaning. The user expressly waived structural proof for this residual. R1-frame-return remains blocked on the merits. WaitFrame jumps away and the prior review could distinguish neither a residual RTS nor a spacer. No execution, data use or reachability inferred. No gameplay, new research or lead changes. Prior observations remain 3568 starts and 7287 bytes.

State and export passed validation and match checkpoint pass-003, SHA-256 d8ccd30334ec56f2fce9df0019c8b552877d3fd1187a2470a3ec15df840240e5. Only region 935 and the next ID differ from pass-002. Rebuild verified byte-identical. NES-001 remains unchanged.

8 KiB bank | code | non-code including exception | classified | unknown
---|---:|---:|---:|---:
header | 0 | 16 | 16 | 0
0 | 0 | 8192 | 8192 | 0
1 | 0 | 8192 | 8192 | 0
2 | 0 | 8192 | 8192 | 0
3 | 0 | 8192 | 8192 | 0
4 | 0 | 8192 | 8192 | 0
5 | 0 | 8192 | 8192 | 0
6 | 0 | 8192 | 8192 | 0
7 | 0 | 8192 | 8192 | 0
8 | 1109 | 7083 | 8192 | 0
9 | 0 | 8192 | 8192 | 0
10 | 6267 | 1925 | 8192 | 0
11 | 0 | 8192 | 8192 | 0
12 | 6925 | 1267 | 8192 | 0
13 | 550 | 7642 | 8192 | 0
14 | 6972 | 1220 | 8192 | 0
15 | 5933 | 2259 | 8192 | 0

[Prior review](redirect/r2/handoff.md) · [Checkpoint](../maps/pass-003.json) · [Verification](pass-003-verification.json) · [Toolkit issues](toolkit-issues.md)
[Disassembly handoff](d3/handoff.md)

## Round 3 · commentary active

Input pass-003 verified. Carry forward pass-002 review and reconcile region 935. No new leads.

## Round 3 · commentary accepted and redirect closure active

[Pass-003 commentary](../commentary/progress.md) preserved [round two](round-2/commentary/progress.md). The only source changes explain the Manual exception and bypass. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed on 935 regions and 1,246 unit intersections. No lead changes. Redirect input pass-003, administrative closure only under the user's exception.

## Round 3 · redirect closed under the user exception

[Redirect r3](redirect/r3/handoff.md) verified pass-003 complement `[]` across 131088 bytes. Independent support covers 131087 bytes. The sole user-authorized Manual Data fallback `[[115713,1]]` has confidence 0. The r2 rejection stands and the RTS versus spacer question remains unresolved. Zero redirect proposals or acceptances. No lead changes.

## Round 3 · terminal coordinator handoff under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The map is complete under the exception. Structural support covers 131087 bytes, split between 27756 code and 103331 non-code. The sole remaining byte of uncertain structure is [115713,115714), mapped as Manual Data with zero confidence by explicit user authorization. [Disassembly](d3/handoff.md) and [redirect closure](redirect/r3/handoff.md) retain both interpretations. [Lead history](leads.json) remains unchanged. R1-frame-return has no new supporting evidence. No gameplay or reachability credit added. [NES-001](toolkit-issues.md) remains one suspected input API issue with a working workaround and no blocker.

[Pass-003 verification](pass-003-verification.json) passed. Current map, saved state, checkpoint and both frozen commentary copies match. The [strict audit](../commentary/audit.json) passed again after redirect with all 935 regions and 1246 unit intersections reviewed. Independent range checks confirmed complete coverage. [Source](../commentary/source/game.asm) SHA-256 703c6dbed626d1e314c3863a67b9ea1242cbc255ba8a1cc1d796a5689d9b4324 matches the [byte-identical verification](../commentary/verification.json). The [reading copy](../commentary/reading-after.asm) is current. See [editorial review](../commentary/editorial-audit.md) and [semantic limits](../commentary/uncertainties.md).

[Archive options](../archive-options.json) retain the fallback, game profile and phase conclusions. All 28 Markdown files under analysis and commentary are accounted for under the toolkit selection rules. Only duplicate prior instructions were selected for omission. No archive, cleanup, toolkit edits or publication.
