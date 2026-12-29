# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Disassembly pass 001 — incomplete

ROM classification: 99.99% (262123 / 262160 bytes classified; 37 bytes unknown).

48444 code bytes (14226 observed, 34218 static), 213679 data including header, text and CHR. 1102 regions with evidence and 109 labels. 6884 distinct physical instruction starts observed in sampled windows. No editorial review yet.

| Physical | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 7266 | 923 | 8189 | 3 |
| PRG 01 | 6599 | 1593 | 8192 | 0 |
| PRG 02 | 3123 | 5069 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 6664 | 1522 | 8186 | 6 |
| PRG 05 | 0 | 8192 | 8192 | 0 |
| PRG 06 | 350 | 7838 | 8188 | 4 |
| PRG 07 | 1007 | 7185 | 8192 | 0 |
| PRG 08 | 6191 | 2000 | 8191 | 1 |
| PRG 09 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 3036 | 5151 | 8187 | 5 |
| PRG 13 | 0 | 8192 | 8192 | 0 |
| PRG 14 | 6905 | 1269 | 8174 | 18 |
| PRG 15 | 7303 | 889 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Unknown physical half-open ranges in hex including iNES header

`[004B1,004B2)` `[01E87,01E89)` `[0859C,0859D)` `[08CE0,08CE1)` `[0935F,09360)` `[09B21,09B22)` `[09BAE,09BB0)` `[0CFE0,0CFE4)` `[112D6,112D7)` `[186D2,186D3)` `[18B7F,18B82)` `[18C0D,18C0E)` `[1CBF9,1CC06)` `[1D643,1D644)` `[1DA6F,1DA71)` `[1DF19,1DF1B)` 

### Evidence and handoff

No incoming lead IDs. Baseline [verified](baseline-verification.json) once. Restored empty initialized store. Fixed PRG 15 vectors $E12D/$E000/$E3CD for NMI/reset/IRQ. Reset effective [0,1,14,15], later MMC3 mode with [14,variable,variable,15]. Initial static analysis.discover_context from $E000 limited to 100 instructions returned seven candidates through the early call barrier, including reset JMP $E014. [Graph](d1/graph.py) augments vectors with contextual debugger fetches, supported bank entry contracts and control-flow traversal. [Tables](d1/tables.py) and [contracts](d1/contracts.py) list reviewed static roots. Verify paired PRG 0/1 using bank prologue, runtime contexts and instruction crossing file $0200F. At 0:$A4C7 the call to $F465 temporarily sets slot C to 6 for $C003 then restores 1. Unneeded variable slots omitted from execution views. Trace JSON retains complete contextual evidence.

$EF0C and $EF32 pull the stacked return address to dispatch through inline little-endian words. No ordinary fallthrough. $E5BD through $E708 bounded by the mode index family including $A4/$A5 and subsequent routine. Smaller spans bounded by local handler bodies, parallel dispatchers and adjacent data. Targets corroborated by register and state use, matching indexed operations, common helper flow and exits. $C79D in PRG 1 always branches because its eight masked choices are nonzero. Parallel bank 4/8/12 JMP slots include null destinations, classified structurally only. Static routines include disconnected variants with matching object-field, audio, PPU and bank-switch contracts. [Builder](d1/build.py) records evidence and boundaries. Historical first-pass scripts assume an empty store, do not rerun over current work.

Checked gaps against direct references, local handlers, table layouts, signed offsets, sparse flags and repeated command patterns ([survey](d1/survey.py), [reference inspection](d1/gaps.py)). PRG 2/3 audio, PRG 5 credits and pattern data, PRG 6/7 surrounding records, PRG 9/10/11/13 tile and offset collections and alternating tail fields carry no claim of exhaustive format recovery. $DD95 in PRG 5 parses to standalone $FF at file $BF5A. CHR structural role follows the inspected iNES section. No PRG reachability inferred from CHR.

[Routes and contextual aggregates](scenarios.json) include exact release states, budgets, edits and captures. Capacity zero intentionally discarded instruction detail, aggregate_dropped zero in every cited window. An exploratory 220-frame traced step timed out at 30 seconds, discarded in favor of short windows. No later window timeout. Unedited story/menu and 1-1 added 4776 distinct starts, edited 3-2 and 5-2 added 1127, camera and boss attempts 564, ending and credit logic 417. Stored local clean [selection snapshot](d1/sready) and edited [palace snapshot](d1/szland). Boss and complete credit visuals unconfirmed. For further progression inspect bank 8 $A5AE coordinate grid and $A93D event state, and verify $FA22 row writes after a full fade transition. No repetitive neutral play recommended.

