# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly in progress

Input is the initialized workspace, no baseline or prior lead. Checkpoint and verification pending.

## Pass 001 — Journey to Silius (incomplete)

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

Rounding only. Code 32,554, data including image and header 229,600. All 791 regions have evidence. Observed instruction extents cover 6,164 bytes, including artificial states. No commentary review yet. No incoming leads. No toolkit issues found in this pass, see [report](toolkit-issues.md).

Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
Header |0|16|16|0
PRG 00|0|8192|8192|0
PRG 01|7|8185|8192|0
PRG 02|2441|5751|8192|0
PRG 03|1491|6701|8192|0
PRG 04|254|7938|8192|0
PRG 05|7|8185|8192|0
PRG 06|0|8192|8192|0
PRG 07|7|8185|8192|0
PRG 08|3336|4855|8191|1
PRG 09|162|8030|8192|0
PRG 0A|1863|6329|8192|0
PRG 0B|7|8185|8192|0
PRG 0C|7931|260|8191|1
PRG 0D|6113|2075|8188|4
PRG 0E|6413|1779|8192|0
PRG 0F|2522|5670|8192|0
CHR 00|0|8192|8192|0
CHR 01|0|8192|8192|0
CHR 02|0|8192|8192|0
CHR 03|0|8192|8192|0
CHR 04|0|8192|8192|0
CHR 05|0|8192|8192|0
CHR 06|0|8192|8192|0
CHR 07|0|8192|8192|0
CHR 08|0|8192|8192|0
CHR 09|0|8192|8192|0
CHR 0A|0|8192|8192|0
CHR 0B|0|8192|8192|0
CHR 0C|0|8192|8192|0
CHR 0D|0|8192|8192|0
CHR 0E|0|8192|8192|0
CHR 0F|0|8192|8192|0

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both validated and verified byte-identical. map.validate, save and export OK. [State](state.json), [map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Do not use build1.py to resume, it constructs the initial map only.

[Scenarios](scenarios.json) and [research](gameplay.md) record exact routes, limits, captures and contexts. Instruction detail intentionally dropped at capacity zero, aggregate drops zero on all retained runs. New distinct physical fetched roots in flow.py order were 343 boot, 217 start, 1523 outdoor, 356 menu, 33/52/16/34 stages 2–5, 119 final, 77 ending transition, 137 credits. Ordinary play through weapon menu, then artificial stage routes from frame 798 [4,5,14,15]. $C21F clears $0153 and $DB, increments $0170, sets $0153 to $10 on index 5 and invokes pair 8/9 cinema selector 2 at index 6. Representative milestones covered. Further combat repeats shared systems with no direct connection yet to tiny residuals.

[Flow audit](flow.py) and [annotation recipe](build1.py) retain physical assumptions. Static discovery via analysis.discover_context from $FFF3/$C151 [0,1,14,15], use_observed false, max 300 returned 41 roots without diagnostics. Extended with trace roots and local instruction traversal. MMC1 $C6ED shifts A to $FFFF, fixed upper pair, switchable lower pair 2A/2A+1. After writes retain only separately justified physical slots. Mirrored reset copies in upper mode are structural only, continuation fetched from fixed copy after reset. Object dispatcher $C4DE doubles $18 and selects pair 12/13 table $C50E or 2/3 table $8000 from sign of $19. Handler families use common object fields and return/tail paths. $CD36 consumes stacked return and indexes adjacent words, no fallthrough. $C77D/$C7C0 skip 13/12 palette bytes. Cinema $8000 pushes synthetic continuation, uses $0600 selector and $804E words. $EFFD bridge sits between samples. Sound split command arrays resolve handlers with shared stream loops, except terminal words in first two split lists that point into data and were excluded as code. Final traversal has no illegal opcode or overlapping instruction diagnostics. [Batch log](batch1.log) prints provisional holes before last data additions, use state for final counts. Repeated stage grids, title and cinematic run markers, music payload duplication and uniform tails checked against control flow and nearby consumers. Exact data schemas and selector use remain open.

Residuals in physical half-open offsets. No direct entry found in traversed graph. Four isolated $60 bytes at 10ABA (8/9:$8AAA), 1866A (12/13:$865A), 1A68C ($A67C), 1AEC7 ($AEB7) between transfers or tables and next routines. 1A9C8–1A9CA ($A9B8) is INC $1D immediately before a second increment, first one bypassed by known path. Redirect should inspect alternate dispatch aliases, address-minus-one pushes and adjacent state contracts. Isolated opcode plausibility alone insufficient. Also audit high-coverage static data boundaries, mirrored reset context and indirect entries. Earlier boss-specific visits deferred pending phase initialization contract, no known connection to remaining bytes. No ordinary route claim for patched milestones.

## Round 1 · Commentary in progress

Input pass-001 verified. Disassembly consumed and produced no lead IDs. Five unresolved intervals above. Readability and fresh verification pending.

## Round 1 · Commentary handoff

All 796 [review entries](../commentary/review.json) covered, with no deferred classified ranges. [Commentary progress](../commentary/progress.md), [buildable source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [byte-identical verification](../commentary/verification.json). The map and pass-001 classification totals are unchanged. [Redirect questions](../commentary/uncertainties.md) retain five intervals and the saved sprite requirement at $A9B8. Editorial audit deferred to final acceptance.

## Round 1 · Redirect in progress

Commentary input/output pass-001 unchanged, no lead IDs consumed or produced. [Review handoff](../commentary/progress.md) and [questions](../commentary/uncertainties.md). Verified image matches input. Investigate five intervals and audit indirect boundaries.

## Round 1 redirect handoff

[Pass-001 review](redirect/r1/review.md) and [verified complement](redirect/r1/verified) preserve six unresolved bytes. [Leads](leads.json) R1-01 through R1-03 propose four static bytes via inline return convention and saved pose double advance. R1-04/05 blocked. No accepted changes. [Boss progression](scenarios.json) includes five artificial visits via phase countdown. Independent disassembly review next.

## Round 2 · Disassembly in progress

Input pass-001 unchanged and verified. Review R1-01 through R1-03 against primary evidence. R1-04/05 lack a discriminating convention.

## Pass 002 — incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Rounded. 32558 code and 229600 data including images and header. All 794 regions carry evidence. All 791 input regions preserved. Observed map extents remain 6164 bytes including artificial states. Reused [scenarios](scenarios.json) from title and menu through stage routes, five earlier bosses, final and credits. Later visits supersede deferral. No new execution, since repeats and forced returns cannot distinguish residual interpretations.

Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
Header |0|16|16|0
PRG 00|0|8192|8192|0
PRG 01|7|8185|8192|0
PRG 02|2441|5751|8192|0
PRG 03|1491|6701|8192|0
PRG 04|254|7938|8192|0
PRG 05|7|8185|8192|0
PRG 06|0|8192|8192|0
PRG 07|7|8185|8192|0
PRG 08|3336|4855|8191|1
PRG 09|162|8030|8192|0
PRG 0A|1863|6329|8192|0
PRG 0B|7|8185|8192|0
PRG 0C|7931|260|8191|1
PRG 0D|6117|2075|8192|0
PRG 0E|6413|1779|8192|0
PRG 0F|2522|5670|8192|0
CHR 00|0|8192|8192|0
CHR 01|0|8192|8192|0
CHR 02|0|8192|8192|0
CHR 03|0|8192|8192|0
CHR 04|0|8192|8192|0
CHR 05|0|8192|8192|0
CHR 06|0|8192|8192|0
CHR 07|0|8192|8192|0
CHR 08|0|8192|8192|0
CHR 09|0|8192|8192|0
CHR 0A|0|8192|8192|0
CHR 0B|0|8192|8192|0
CHR 0C|0|8192|8192|0
CHR 0D|0|8192|8192|0
CHR 0E|0|8192|8192|0
CHR 0F|0|8192|8192|0

[Pass 001](../maps/pass-001.json) → [pass 002](../maps/pass-002.json). [RPC recipe](pass2.py) loaded original state, annotated Static code, validated, saved [state](state.json) and exported [current map](../maps/current.json). [Checkpoint verification](pass-002-verification.json) validated and rebuilt [source](../generated/pass-002/game.asm) byte-identically. Commentary still covers pass 001. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Independent review against physical bytes and pass 001 assembly, supplementing [redirect evidence](redirect/r1/review.md) and [reference scan](redirect/r1/verified). Hex half-open offsets with [12,13,14,15] unless specified. No claim of actual entry.

* R1-01 verified [1A68C,1A68D) $A67C and R1-02 verified [1AEC7,1AEC8) $AEB7. Stage transition exits at six and rolling phase seed plus writes bound six and four words respectively. Both lists begin with the address immediately after the gap. $CD36 removes its own return while preserving the fixed setup or object loop return. $C5DD is both a skip branch destination and selected by words 0 and 3 in the same inline convention, immediately before an active handler. Same stage key as the initializer and same RTS then frame read as rolling. Matching boundaries at opposite parities and stack contract support standalone returns over arbitrary spacers. No trailer read or fallthrough.
* R1-03 verified [1A9C8,1A9CA) $A9B8. Mask 3 bounds four words. JMP at 1AA80 targets $A9BA with a saved pose and cleared step zero on ordinary landing. Prefix repeats the targeted INC on that selector. Double increment reaches independently assigned expiry state 2, shares the balanced pose PLA and contact transfer, then clears range and launches without needing an elapsed timer on an ordinary undamaged tick. Together these support a code prefix over unrelated pose data. Direct entry from the dispatch table would violate the pose contract. No retry for verified roles unless conflicting evidence emerges.
* R1-04 blocked [10ABA,10ABB) $8AAA [8,9,14,15]. JMP $8054 handles cleanup while ordinary early return is $8A49. R1-05 blocked [1866A,1866B) $865A. Shot paths converge at $8659 before a separate allocator at $865B. Neither has the bounded dispatch slot above. A spare byte remains plausible alongside a separate return. Revisit on a discriminating exit contract or placement convention. Connected handlers already classified. Next review current commentary including the three additions.

## Round 2 · Commentary in progress

Input pass-002 verified. Carry forward pass-001 commentary after preserving prior tree. R1-01 through R1-03 accepted. R1-04/05 remain unresolved.

## Round 2 · Commentary handoff and redirect in progress

Pass-002 unchanged. No new lead IDs. [Review](../commentary/progress.md) covers all entries. [Verification](../commentary/verification.json) byte-identical, frozen state and map match. Redirect to review [two residuals](../commentary/uncertainties.md) R1-04/05.

Pass-002 redirect r2 started. [Placement and continuation plan](redirect/r2/plan.md) extends R1-04/05 beyond individual comparisons.

[Redirect r2 review and residual ledger](redirect/r2/review.md) checked all mapped jump/return and double-return boundaries, including a split sample selector. R1-04/05 remain blocked. Two bytes unknown, zero ready leads, zero changes to pass-002. Incomplete pending coordinator rejection review. No toolkit issues found.

## Terminal handoff

Round 2 ends after redirect and coordinator rejection review. **Incomplete ROM classification.** No further supported structural proposal or concrete discriminating test remains.

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Rounding accounts for the displayed percentage. Pass 002 has 32,558 code bytes, 229,600 classified non-code bytes and 6,164 bytes marked Observed within code. Later [gameplay visits](scenarios.json) supplement the map coverage. The normal route reached the weapon menu. Artificial transitions covered stages, five earlier boss probes, the final encounter and credits. No unassisted completion is claimed.

I checked [r2's rejection review](redirect/r2/review.md), [comparison code](redirect/r2/check.py), [results](redirect/r2/results), [prior word scan](redirect/r1/verified) and [assembly](../commentary/source/game.asm). The comparison is conditional on existing mapped instructions. A direct-reference miss alone would be weak, as the sample command at $FF selects $887E through split columns in another bank. The cinema, shot and inline dispatch paths do not supply a comparable selector. The two isolated gaps share a value and precede odd addresses, but choosing only unresolved single bytes cannot independently establish a delimiter or return convention.

* R1-04 covers file [0x10ABA,0x10ABB), CPU $8AAA in [8,9,14,15]. TickCinema can resume on a return, but $8A49 already serves the ordinary case. Both the explicit abort jump and the saved continuation lead to $8054 and stack restoration. The local post-jump return at file 0x106E2 has separate conditional entrances. Its placement does not predict an additional cinema exit.
* R1-05 covers file [0x1866A,0x1866B), CPU $865A in [12,13,14,15]. Failure branches to $8659 and success reaches that same return. The paired-shot caller uses reservation flags and an allocated index from the helper starting at $865B. A bare return cannot supply that contract. The mapped double returns have independently distinguishable second entries. Neither a second exit nor a data separator has stronger support here.

Neither rejection depends on proving normal execution. The accepted R1-01/02 exits have matching bounded dispatch structures and a skip-slot analogue at $C5DD. R1-03 has an independently supported stack and state transition. These constraints do not transfer to the residuals. Reopen on a distinct computed continuation, caller contract or predictive placement rule. [Lead history](leads.json) has no ready items. R2 consumed R1-04/05 for review and produced no new IDs.

The final [state](state.json) and [current map](../maps/current.json) passed store and map validation. [Pass 002](pass-002-verification.json) and [current commentary](../commentary/verification.json) rebuilt byte-identically. [Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) cover 796 regions and 1,369 unit fragments. [Reading copy](../commentary/reading-after.asm) refreshed. [No toolkit issues found](toolkit-issues.md). Document selections and game description are in archive-options.json. No archive or publication was performed.

## Round 3 · Pass 003 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's batch exception only. Structural evidence supports 262158 bytes (32558 code and 229600 non-code). Two Manual Data bytes bring mapped non-code to 229602. Observed coverage remains 6164 bytes including artificial states. No new execution, research or lead attempts.

The [pass 002](../maps/pass-002.json) state matched the current export. Its exact physical complement excluding Unknown from coverage was `[[68282,1],[99946,1]]` (decimal offset and length), within the ten-byte limit. The user authorized this pair alone as generic Data with unknown meaning. Both received Manual provenance and zero confidence through map.annotate. [Prior ambiguity](redirect/r2/review.md) remains in [lead history](leads.json). Neither a separate RTS nor a spare byte was established.

* R1-04 at [0x10ABA,0x10ABB), $8AAA in [8,9,14,15]. Cinema cleanup already jumps to $8054.
* R1-05 at [0x1866A,0x1866B), $865A in [12,13,14,15]. Shot paths share $8659 before the allocator at $865B.

All 794 prior regions survived unchanged. All 796 regions carry rationale. [State](state.json) validated and matches [current export](../maps/current.json) and [pass 003](../maps/pass-003.json). [Checkpoint verification](pass-003-verification.json) confirms a byte-identical rebuild. Input hash unchanged. [No toolkit issues found](toolkit-issues.md). Next handoff to commentary for pass 003.

Bank | Code | Non-code including Manual | Classified | Unknown
---|---:|---:|---:|---:
Header |0|16|16|0
PRG 00|0|8192|8192|0
PRG 01|7|8185|8192|0
PRG 02|2441|5751|8192|0
PRG 03|1491|6701|8192|0
PRG 04|254|7938|8192|0
PRG 05|7|8185|8192|0
PRG 06|0|8192|8192|0
PRG 07|7|8185|8192|0
PRG 08|3336|4856|8192|0
PRG 09|162|8030|8192|0
PRG 0A|1863|6329|8192|0
PRG 0B|7|8185|8192|0
PRG 0C|7931|261|8192|0
PRG 0D|6117|2075|8192|0
PRG 0E|6413|1779|8192|0
PRG 0F|2522|5670|8192|0
CHR 00–0F each|0|8192|8192|0

## Round 3 · Pass 003 commentary

[Full readability and editorial review](../commentary/progress.md) complete for 796 regions and 1,369 fragments. Preserved the [pass 002 tree](round-2/commentary/progress.md), reconciled the inventory, explained both Manual Data boundaries and clarified the shot slot search and caller. R1-04/05 remain unresolved in meaning. No deferred ranges or new leads. [Fresh verification](../commentary/verification.json) and [audit](../commentary/audit.json) passed byte-identically. [Reading copy](../commentary/reading-after.asm) refreshed.

## Round 3 · Closing redirect

[Pass 003](../maps/pass-003.json) matches the current map. Sorted physical intervals cover [0,262160) without gaps, overlaps or Unknown regions. The complement is empty. Only the user's exception places R1-04 and R1-05 in Manual generic Data. Their meaning and code-versus-data roles remain unresolved. The [terminal review](redirect/r2/review.md) still applies. Neither the cinema continuation nor the shot allocation paths establish a distinct entry, and neither isolated byte proves a data pattern.

[Lead history](leads.json) retained. Added, updated and ready IDs are all empty. [Commentary](../commentary/progress.md) leaves no deferred scope. No actionable continuation or further disassembly pass is pending.

## Round 3 · Terminal coordinator handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Pass 003 supersedes the round 2 incomplete handoff under the user's limited exception. Structural evidence covers 262158 bytes. The remaining two bytes at decimal offsets 68282 and 99946 are Manual Data of unknown meaning. Their original roles remain ambiguous. The [conclusions](investigation.md) and [fallback record](../archive-options.json) preserve this distinction. Execution coverage remains 6164 Observed bytes. The [scenario history](scenarios.json) includes artificial routes.

The configured validator passed on the state, current map and pass 003 map. [Checkpoint](pass-003-verification.json) and [commented source](../commentary/verification.json) rebuilt byte-identically. The frozen inputs match current files. The [strict audit](../commentary/audit.json) passed for all 796 regions and 1369 fragments. The [reading copy](../commentary/reading-after.asm) contains the verified source. The [r3 ledger](leads.json) closes without new leads. No toolkit issues found. [Document selection](../archive-options.json) accounts for all 25 Markdown files under analysis and commentary, including both prior commentary handoffs. No archive, cleanup or publication performed.
