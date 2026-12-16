# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

### Round 1 evidence and alternatives

* [Graph](r1/graph.py), [annotation plan](r1/build.py) and [first discovery page](r1/discovery.json). Graph code uses PRG-relative indexes internally. Add $10 for all file offsets. The portable map and .cov files use physical offsets directly. Page 1 had no disagreeing starts. The 4000-instruction static discovery completed at 1950 candidates, 1284 references and 12 diagnostics, principally indirect destinations. The local bounded traversal additionally followed the reviewed paired-bank wrappers, JSR returns, branches and dispatch tables. [Review helper](r1/review.py) reports gaps, boundary samples and resolved absolute/index bases. The command-line STOP at $B599 is the safety stop on BRK. Reviewed separately as the one-byte trap in CMP #6 / BCC over BRK / valid-command dispatch. No actual trap claimed.
* Reset $E040 waits on PPU, clears RAM and calls $EC73 with A=6. $EC73 stores page in $0F and writes twice the page and its successor to MMC3 registers 6 and 7. Fixed $C000/$E000 retain 14/15, with no specific low pair asserted in those views. $EB2A..$EC64 wrappers save the page, map resources or routines, then restore it. Selector $74 uses $E176, $75 indexes individual subdispatchers. NMI $E5E1 preserves registers and drains the PPU queue with RTS-minus-one handlers. IRQ $E3F8 saves registers, acknowledges and calls the $003F vector loaded from $E361 five-byte records. The graph uses these contracts and instruction-boundary checks, not legal decode alone. Isolated supported routines include sound subtraction at pair 12/13 $8436 mirroring the preceding addition, scroll and latch reset $E921, sound pair entry $EC71 falling through to mapper code, map-cell offset helper $EF0B converging on $EEF7, object-field wrapper $FEDA matching $FEE8 with a different offset, and $FF7E matching $FF5E with A supplied by the caller. No natural use asserted.
* Pair 0/1 covers maze logic and dialogue. $9E85 selects the second-level text list. Pairs 2/3, 6/7, 8/9 and 10/11 begin with map directories matching $ECA1. Their non-code sections show repeated tile numbers, cell arrays, low-valued attribute planes, pointer records and control delimiters. The pair 10/11 sprite helper indexes eight-byte records. Pair 4/5 contains scene command interpreter, nested sprite records, scripts, then scope logic. Pair 12/13 has sound streams and stage lists, including fifty four-byte records at $A827 ending at $A8EF, the first pointed header. Fixed-bank tables use indexed references including $D014 for object parameters and $E9A9 for a wrapping 256-byte sequence. Inspected adjoining routine boundaries, candidate opcodes, absolute call/jump matches, repeated formats and whole-bank patterns. No consumer-specific layout claimed for generic non-code remnants. Repeated bank tails include an exact match of PRG-relative $1DC51..$1DFFF to $DC51..$DFFF and of $1BE99..$1BFFF to $BE99..$BFFF. Header declares 128 KiB CHR ROM, with repeated 16-byte planes and blank tiles throughout the sixteen 8 KiB reporting groups. These groups are physical storage, independent of active CHR windows.
* No incoming lead IDs. New findings are for redirect review. At physical $0FE88..$0FFAD old-looking 6502 code starts partway through a pattern near the end of the palette area. The fragment includes JSR $FF7B and absolute calls in the fixed windows, overlapping the last bank's logic with different placements. $0FF8E..$10009 and $1FF8E..$20009 are identical. Important distinction for redirect: in bank 7 the supported CPU alias is $BE78 onward while the code resembles a fixed-$FE78 layout. Check relocation and compare translations of branches, data operands, object contracts and actual alias before assigning a structural role. Do not reject the whole fragment based on the possible partial first instruction. The neighboring FF-heavy pattern at $0FFAE was separately accepted as data. At $00010 the apparent JMP $0000 matches three following jump slots in shape but the role of a null destination is unresolved. At $1C8AD PLA occurs before a branched-to RTS. At $1E407 RTS follows the 30 raster tuples. $1E5F0 RTI precedes the real NMI entry and $1EF5F RTS follows a tail jump. No independent stack or dispatch contract yet establishes these individual bytes. No reason to replay normal street movement for these questions.

### Replay conventions

Use [play.py](r1/play.py) with one persistent server and [scenario checklist](scenarios.json). Each compact segment is frame count followed by the entire held set. Letters a,b,s,t,l,r,u,d correspond to A, B, Start, Select, Left, Right, Up, Down. Bare numbers release all. Reassert after restore. Each call is bounded by 50 million ticks, 30 seconds. Tracing uses 5000 BankSwitch detail entries and accepted instruction aggregates. No retained sample reported aggregate or detail drops. The opening timeout was from an initial 150-frame traced request. Replay by stepping 53 then 150 neutral frames, or import the cited current-build snapshot directly. CPU state in [route log](r1/route.jsonl) is keyed by segment name, with different independent processes interleaved. Use the checklist for order, overriding the early ignored button strings as noted there. Branches restore skip.snap at frame 343 with slots 12,13,14,15 and clear traces. Entries run via pair 4/5 $8B45 Select exit, $9099 transfers $0372..74 to mode/phase/selector $74..76. Script command $0D establishes this triple. [visit.py](r1/visit.py) covers representative exits and [more.py](r1/more.py) includes the rejected $AA2E attempt. Refer to the checklist for corrected $AA2F and other interactive extensions. No register edits or ROM changes. Observed spans are unions of accepted starts from .cov files except credits.cov. An artificial name in a region identifies one witness, even where another scenario also ran that code. Use fight.cov plus boot.cov for the natural subset. Repeating the first street became less useful than sampling the distinct systems. Additional regular movement would not establish the residual aliases or isolated entry contracts.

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

Round 2 redirect retained all four pass-002 gaps. [Complement and tests](redirect/r02-returns/check.txt), [dispositions](redirect/r02-returns/review.md). Indexed access would require unsupported game mode, color or maze page values, or a raster selector outside the companion display table. No matching cleanup or paired interrupt contract. No ready lead.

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
