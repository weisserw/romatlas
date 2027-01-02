# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly underway

Input is the initialized workspace, no previous checkpoint or leads. Baseline pending.

## Pass 1 · verified, incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

| Physical unit | Code | Data including image/header | Classified | Unknown |
|---|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 |
| PRG0 | 3876 | 4316 | 8192 | 0 |
| PRG1 | 1839 | 6353 | 8192 | 0 |
| PRG2 | 2078 | 6113 | 8191 | 1 |
| PRG3 | 4164 | 4028 | 8192 | 0 |
| CHR0 | 0 | 8192 | 8192 | 0 |
| CHR1 | 0 | 8192 | 8192 | 0 |
| CHR2 | 0 | 8192 | 8192 | 0 |
| CHR3 | 0 | 8192 | 8192 | 0 |
| Total | 11957 | 53594 | 65551 | 1 |

112 Static annotations with evidence and initial comments, pending editorial review. [Investigation](investigation.md) explains vector, scheduler, dispatch and data evidence, the empty lead queue and residual PRG2 file $5E03 CPU $DDF3. Redirect should inspect whether this isolated RTS has an independent contract. Rounded percentage does not establish completion.

[Scenarios](scenarios.json) give signed trace windows, inputs, RAM edits and new PC counts. 2443 distinct natural opcode starts including attract, menu, flight, pause/resume and two-player opening. 2762 with artificial transitions through all stages, loop and Game Over. Detail capacity zero intentionally discards detail, no aggregate drops. Preliminary 90-frame trace hit a 3000 ms timeout at frame 13 and was discarded. Recorded steps completed. Snapshots local to session, replay via pass1.py begin and go. [Gameplay](gameplay.md). [Toolkit report](toolkit-issues.md) has one confirmed input schema issue, workaround available, no blocker. Toolkit checkout 33274af7.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. map.validate, save and export succeeded. [Checkpoint map](../maps/pass-001.json) SHA-256 76a60637b39320b61e6e4f1d0325f590d7a98975a1774f550acd7548a20baabd. [Source](../generated/pass-001/game.asm) rebuild SHA-256 8daa50b1b717e5bee196c28f5f4c91962c5823c0239de3f32a1c92ec63090b5f.

## Round 1 · commentary underway

Input pass-001 verified, 65551 classified. One byte pending redirect. No change to map authorized in commentary.

## Round 1 · commentary handoff

[Commentary progress and representative paths](../commentary/progress.md) cover all current classified source and the unknown boundary. 113 regions and 310 units reviewed. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No classification change. [Redirect question](../commentary/uncertainties.md) remains file $5E03 CPU $DDF3 in PRG2. [Toolkit report](toolkit-issues.md) unchanged, one confirmed input schema issue with workaround. Editorial acceptance pending.

## Round 1 · redirect underway

Coordinator accepted pass-001 commentary for redirect. Reading copy lines 4664–4778 explain spawn cursor, page bias, retry and exclusion. Lines 5113–5240 trace geometry, signed clipping and OAM acceptance. Lines 5590–5686 separate command dispatch from arbitration. Checked longer stretches in ResolveMapPage and menu drawing and screened for address names. Verified source hash matches commentary/verification.json. No leads consumed or produced by commentary. Investigate the isolated audio byte and check the score annotation correction.

## Round 1 · redirect handoff

[Attempt r1-audio](redirect/r1-audio/handoff.md) on pass-001 combined encoded returns, stack ownership, indirect domains and boundary comparisons. [Ledger](redirect/r1-audio/check.txt) leaves only file [$5E03,$5E04), CPU $DDF3 PRG2. [Leads](leads.json) retain blocked audio-return and ready score-data to correct 111 bytes of existing Data, including conditional type $47 behavior. No new classification proposed or accepted. 65,551 / 65,552 unchanged. No new runtime or state changes. [Toolkit report](toolkit-issues.md) retains one confirmed controller schema bug with workaround, no blockers.

## Round 2 · disassembly underway

Input pass-001 and r1-audio handoff, ready score-data. Prior progression reusable.

## Pass 2 · verified, incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

