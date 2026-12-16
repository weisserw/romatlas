# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input is initialized state with no baseline or prior leads. Verification and output checkpoint pending.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 99.89% (261859 / 262160 bytes classified; 301 bytes unknown).

22925 code bytes and 238934 other classified bytes across 733 annotated regions. All have structural evidence. Observed instruction spans cover 9341 bytes at 4507 distinct physical opcode starts, 3115 seen without patches and 1392 additional starts seen only in accepted artificial scenarios. Classification exceeds sampled execution. No prior leads were queued. Editorial review remains separate.

| Physical bank | Code | Other classified | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 2428 | 5761 | 3 |
| PRG 01 | 0 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 0 |
| PRG 04 | 1302 | 6890 | 0 |
| PRG 05 | 2013 | 6179 | 0 |
| PRG 06 | 21 | 8171 | 0 |
| PRG 07 | 405 | 7493 | 294 |
| PRG 08 | 3 | 8189 | 0 |
| PRG 09 | 3549 | 4643 | 0 |
| PRG 10 | 190 | 8002 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 1595 | 6597 | 0 |
| PRG 13 | 409 | 7783 | 0 |
| PRG 14 | 5149 | 3042 | 1 |
| PRG 15 | 5861 | 2328 | 3 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

[Baseline](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) succeeded with byte-identical builds. Internal validation, save and export succeeded, with the same regions in [state](state.json) and [current map](../maps/current.json). [Checkpoint map](../maps/pass-001.json) and [assembly](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) records NES-001, an input protocol discrepancy with a working alternative.

[Scenarios](scenarios.json) list ordered segments by branch, endpoint contexts, unique gains in checklist order and evidence. [Gameplay notes](gameplay.md) identify the ROM. Natural play reached Act 1 and combat. Patched state transitions sampled stage 5-7, train, driving, maze, duels, scope and ending credits. These are representative visits, with no complete unassisted playthrough claimed.

Physical unknowns in hex, inclusive, are $00010–12, $0FE88–0FFAD, $1C8AD, $1E407, $1E5F0 and $1EF5F. Redirect should examine the alternate build fragment in bank 7, the first jump slot and single-byte boundaries. See [investigation](investigation.md) for constraints and [replay evidence](r1/route.jsonl) for state provenance.

Handoff to commentary: review [current assembly](../generated/pass-001/game.asm) across all mapped banks. [Investigation](investigation.md) includes exact residuals, RAM transition contracts, pairs, proof limits and links to the graph and map builder. No additional gameplay runs needed for the six residual intervals without new evidence. The first map pass does not claim commentary completion.

## Round 1 · commentary in progress

Input pass-001, verified. No leads consumed or produced in disassembly. Compact disassembly [handoff](r1/handoff.txt). Full current-source review pending.

## Round 1 · commentary complete for pass-001

ROM classification: 99.89% (261859 / 262160 bytes classified; 301 bytes unknown).

The [annotated source](../commentary/source/game.asm) covers all 733 classified regions, with local explanations of six unknown ranges and no deferred current-source review. The [inventory](../commentary/review.json) includes 1,230 unit records. Fresh [verification](../commentary/verification.json) was byte-identical and the [reading copy](../commentary/reading-after.asm) was refreshed. No map or state changes, lead IDs consumed or new formal leads. Final editorial acceptance remains pending. No new toolkit findings. NES-001 remains documented in [toolkit issues](toolkit-issues.md).

[Commentary handoff](r1/commentary-handoff.txt) and [questions for redirect](../commentary/uncertainties.md) include the fixed JMP to zero at physical $1C08B and a separate null phase word at $0B347 as comparisons for $00010–12.

Round 1 commentary finished on unchanged pass-001. [Handoff](r1/commentary-handoff.txt), [review](../commentary/review.json), [byte-identical verification](../commentary/verification.json) and refreshed reading copy cover 733 classified regions and six gaps. No lead IDs exchanged. Final audit pending.

## Round 1 · redirect in progress

Input pass-001 and round 1 commentary. Investigate six residual intervals, including the newly compared fixed null jump, and follow productive connected and independent avenues.

## Round 1 · redirect complete on pass-001

ROM classification unchanged at 261859 / 262160 (99.89%), 22925 code and 238934 other, with 301 unknown. No annotations. [R1-01 and R1-02](leads.json) propose 297 Static code bytes using the fixed null API and a bank-aware 138-instruction comparison. [Review](redirect/r01-tail/review.md) covers exact gaps, operand conflicts, stack and raster checks and four residual singletons. [Handoff](redirect/r01-tail/handoff.txt), [primary alignment](redirect/r01-tail/audit.txt), [scenarios](scenarios.json) and [menu results](redirect/r01-tail/supplement.txt). Artificial mode 5, 8 and 9 visits added 331 distinct starts inside mapped code. NES-001 remains a suspected input issue with working full-state buttons, no new findings or blockers in [toolkit issues](toolkit-issues.md). Next step is independent disassembly review.

