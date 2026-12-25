# Disassembly progress

Terminal incomplete at pass-002b. See the [final handoff](#terminal-handoff) below.

Initial status — Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Input initialized workspace, SHA-256 as in workspace.json confirmed. No prior checkpoint or incoming leads. Baseline pending. Coordinator delegates prompts/disassembly.txt.

## Round 1 disassembly — incomplete

ROM classification: 94.44% (247592 / 262160 bytes classified; 14568 bytes unknown).

11537 code and 236055 data including image and text. 614 regions with evidence, 29 labels. Editorial review pending. Accepted sampled execution 3896 distinct ROM opcode starts (8142 instruction bytes), including 3690 natural starts and 206 additional artificial starts. See [routes](scenarios.json) and [research](gameplay.md). No incoming leads.

Physical 8 KiB bank counts, code/data/unknown. Header 0/16/0. CHR 00–0F each 0/8192/0.

- PRG 00 0/8192/0
- PRG 01 0/8192/0
- PRG 02 0/8192/0
- PRG 03 0/8192/0
- PRG 04 2604/4512/1076
- PRG 05 2719/3788/1685
- PRG 06 0/8192/0
- PRG 07 0/8192/0
- PRG 08 0/8192/0
- PRG 09 0/8192/0
- PRG 0A 0/8192/0
- PRG 0B 1418/6499/275
- PRG 0C 0/8192/0
- PRG 0D 0/8192/0
- PRG 0E 4276/50/3866
- PRG 0F 520/6/7666

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical. map.validate OK, [internal](state.json), [export](../maps/current.json), [frozen map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm). [Toolkit issues](toolkit-issues.md) one input schema documentation mismatch, workaround available, no blocker.

Evidence in r1map.log and r1edges.json. Vector roots inspected via disc1.py, 800 instruction budget each with reset slot view, bank 14 conditional on interrupt-time mapping. Vector targets save registers or initialize PPU. Physical contextual instruction roots from traces/*.json cross-checked against effective slots. r1class.py extends by same-slot and supported fixed-bank direct branches, jumps, calls and sequential flow, stopping at indirect jumps, returns, calls for fallthrough and mapper writes. No collisions or unofficial encodings in accepted set. Static paths do not prove entry. r1review.py and r1check.py checked official decode continuity against recurring row/event formats and alignment spans. Longest decodes in data banks are patterned repetitions or fragmented runs. Bank roles in state evidence, including $CED2 stage fields and $C74E scene arrays. Data slices do not assert original object boundaries. No observed code conflicts. Recheck any later contradicting control flow.

Investigate remaining mixed banks 04/05/0B/0E/0F. Recover call-return contracts after mapper writes, indirect IRQ table at physical $1D2AC, stage restart dispatcher $CD4B and object dispatch in bank 15. Check $91A0 routines in slot $8000 bank 4 and audio command dispatch near physical $16687. These need independent entry/inline-data checks beyond direct traversal. Stage experiments reached $2F boss and forced post-clear cinema, no natural completion claim. Review script selector $CB and control flow through bank 5 $A000 for credits. Preserve earlier records. 

## Round 1 — commentary active
Input pass-001, no lead IDs produced by disassembly. Open questions above.

## Round 1 — commentary complete for pass-001

ROM classification: 94.44% (247592 / 262160 bytes classified; 14568 bytes unknown).

Input verified pass-001. Output [commentary](../commentary/progress.md), [inventory](../commentary/review.json), [reading copy](../commentary/reading-after.asm), [fresh byte-identical rebuild](pass-001-commentary-verification.json). All 614 classified ranges covered, all 105 unknown ranges annotated, no pending classified readability gaps. Final editorial audit deferred. No incoming or issued lead IDs. [Redirect questions](../commentary/uncertainties.md) cover bank 4 calls and removal, bank 11 command/return contracts, bank 5 scene operands, IRQ words and object dispatch. Original mapping and classification unchanged.

## Round 1 — redirect active
Input pass-001 with verified commentary. No incoming IDs. Start from commentary/uncertainties.md and disassembly findings.

## Round 1 redirect complete, pass-001

ROM classification: 94.44% (247592 / 262160 bytes classified; 14568 bytes unknown).

No map changes. [Combined ready proposals](leads.json) R1-actor, R1-system, R1-audio, R1-scene. [Compact handoff and confidence limits](redirect/r1a/notes.md), [exact ledger](redirect/r1a/ledger.json) 105 gaps split into 107 bank-local records. Compare proposed edges and indexed operands with pass-001 independently. Check $D612-$D617 reset fragment, $DDA2 and $F8E9 trailing return candidates separately. No other contradicted data, missing graph or productive independent avenue identified. New artificial acts and credits shortcut [recorded](scenarios.json), no normal ending claim. No new toolkit issues, NES-001 workaround effective. Disk 22 GiB free, scratch 4 KiB. Next disassembly review all four leads as one batch.

## Round 2 — disassembly active
Input pass-001. Review R1-actor, R1-system, R1-scene and R1-audio from r1a.

## Round 2 disassembly — pass-002b, incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Rounded only. One unknown physical interval [$1DDB2,$1DDB3), PRG 14 CPU $DDA2. 22820 code, 239339 other classified. All 789 regions have evidence, 78 labels. Full current-source commentary and editorial review pending. Physical counts from [state](state.json) by byte, splitting the sound pointer words at the bank seam for accounting.

| Bank | Code | Data including text/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|16|0|
| PRG 00–03, 06–0A, 0C–0D each |0|8192|8192|0|
| PRG 04 |3355|4837|8192|0|
| PRG 05 |4404|3788|8192|0|
| PRG 0B |1593|6599|8192|0|
| PRG 0E |7489|702|8191|1|
| PRG 0F |5979|2213|8192|0|
| CHR 00–0F each |0|8192|8192|0|

[Independent checks and annotation](r2.py) against frozen pass-001, [redirect analysis](redirect/r1a/notes.md), [all intervals](redirect/r1a/ledger.json), [operands](redirect/r1a/data.json) and [edges](redirect/r1a/edges.json). Rechecked direct successors, handler entry alignment, separate dispatch consumers, known mapper changes, skips and stack exits. Accepted 4967 proposed instruction starts, 11283 code bytes and 3284 data bytes. Reused [routes](scenarios.json) including street action, combat, wall and pause, stage edits through all acts, boss, ending and artificial credits. Union of contextual captures has 4284 distinct opcode starts covering 8924 instruction bytes, 3690 natural starts and 594 additional artificial. 267 starts in newly classified code observed in artificial routes. No natural completion claim. No further progression shortcut would resolve this isolated structural ambiguity.

[Lead results](leads.json), verified except isolated byte below. No reason to repeat these tests absent contradictory evidence.

- R1-actor +8742. $C614 signed selector and paired loads, last selector $C3 at $F334, 196 words targeting 186 distinct handlers. $9807 dispatch through 13 words before $983B without assuming every nibble valid. $9276 reload mirrors $9293. Six indexed arrays at $F58D defeat an apparent RTS. $F8E9 accepted static only because the longer $F235 and $F8DF sequences match through both state endings and next state setup except animation ID. $F214 branches to the analogous RTS. No transfer inferred at $F8E9. Packet-like and DMC tail kept generic where exact sample boundaries unresolved.
- R1-system +3865. $C16F/$CD4B paired indexed loads, IRQ $D277 and four direction bits $D803. $CF17 negative constant and $D0FD four nonzero values exclude inline fields. $DC34 coherent controller loop with bank 4, no established caller. $DFFB covers all 31 aligned 16-byte titles, matching $DCCE copy and encoded text. $D613 BNE aligns to NMI restore after controller handling or vectors to reset via $FFFC with Z set. Static conditional fragment only. $D612 isolated $30 classified generic residue because BMI would overlap BNE and target an operand inside STA $8001. No original edit assumed.
- R1-audio +275. $D5BD selects MMC3 register 6 then maps 11 and partner $26 before $8000. Phase tables and 32 command words fit paired reads and voice paths. $85FF discards the $8389 return before returning outward.
- R1-scene +1685. $C82D maps 5, $B10B changes the other slot. $A10C retrieves selector for bank and script/caption words, $A449 counts down or reads delay. Saved credit fetches confirm selected paths only.

R1-system exception, blocked. $DD8B sets occupancy then calls $9E16 and jumps to $9E24 which already returns at $9E60. Callers $DE88 and $DEBC have normal continuations. $DDA3 is exactly anchored by $DC8E/$DC99 indexing both nibbles through $DDB2. $DDA2 fits neither that array nor a required fallthrough. No direct incoming edge, little-endian $DDA2 or $DDA1 word in PRG. JMP then RTS recurs, but many have incoming branches and $F58D is indexed data. Unlike $F8E9 no matching longer sequence with a return gate found. The repeated $9E16/$9E24 pair at $C901, $D061, $D12A and $E2F0 continues elsewhere. A trailing return remains plausible alongside an isolated residual byte. Reassess with independent evidence about local epilogue layout, alternate stack entry or data use. Forced PC would only demonstrate opcode semantics.

map.validate OK. [Current export](../maps/current.json), [frozen pass-002b](../maps/pass-002b.json), [generated source](../generated/pass-002b/game.asm), [verification](pass-002b-verification.json) byte-identical SHA-256 289cc703bdd1b26c4bb2d28e50f3e526427e90fea16344230942cf2595eaf9a6. Intermediate pass-002 retained, superseded solely to correct shell interpolation in title evidence. [Toolkit issues](toolkit-issues.md) NES-001 confirmed documentation mismatch, workaround available, no new findings or blockers. 22 GiB free, scratch 4 KiB. Continue commentary from pass-002b.

## Round 2 — commentary active
Input pass-002b. Preserve round 1 commentary. One unresolved byte at $DDA2.

## Round 2 — commentary complete for pass-002b

[Handoff](../commentary/progress.md) covers 790 entries and 662 named units. All classified source reviewed, no deferred ranges. [Fresh verification](pass-002b-commentary-verification.json) byte-identical and reading copy refreshed. [Open question](../commentary/uncertainties.md) at physical $1DDB2 remains unchanged. Whole-ROM classification is incomplete. Final editorial acceptance remains pending.

## Round 2 — redirect active
Input pass-002b and verified commentary, R1-system partial. Reassess physical $1DDB2.

## Round 2 redirect r2a complete for pass-002b

[Review and ledger](redirect/r2a/review.md), [lead history](leads.json). Broader tail placement comparison and pre-clamp indexed read did not distinguish a spare return from residue. No ready leads. Zero proposed or accepted bytes. Sole residual file $1DDB2, CPU $DDA2, fixed 14. Incomplete pending coordinator review. Commentary verification unchanged.

## Round 2 — coordinator rejection review accepted, final editorial acceptance active

Inspected [r2a review](redirect/r2a/review.md), [test and comparisons](redirect/r2a/test.log), test.py and r2.py successor checks against DrawSoundActors, RenderObjects, both callers, BuildSoundPanel, menu wrap and QueueHexChoice. The tail JMP preserves the original caller return and both animation paths join before it. The $4B selector reads $DDA2 but CPX replaces flags and the default title replaces A just as for intervening instruction bytes. Neither this read nor the two bounded digit accesses gives $60 a data role. The $DA0F analogue has a gate. $F8E9 has longer matching state transitions, $FB61 has indexed entries, and $F58D has positive array evidence. Absence of a caller alone would not veto a static return, but the remaining single opcode fits residue equally well without independent layout support. Unlike $D612 it does not collide with adjacent instructions. No discriminating continuation identified. Accept terminal incomplete structural assessment for pass-002b. Correct the separate $FB61 caller note at final editorial acceptance.

## Terminal handoff

Round 2 ends after redirect r2a and final editorial acceptance. **ROM classification incomplete.**

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 byte unknown).

The percentage rounds up. 22,820 code bytes and 239,339 other classified bytes. PRG 14 at CPU $DDA2, physical $1DDB2, remains ambiguous. The [review](redirect/r2a/review.md) and coordinator check above resolve the stopping decision. [Lead history](leads.json) retains the R1-system exception. No ready leads or pending experiments. Reopen on evidence of another consumer, return contract or discriminating layout. [Scenarios](scenarios.json) include assisted later stages, final boss, cinematic and credits opening. No natural completion claim.

[Pass-002b](../maps/pass-002b.json) matches the current map and frozen commentary baseline. Store and map validation passed using the configured binary. [Checkpoint verification](pass-002b-verification.json) and [final editorial audit](../commentary/audit.json) both matched the original ROM. Verified the final [source](../commentary/source/game.asm) hash and [reading copy](../commentary/reading-after.asm) against the audited version. [Editorial findings](../commentary/editorial-audit.md) cover 790 reviewed regions and 1,109 slices across 673 names, no pending items. See [uncertainties](../commentary/uncertainties.md) for semantic limits. [Toolkit report](toolkit-issues.md) has one confirmed input documentation mismatch with workaround, no blockers.

[Archive options](../archive-options.json) select the redirect plans, findings, review, round 2 notes and historical commentary handoffs. Only redundant round 1 instruction copies are explicitly omitted. The game metadata follows [gameplay research](gameplay.md). No archive or publication performed. Free disk 22 GiB, scratch 4 KiB.

## Round 3 disassembly — pass-003 complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The map includes 22,820 code bytes, 239,339 other evidence-backed bytes and one manual exception. Structural evidence covers 262,159 bytes. One byte remains ambiguous.

The [state](state.json) and [current map](../maps/current.json) independently had the exact physical complement `[[122290,1]]` and matched [pass-002b](../maps/pass-002b.json). The user authorized generic Data only for file [$1DDB2,$1DDB3), PRG 14 CPU $DDA2. Applied map.annotate ID 790, Manual, confidence 0, unknown meaning. The $60 could be a trailing RTS or residue. The tail jump needs no return here and the speculative read discards the value. [R1-system and r2a](redirect/r2a/review.md) remain unresolved on structure. No new leads, experiments or reachability claims. Prior execution coverage remains 4,284 sampled opcode starts spanning 8,924 bytes.

Header 16/0 and each 8 KiB PRG and CHR bank 00–0F 8192/0 classified/unknown. PRG 0E alone includes the exception (7,489 code, 702 other supported, 1 manual). All 789 old regions unchanged. State, export and [frozen map](../maps/pass-003.json) match. Validation passed and the [checkpoint](pass-003-verification.json) rebuilt byte-identically. [Toolkit report](toolkit-issues.md) unchanged, NES-001 nonblocking. Hand off [pass-003 source](../generated/pass-003/game.asm) for commentary. Previous editorial acceptance covers pass-002b.

## Round 3 commentary and final editorial acceptance for pass-003

[Handoff](../commentary/progress.md) and [editorial review](../commentary/editorial-audit.md) complete. Preserved [round 2](round-2/commentary/) and checked all 790 entries, 1,109 slices and 673 names. Corrected 274 source references. No deferred ranges. [Verification](pass-003-commentary-verification.json) and [audit](../commentary/audit.json) passed byte-identically. The refreshed reading copy matches the audited source. Only the [boundary note](../commentary/source/game.asm#L12592) changed in assembly. Physical $1DDB2 is Manual Data under the user exception and remains structurally unresolved.

## Round 3 redirect closure and handoff for pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[State](state.json), [current map](../maps/current.json) and [pass-003](../maps/pass-003.json) match. All 790 regions in physical order tile [0,262160) without gaps or overlaps. Exact unknown complement `[]`. Redirect proposed 0 bytes and accepted 0 bytes. Disassembly already applied the sole user exception at [122290,122291), fixed PRG 14 CPU $DDA2, Manual Data ID 790, confidence 0, unknown meaning. Structural support remains 262,159 bytes.

The accepted [r2a review](redirect/r2a/review.md) and [selector test](redirect/r2a/test.log) still apply. The preceding tail JMP needs no further return, the following array starts independently at $DDA3 and selector $4B discards the read. A spare RTS and residue remain plausible. [Lead history](leads.json) and [scenario evidence](scenarios.json) unchanged. No new attempts or reachability claims. No ready leads or pending experiments. Return to coordinator after verified editorial acceptance under the exception. Disk 22 GiB free, scratch 4 KiB.

## Terminal handoff for pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Full map coverage includes one user-authorized Manual Data exception at physical [122290,122291). Structural evidence supports 262,159 bytes. The [retained conclusions](investigation.md) preserve the uncertainty. The round 2 bank table still applies with PRG 0E now at 7,489 code, 703 data including one manual byte, 8,192 classified and zero unknown. All 790 regions have evidence or an explicit exception record.

The configured binary validated the [state](state.json) and [map](../maps/current.json). Both match [pass-003](../maps/pass-003.json) and the frozen commentary inputs. The [checkpoint](pass-003-verification.json) and [audited source](../commentary/source/game.asm) rebuilt byte-identically. Verified the [audit](../commentary/audit.json) source digest, [reading copy](../commentary/reading-after.asm) and complete editorial status. [Archive options](../archive-options.json) account for all 26 Markdown files, selecting ten additional documents and omitting six redundant historical instruction copies. The NES profile passed validation. No archive or publication performed. [NES-001](toolkit-issues.md) remains a confirmed nonblocking documentation mismatch. Disk free 22 GiB, scratch 4 KiB.