[Internal state](state.json) contains 113 Static regions with comments and evidence. Counts in code/data/unknown order include Text and Image as data. Header 0/16/0, PRG0 3876/4316/0, PRG1 1839/6353/0, PRG2 2078/6113/1, PRG3 4164/4028/0 and each CHR0–3 0/8192/0. Total 11957/53594/1. The rounded percentage leaves file $5E03 CPU $DDF3 unresolved.

[Investigation](investigation.md) verifies score-data from independent fixed-bank decode. Replaced Data 40 with TypeScoreDigits and TypeScoreIndices at $7F5C and $7F84 covering 111 already classified bytes. All other internal regions unchanged. [Leads](leads.json) has no ready entries. Audio-return remains blocked per [rejection review](redirect/r1-audio/handoff.md). [Prior progression](scenarios.json) covers the stage loop and Game Over with artificial transitions, 2443 natural and 2762 combined distinct starts. No new execution or edits to RAM. No further scenario identified to distinguish the singleton's role. Commentary should reconcile the new boundaries and explain type $47's conditional opcode read. [Toolkit report](toolkit-issues.md) retains NES-01 input workaround, no new issue.

map.validate, save and export succeeded. [Checkpoint map](../maps/pass-002.json) SHA-256 6068496a73a029243205ecb99d8fb17bd98f7bcb87c8d161236c669e1ffa2b8d. [Source](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) with ROM SHA-256 8daa50b1b717e5bee196c28f5f4c91962c5823c0239de3f32a1c92ec63090b5f.

## Round 2 · commentary underway

Input pass-002, score-data accepted, prior commentary reviewed on pass-001. Preserve prior tree before preparing.

## Round 2 · commentary handoff

[Prior tree](round-1/commentary/progress.md) preserved. [Review](../commentary/progress.md) complete for all 114 regions and 310 units on pass-002. Checked the split score tables, conditional type $47 opcode read and bonus-life scratch reuse. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No new lead or classification change. PRG2 file $5E03 remains unknown per [uncertainties](../commentary/uncertainties.md). [Toolkit report](toolkit-issues.md) retains one confirmed controller schema issue with workaround and no blocker. Final editorial acceptance pending.

## Round 2 · redirect underway

Coordinator checked updated reading copy AddScore and AwardTypeScore, including decimal carry, opcode-as-selector and conditional register clobber. Prior spawn, graphics and audio review carries across unchanged paths. Commentary gate met at pass-002. No new commentary leads.

## Redirect 2 · pass-002

[Handoff and rejection review](redirect/r2-boundary/handoff.md) and [refreshed ledger](redirect/r2-boundary/ledger.txt). Accepted score-data split unchanged. Traced the newly documented life-award Y change through all score callers without finding a dependent selector. Reused audio evidence. No ready leads or new bytes. Incomplete at 65,551/65,552, file $5E03 CPU $DDF3. Current-source commentary verified. Coordinator review pending.

## Coordinator terminal handoff · round 2 · ROM incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

[Pass-002](pass-002-verification.json) is final. The static inventory is 11,957 code and 53,594 non-code bytes. See the pass 2 bank counts and [scenarios](scenarios.json) for separate execution evidence. [Leads](leads.json) record score-data accepted and audio-return unresolved. No ready lead or interrupted investigation remains.

I compared the [first rejection review](redirect/r1-audio/handoff.md) and [current review](redirect/r2-boundary/handoff.md) with the fixed ROM bytes, decoded flow, stack setup, command words and ledger. The score correction changes no audio premise. The $DDF0 jump to $DCB7 bypasses file [$5E03,$5E04), PRG2 CPU $DDF3. The scan jumps to $DDF4. The masked selector has sixteen words and none selects $DDF3. NMI supplies a valid return frame, but it also fits the ordinary return after arbitration. Unlike a jump tail with an encoded continuation, the isolated $60 cannot discriminate a redundant RTS from residue. No adjacent data pattern supports generic data. Neither lack of observed entry nor a forced return settles this. Reopen on independent address formation, a distinctive return contract or storage convention. No justified further test found.