## Round 2 · disassembly in progress

Input pass-001. Independently review R1-01 and R1-02 using the [round 1 redirect handoff](redirect/r01-tail/handoff.txt). Output and verification pending.

## Round 2 disassembly • pass-002 • incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

23222 code bytes and 238934 other classified bytes. All 742 regions have structural evidence. All pass-001 regions preserved, nine Static additions. [Internal state](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-002.json) agree. [RPC results](r2/check.txt) include validation, save and export. [Rebuild](pass-002-verification.json) of [generated source](../generated/pass-002/game.asm) was byte-identical. Full current-source review pending. [Toolkit report](toolkit-issues.md) retains NES-001 with its full-state input workaround. No new issue.

| Physical bank | Code | Other classified | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 2431 | 5761 | 0 |
| PRG 01 | 0 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 0 |
| PRG 04 | 1302 | 6890 | 0 |
| PRG 05 | 2013 | 6179 | 0 |
| PRG 06 | 21 | 8171 | 0 |
| PRG 07 | 699 | 7493 | 0 |
| PRG 08 | 3 | 8189 | 0 |
| PRG 09 | 3549 | 4643 | 0 |
| PRG 10 | 190 | 8002 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 1595 | 6597 | 0 |
| PRG 13 | 409 | 7783 | 0 |
| PRG 14 | 5149 | 3042 | 1 |
| PRG 15 | 5861 | 2328 | 3 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

[Independent check](r2/check.py) against pass-001 via the configured decoder, [results](r2/check.txt), [alignment](redirect/r01-tail/audit.txt) and [lead history](leads.json). Both leads verified. Reopen only on contradictory classification or bank evidence.

* R1-01 gained 3 Static bytes at $00010–12, CPU $8000 in [0,1,14,15]. Four aligned JMPs from bank origin end at DispatchMaze. The last three have recorded fetches. Pair 4/5 independently begins with three gates. Of 60 fixed gates, $C07B duplicates the precise null form. This supports the slot even though a useful destination and caller remain unresolved.
* R1-02 gained 294 Static bytes at $0FE88–0FFAD, CPU $BE78–BF9D in [6,7,14,15]. The last 16 palette bytes stay in range before $6A. The rotate, indexed store and return match the complete suffix at $FE58 with incoming A and carry assumed. Damage, expiry, side, range, response, actor loop and culling align through the final RTS before the pattern tail. All 138 starts and 23 internal branches agree with fixed $1FE68–1FF8D. The three culling paths each consume one saved low byte. Four +$20 changes affect low operands alone. Preserve $F7B5, both $E9C9 calls into current data and $FF7B into a branch. No new traversal or hypothetical fixed alias. No present use established.
* [Progression checklist](scenarios.json) covers natural Act 1 action plus patched train, driving, stage 5-7, duels, maze, scope, ending, credits and menu modes 5/8/9. Reused accepted [play](r1/route.jsonl) and [menu](redirect/r01-tail/route.jsonl) traces, excluding the failed credits jump. Union of 4,838 physical opcode starts spans 9,994 bytes, including 3,115 starts without edits and 1,723 additional artificial starts. All menu additions were already classified. Existing map provenance retained. No new edits to RAM or registers and no repeat play because these tests cannot distinguish the four isolated intervals.
* Fixed [null,null,14,15] residuals remain as in the [primary review](redirect/r01-tail/review.md). $1C8AD PLA lacks a corresponding stack item before the targeted RTS. $1E407 RTS sits beyond the complete 30 raster records. $1E5F0 RTI is between the road handler return and the actual NMI prologue. $1EF5F RTS follows a tail JMP with no separate established entry. None shows a recognizable data run. A new comparison found 59 mapped absolute JMPs followed by $60. Of these, 56 following bytes have direct transfer support, $13E8A has a matching $BE7A word at $13DAD, and $1FA5C begins ActorClass20Phases with a handler low byte. Adjacency alone fails to distinguish a redundant RTS at $1EF5F. No unsupported entry was forced. [Handoff](r2/handoff.txt).

## Round 2 · commentary in progress

Input verified pass-002, R1-01 and R1-02 accepted. See [handoff](r2/handoff.txt). Preserve pass-001 commentary and recheck affected records.

Round 2 commentary finished. [Handoff](r2/commentary-handoff.txt), [review](../commentary/review.json) and [verification](../commentary/verification.json) cover 746 entries and 1239 units on pass-002. Reading copy refreshed. Prior commentary retained under round-2/commentary. No new leads.

## Round 2 · redirect in progress

