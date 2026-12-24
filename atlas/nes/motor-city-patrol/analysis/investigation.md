# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).


| Physical group | Code | Noncode | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0/1 | 77 | 16307 | 0 |
| PRG 2/3 | 6398 | 9986 | 0 |
| PRG 4/5 | 3251 | 13133 | 0 |
| PRG 6/7 | 77 | 16307 | 0 |
| PRG 8/9 | 77 | 16307 | 0 |
| PRG 10/11 | 1308 | 15075 | 1 |
| PRG 12/13 | 77 | 16307 | 0 |
| PRG 14/15 | 10857 | 5527 | 0 |
| Each CHR 0–15 | 0 | 8192 | 0 |
| Total | 22122 | 240037 | 1 |

Only file offset $17E78 remains unknown (PRG bank 11, $BE68 under [10,11,14,15]). Rounding hides this gap. All 553 regions have evidence. No commentary review yet. Accepted instruction starts total 5085 (10117 instruction bytes), including 4468 (8905 bytes) from unpatched gameplay. See [routes and incremental observations](scenarios.json), [gameplay](gameplay.md) and [investigation](investigation.md). No incoming leads. No toolkit issues found in [the issue log](toolkit-issues.md).

Baseline and [pass-001](pass-001-verification.json) both verified byte-identical SHA-256 e47fd1e0acec88c148692cd6cfc87037efcbc3d59400a619f1a9d9a40d4d36ea. Validated [state](state.json), [current export](../maps/current.json), [checkpoint](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm). Next review the stranded RTS and audit inferred data boundaries independently. Preserve any structural corrections before the next verified checkpoint.

Physical 8 KiB PRG bank detail, code/noncode in bank order 0 through 15. Unknown is zero except one byte in bank 11.

    0/8192 77/8115 4232/3960 2166/6026 2339/5853 912/7280 0/8192 77/8115
    0/8192 77/8115 0/8192 1308/6883 0/8192 77/8115 2891/5301 7966/226

### Round 1 structural checks

Read [static1.py](static1.py) and [map1.py](map1.py) as historical procedures for the initially empty store. Do not rerun annotation on current state. Reset $FFAD, NMI $FF21, IRQ $FFAD. Static discovery returned 24 candidates with unresolved $FF3C indirect via $008A. Reviewed mapper and stack boundaries with analysis.decode and contextual instruction roots. $FCB4 shifts the requested bank into $FFFF, zero substitutes $F3. Upper 16 KiB stays fixed under the initialized mode. Calls from the fixed bank to switchable ROM require independently identified lower slots. Examples include $C22B selecting 5 before $BB26 and $F6FA selecting 1 before $8321, where both branches use the same vehicle index. Reset copies are conditional upper projections. The reset write can force the last bank before completion, so those views only document the mirrored layout.

Code extensions followed branch and subroutine paths, stopping at transfers without known destinations. Checked disjoint boundaries and absence of competing decode overlaps. In bank pair 4/5 the $831F and $884B indexed handler arrays agree with $54/$55 stream access, channel fields $052C onward and common resumes at $811A. $823B gates per-channel countdown and script updates, $88E0 tests active state and updates audio. In the fixed window the computed RTS preceding $F8E1 and $FB34 builds entries into repeated six-byte PPU copies ending at RTS. $FCD2 and $FDD3 program PPU ports and end via shared $FF3F NMI tail. $FE6D selects bank then uses reset vector. These contracts establish structure independently of unobserved selectors.

Inspected remaining intervals for repeated formats, absolute call/store patterns, screen strings, pointer pairs, adjacent consumers, uniform tails and conflicts. In particular $61F3 physical begins a separate wanted handler amid messages, corroborated by $DA72 and artificial entry. $A432 indexes map banks 0/3/4/3/6 and $A44F copies five page pointers per district, matching the fixed 20 pages. Mixed record regions use Data where text controls, attributes and pointers coexist. Generic repeated tails and numeric runs have unresolved semantics. Independent review should check mixed extents, especially bank pairs 2/3 and 4/5. No reachability inferred from unused slots.

$BE65 JMP $BE93 skips $BE68, and both $BE24 and $BE2B transfer to $BE69 instead. No $BE68 or biased $BE67 LE pair in PRG. A vestigial return and a one-byte non-code separator both fit. No independent consumer or entry contract emerged. Redirect can compare homologous movement handlers and any computed exits for a discriminating test. Forced execution of RTS would add no evidence of its intended role.