The [editorial audit](../commentary/editorial-audit.md) and [fresh verification](../commentary/audit.json) passed, including the explanation at the unknown. [Reading copy](../commentary/reading-after.asm) current. Configured store and portable map validation both returned ok. Current map, state, frozen inputs and checkpoint agree. [NES-01](toolkit-issues.md) remains one confirmed controller API issue with a workaround, no blocker. Archive options preserve both redirect plans and handoffs and the prior review conclusions. No archive or publication performed.

## Round 3 · pass-003 verified under the user exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The user authorized generic Data of unknown meaning without structural proof only for the exact residual [[24067,1]] (decimal offset and length). Independently checked the [pass-002 state copy](pass-002-state.json) against the checkpoint and recomputed the entire complement before annotation. File [$5E03,$5E04), fixed CNROM PRG2+$1DF3 CPU $DDF3 in [0,1,2,3], was the sole gap. map.annotate added #115, Manual, confidence 0.0, unlabeled. An RTS and residue remain plausible. This count includes one authorized exception and 65,551 evidence-backed bytes. [Investigation](investigation.md) preserves the distinction. All 113 prior Static regions unchanged, all 114 regions have comments and evidence.

Code/data/unknown counts include header 0/16/0, PRG0 3876/4316/0, PRG1 1839/6353/0, PRG2 2078/6114/0, PRG3 4164/4028/0 and each CHR0–3 0/8192/0. Total 11957/53595/0. [Leads](leads.json) unchanged, audio-return unresolved and score-data verified. [Prior scenarios](scenarios.json) retained with 2443 natural and 2762 combined distinct starts. No new gameplay or research. [Toolkit report](toolkit-issues.md) retains one confirmed controller API issue with workaround, no blocker.

map.validate, map.save and map.export succeeded. [State](state.json), [current export](../maps/current.json) and [validated checkpoint](../maps/pass-003.json) SHA-256 2f4ae178e57a2fd7225f4be5d57d61c1238ba87007cd8b27dbbab70649cea317. [Generated source](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json) against unchanged input SHA-256 8daa50b1b717e5bee196c28f5f4c91962c5823c0239de3f32a1c92ec63090b5f. Current-source commentary and editorial review pending.

## Round 3 · commentary handoff

Preserved [round 2](round-2/commentary/progress.md) intact. [Current-source review](../commentary/progress.md) complete across 114 regions and 310 units. Reconciled #115 under the one-byte user exception. [Audio ambiguity](../commentary/uncertainties.md) remains. Clarified dispatch, terrain wrapping and shared credit tiles. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No leads changed or ranges deferred. [NES-01](toolkit-issues.md) retains its workaround. Coordinator editorial acceptance pending.

## Round 3 · redirect closure

[Ledger](redirect/r3-closure/ledger.txt) confirms pass-003 covers 65,552/65,552 bytes with an empty complement. Only #115 changed coverage under the user's one-byte Manual Data exception. [Handoff](redirect/r3-closure/handoff.md) retains the unresolved RTS versus residue question and round 2 review. No new proposals, ready leads or research. Coordinator editorial acceptance pending.

## Coordinator terminal handoff · round 3 · pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Coverage includes 65,551 structurally supported bytes and the user-authorized Manual Data exception [[24067,1]] only. The $60 at CPU $DDF3 could be an RTS or residue. I checked the adjacent jumps and all sixteen command words against the original ROM. The [previous review](redirect/r2-boundary/handoff.md) still applies. [Redirect closure](redirect/r3-closure/handoff.md) found no additional proposal. No ready leads, new execution evidence or outstanding workflow blockers.

The [checkpoint](pass-003-verification.json) and [commented assembly](../commentary/source/game.asm) both rebuilt byte-identically. Internal and portable validation passed. The [strict audit](../commentary/audit.json) verified 114 regions and 310 units. I matched all inventory ranges and unit labels to the current map and source and checked the [reading copy](../commentary/reading-after.asm) as recorded in the [editorial review](../commentary/editorial-audit.md). No deferred editorial work. [NES-01](toolkit-issues.md) remains nonblocking with the full buttons array workaround.

[Archive options](../archive-options.json) preserve the exception, published game profile, redirect records and historical commentary conclusions. Only superseded copies of commentary instructions were marked for omission. No archive, cleanup or publication performed.