Input pass-002 and round 2 commentary. Review four residual bytes and any supported continuations.

Round 2 redirect on verified pass-002, attempt [r02-returns](redirect/r02-returns/plan.md). Indexed access and stack comparisons plus the secondary display table bound found no supported use of the four singletons. [Rejection review](redirect/r02-returns/review.md) and [handoff](redirect/r02-returns/handoff.txt) ready for coordinator inspection. No leads added or reopened. Incomplete.

## Round 2 · coordinator rejection review and final editorial acceptance

I accept the [rejection review](redirect/r02-returns/review.md) for pass-002. I inspected the [indexed and stack evidence](redirect/r02-returns/check.txt), [control scan](redirect/r01-tail/audit.txt), [JMP comparison](r2/check.txt), and the four boundaries in the current assembly. At $1C8AD the branch skips the pull and the alternate path supplies no stack item. The ten comparison sites have double pulls or coordinate saves. At $1E407 the next raster tuple would overlap the IRQ prologue, while the normal successor set ends at 29. This rules out that extension alone. At $1E5F0 both active interrupt vectors and the road return bypass the possible RTI, with no analogous paired entry. At $1EF5F a tail jump needs no extra return. The $1FA5C table counterexample defeats the adjacency rule but is no evidence for a table here. None has the independent slot spacing or aligned instruction sequence accepted in R1-01/02, or a recognizable non-code run. Alternate independent entries and isolated literals remain possible even without natural use. A fabricated stack or index would not resolve that distinction. No supported new method or lead remains. Terminal structural outcome is incomplete, four bytes unknown. Final editorial acceptance in progress on pass-002.

## Terminal handoff · pass-002 · incomplete classification

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

[Final handoff](final-handoff.md) and [rejection review](redirect/r02-returns/review.md). Two rounds, R1-01 and R1-02 verified, no outstanding ready leads. Internal store and NES map validation passed. [Pass-002 verification](pass-002-verification.json), [current source verification](../commentary/verification.json) and [editorial audit](../commentary/audit.json) passed with byte identity. The [reading copy](../commentary/reading-after.asm) is current. No deferred editorial work. [NES-001](toolkit-issues.md) is a suspected input issue with a verified workaround and no blocker. [Archive options](../archive-options.json) preserve final findings and prior review history and omit only superseded instruction copies. No archive or publication performed.

## Round 3 · pass-003 · user-authorized manual closure

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This count includes four Manual bytes under the user's batch-only exception. Independent structural support remains at 262,156 bytes. Of 746 regions, the original 742 are unchanged. Totals are 23,222 code and 238,938 other bytes. The [physical complement check](r3/apply.py) verified the ROM hash and the exact gaps in the [prior state](r3/pass-002-state.json) before map.annotate. Each addition is unlabeled generic Data with zero confidence, empty evidence and unknown meaning. No change to reachability or prior [ambiguity findings](redirect/r02-returns/review.md).

| File range, half-open | Fixed PRG bank | CPU | Prior ambiguity |
|---|---|---|---|
| [116909,116910) $1C8AD | 14 | $C89D | Skipped possible pull lacks a matching stack item |
| [123911,123912) $1E407 | 15 | $E3F7 | Possible return beyond raster records |
| [124400,124401) $1E5F0 | 15 | $E5E0 | Possible interrupt return before NMI |
| [126815,126816) $1EF5F | 15 | $EF4F | Possible return after a tail jump |

Context [null,null,14,15]. The header has 16 classified bytes and zero unknown. Each PRG bank 0–15 and each CHR bank 0–15 has 8,192 classified and zero unknown bytes. PRG 14 gained one and PRG 15 gained three. No new investigations, leads or scenarios. R1-01 and R1-02 remain verified. Prior 4,838 instruction starts unchanged. [NES-001](toolkit-issues.md) remains open with its workaround. Internal and portable validation passed and the [checkpoint](pass-003-verification.json) rebuilt byte-identically. [Handoff](r3/handoff.txt) for commentary.

## Round 3 · commentary and final acceptance · pass-003

The [commentary handoff](r3/commentary-handoff.txt) covers all 746 regions and 1,239 units. The preceding commentary is preserved under round-3/commentary. No lead was consumed or produced. The user directed closure without further redirect research. The pass-002 rejection findings stand.

Final review reconciled the current map, frozen inputs, inventory, labels and all four Manual Data notes. The [strict audit](../commentary/audit.json) passed with a fresh [byte-identical rebuild](../commentary/verification.json) and refreshed reading copy. No editorial backlog remains. The [final handoff](final-handoff.md) and [manual classification record](manual-fallback.md) are selected in [archive options](../archive-options.json). Prior terminal findings remain in the [pass-002 handoff](pass-002-handoff.md). No archive, deletion or publication performed.