### Session details

[Route helpers](route1.py) and [branch helpers](branch1.py) support the complete input ledger in scenarios.json. Each traces/*.json stores summary then physical roots and contexts. Detail drops are intentional at capacity zero, aggregate drops zero. An initial all-event 130-frame trial timed out at 30 seconds. Replaced by short targeted windows and untraced travel. A discarded context paging experiment was restarted with the server's 1000-item page bound and terminal offset test. No failed run contributes classifications. Exploratory snapshots were session-local. Named Sunday is a convenience label for day 7 only. $C379 resets stack after report and level setup. $9F98 checks warnings, $9FA7 enters upgrades and $9FAD advances days. $A1E3 was observed only in its display window, without relying on a valid caller return. Existing overlay sprites on edited screens reflect the forced transitions. Repeating ordinary steering produced few new starts. Other two precincts use the same map-bank selector and are deferred.

## Round 2 disassembly · structural classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json) from pass-001, [validation and rebuild](pass-002-verification.json), [assembly](../generated/pass-002/game.asm), [state](state.json), [current export](../maps/current.json). Internal map and exported map validated. Byte-identical SHA-256 e47fd1e0acec88c148692cd6cfc87037efcbc3d59400a619f1a9d9a40d4d36ea. All 560 regions contiguous and annotated with evidence. Code 22123, noncode 240037. PRG bank 0 through 15 code/noncode, zero unknown in every bank. Header 0/16 and each CHR bank 0 through 15 0/8192.

    0/8192 77/8115 4232/3960 2166/6026 2339/5853 912/7280 0/8192 77/8115
    0/8192 77/8115 0/8192 1309/6883 0/8192 77/8115 2891/5301 7966/226

Reused [scenarios](scenarios.json) including all districts, dismissal, completion rollover, warp and goods. No separate boss or credits contract identified. No new replay or edits to emulated state. Counting saved traces including redirect gives 5257 distinct instruction starts covering 10479 bytes, including 4468 starts and 8905 bytes unpatched. Pass-001 provenance preserved, additional patched observations remain external. [Independent checks](pass2.py) against pass-001, [original evidence](redirect/r1-movement/results.md), [lead history](leads.json). All four verified. Reopen only for conflicting evidence.

* R1-01 — Static RTS at $17E78 ($BE68, [10,11,14,15]). Earlier rejection excluded fallthrough and known direct entries. It left structural identity open. Reconstructing from $DC08–34 with only JMP $BE93 inserted predicts every byte, including the exit. Three JSRs confirm the fixed subroutine contract. Independently, changing Brake’s internal return to JMP $BE39 and adjusting two branches by +2 reproduces the entire adjacent Coast. Branch and jump to Coast bound the inferred return. A spacer would match that prediction by coincidence without alignment or marker support. No entry established, no historical sequence implied.

* R1-02 — Corrected $6349–4A generic Data [2,3,14,15]. Two indexed operand bases after RTS. ROR abs crosses the separate initialization entry. The ten INYs from $A44F leave Y=10×(precinct+1), unchanged by TYA. Effective pairs at $6353 plus multiples of ten through $637B are A56F A38D A900 BB85 6885 in file order, all instruction bytes. Intended meaning unresolved.

* R1-03 — Separated both grid copies and bias. In [2,3,14,15] frame×32 from $A899 spans 116 records to $B719, with 116 bias bytes before the $B78D consumer. In [4,5,14,15] $AFC5 gives the same 3712 bytes then diverges. The heading path supports 16 shapes with even test offsets 0–30. No claim of selection across the copy. Periodic sparse tail remains Data.

* R1-04 — Separated two Text records at $7CE8–7D31 and $7D32–7D7F. The pickup handler in [4,5,14,15] requests $BCD8 and $BD22 under [2,3,14,15], waits for video acknowledgement and switches back after each. TransferText consumes 01 row column at (7,7) (13,5) (15,4) then (17,5) (19,5) (21,3) with a zero ending each message. The saved artificial goods frame confirms both. Nineteen icon patterns precede them and periodic markers follow. Final icon use unresolved.

Next update the reading copy and inventory for these changed boundaries, review redirect findings on turns and braking, and run editorial audit before final completion. No commentary files changed this pass. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

## Round 2 redirect

[Boundary review](redirect/r2-boundaries/results.md) found no structural conflict. Six icon transfers constrain ordinary selection. Slot zero's delay can clear during another spawn, leaving early turn reselection conditional. No new leads.