Redirect should inspect skipped fragments in context. PRG 6 $CFD0 four INYs before RTS may be a four-byte record advance, or data. PRG 14 $8BE9 stack transfers follow 15 lookup rows, test entry stack balance. $9A5F and $9F09 resemble alternate entry operations, compare register contracts and parallel threshold paths. PRG 12 $AB6F immediate zero return sits between two helpers, and $A6C2 is a lone NOP. PRG 4 $B987 targets $BB9E but PHP/CLC leads to BRK in mask-like bytes and IRQ loops, so the prefix remains disputed. Other isolated RTS bytes lack a demonstrated matching control path or definite data pattern. These are structural questions independent of frequency. More precise alternate-entry, branch and duplicated-routine comparisons belong in redirect. No prior rejection to inherit.

Validated annotated batches and merged internal map, saved [state](state.json), exported [current](../maps/current.json). [Checkpoint](pass-001-verification.json) generated [assembly](../generated/pass-001/game.asm) from [pass-001](../maps/pass-001.json), map SHA-256 bf54282c2dc28a1111f870528fa6a802ab4f68e209159f54eda73f65dd312894. Rebuilt byte-identical to d80454e0507c805124bda73c9650db5beba38a1646d57d1b1aad46727cb1a0a4. [Toolkit issues](toolkit-issues.md) has one confirmed input syntax mismatch, no blockers. Full-source commentary and redirect pending.

## Disassembly pass 002 — incomplete

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

48469 code (14226 Observed and 34243 Static), 213681 data including header and CHR. 1109 regions with evidence, 115 labels. R1-stub, R1-contact, R1-axis, R1-push, R1-stack and R1-index verified as Static code (+25). R1-effect verified as generic Static data (+2) despite the inconsistent call. [Lead history](leads.json) and [independent checks](d2/review.md). No new execution observations. Reused [broad routes](scenarios.json) through later stages, artificial final encounter, ending transition and staff display. Earlier 6884 distinct sampled starts remain a separate pass-001 metric. No specific route to the residual gaps emerged. Replaying the same inputs or forcing isolated returns would not distinguish code from literals.

| Physical | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 7266 | 923 | 8189 | 3 |
| PRG 01 | 6599 | 1593 | 8192 | 0 |
| PRG 02 | 3123 | 5069 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 6664 | 1524 | 8188 | 4 |
| PRG 05 | 0 | 8192 | 8192 | 0 |
| PRG 06 | 354 | 7838 | 8192 | 0 |
| PRG 07 | 1007 | 7185 | 8192 | 0 |
| PRG 08 | 6191 | 2000 | 8191 | 1 |
| PRG 09 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 3040 | 5151 | 8191 | 1 |
| PRG 13 | 0 | 8192 | 8192 | 0 |
| PRG 14 | 6922 | 1269 | 8191 | 1 |
| PRG 15 | 7303 | 889 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Unknown physical half-open ranges in hex including header

`[004B1,004B2)` `[01E87,01E89)` `[0859C,0859D)` `[08CE0,08CE1)` `[0935F,09360)` `[09B21,09B22)` `[112D6,112D7)` `[186D2,186D3)` `[1D643,1D644)`

Loaded pass-001 state and preserved all original rows. Validated and saved [state](state.json) and [current](../maps/current.json). [Checkpoint](../maps/pass-002.json) SHA256 65c4f37d2ca076eb8c7400e4ba6fc4dacb029113a09b801b0ac69d1a282a40ba. [Source](../generated/pass-002/game.asm) [verified](pass-002-verification.json) byte-identical to d80454e0507c805124bda73c9650db5beba38a1646d57d1b1aad46727cb1a0a4. [Toolkit issues](toolkit-issues.md) retains NES-01 input syntax mismatch, no new issues. Disk free 20G, scratch 473M at entry and handoff.

Next phase should refresh commentary on the seven intervals and related callers, retaining the conflicting effect call and uncertainty about index use. For redirect, the isolated exits and NOP need independent structure. See [residual review](d2/review.md). No open ready lead.

## Final disposition of C2-exits

[Redirect 002](redirect/r2/review.md) and the [coordinator decision](handoff.md) retain the nine spans listed above. No pending structural proposal or productive gameplay test. The [editorial audit](../commentary/editorial-audit.md) updates the probe direction after $0935F without changing the boundary or classification.

## Pass 003 — manual exception

[Fallback record](fallback.md) lists the user authorization, bank totals, offsets, unresolved C2-exits alternatives and verification. No new structural evidence. All banks fully mapped after ten Manual bytes across PRG 00 (3), 04 (4), 08 (1), 12 (1) and 14 (1). Pass-003 rebuilt byte-identically.

## Redirect 003 closure on pass-003

Reused the [round 2 rejection review](redirect/r2/review.md) and [producer and layout checks](redirect/r2/out.txt#L213). The indexed read cannot reach the skipped pair with the established counter bounds. Neighboring exits and dispatch paths still leave nine possible returns and one possible NOP indistinguishable from literal or separator bytes. The [ten-byte Manual exception](fallback.md) changes only map coverage. It supplies no producer, packing rule or evidence of execution. C2-exits remains unresolved across those exact nine spans. No [ready lead](leads.json) or changed premise. No new investigation or classification proposal.
