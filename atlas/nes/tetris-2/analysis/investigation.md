# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly, pass-001

ROM classification: 99.99% (262141 / 262160 bytes classified; 19 bytes unknown).

Incomplete. Round 1 D1, 43,788 code bytes and 218,353 non-code bytes. All 1,381 regions carry evidence. Reviewed structure only. Full-source commentary and editorial review pending.

| Physical storage | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 |
| PRG 0 | 3472 | 4710 | 8182 | 10 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 1254 | 6938 | 8192 | 0 |
| PRG 3 | 105 | 8087 | 8192 | 0 |
| PRG 4 | 3745 | 4446 | 8191 | 1 |
| PRG 5 | 0 | 8192 | 8192 | 0 |
| PRG 6 | 6997 | 1193 | 8190 | 2 |
| PRG 7 | 3314 | 4878 | 8192 | 0 |
| PRG 8 | 4608 | 3583 | 8191 | 1 |
| PRG 9 | 2222 | 5969 | 8191 | 1 |
| PRG 10 | 332 | 7860 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 7713 | 479 | 8192 | 0 |
| PRG 13 | 6092 | 2099 | 8191 | 1 |
| PRG 14 | 3926 | 4263 | 8189 | 3 |
| PRG 15 | 8 | 8184 | 8192 | 0 |
| CHR 0–127, each 1 KiB | 0 | 1024 | 1024 | 0 |

[Baseline](baseline-verification.json) established once. Loaded empty internal map, annotated and validated via serve, saved state.json and exported maps/current.json. [pass-001 verification](pass-001-verification.json) passed map validation and byte-identical ca65 rebuild of [source](../generated/pass-001/game.asm) with the [checkpoint map](../maps/pass-001.json). Map SHA-256 0de68387f5fef9c74d72dc21cdfdfdcba7d43376edd06db76d6092d50ac3b695. Input SHA-256 45fdc3bb616e939708b7e3e499ac13c550e13d7a9337c440c424081975c33b1b. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

No supplied lead IDs. D1-VECTORS and D1-FLOW verified fixed vector paths and pair dispatch. D1-PLAY verified solo and both versus modes. D1-LATE verified artificial round 80. D1-87 rejected as ending transition because the new board displayed round 81. D1-84 verified the final interlude path under artificial state. [Scenarios](scenarios.json) and [gameplay](gameplay.md) record controls, patch contexts and budgets. [Root samples](d1/) yielded 3,839 distinct PRG instruction starts, 8,213 instruction bytes including operands. Controller-only routes accounted for 2,757 starts and 5,834 bytes. The other 2,379 observed bytes occurred in edited runs only. Samples were cleared between branches, aggregate drops zero. Capacity zero intentionally dropped details. Startup timeout and successful continuation are recorded. No claim of complete execution coverage.

D1-RESIDUAL blocked at ten half-open file gaps in hex, including header in offsets. 00872–00873, 008C8–008D0, 00994–00995, 08B86–08B87, 0C2B0–0C2B1, 0DA3D–0DA3E, 10071–10072, 124D7–124D8, 1A225–1A226, 1CBB9–1CBBC. No observed entry or direct inbound edge. Investigate common dispatcher epilogues and rejected-sprite cursor increments before classifying. Renew only with independent structural evidence. See [investigation](investigation.md) for the disassembly review.

### D1 structural evidence and dispatch review

[Traversal](d1/cfg.py) uses PRG-relative indices internally. Add $10 for all physical file offsets. [Map builder](d1/build.py) makes that conversion. Keep the checkpoint immutable and reload it for subsequent edits. Each route sample in d1/*.json stores trace summary followed by triples of physical file offset, CPU PC and PRG banks from accepted analysis.contexts ROM roots. Distinct contexts retained there even when a representative view suffices in map. Script uses the configured toolkit decoder opcode definitions read-only. Bounds are the finite PRG interval, 40,000 instruction cap and dispatch tables at most 128 words. Reached addresses alone and RAM state PCs are excluded from observation. Only instruction fetches supply Observed provenance.

The three analysis.pointers hypotheses from file $2000A at reset banks [0,1,14,15] resolve to $C68F register saves and PPU service, $FFD0 program mode initialization then JMP $C5B5, $C710 register saves and IRQ handling. Static analysis.discover_context from them yielded 39 candidates, no diagnostics, no budget stop. Follow-up augmented with explicit fetch samples and bank-aware local traversal. $C89C removes the JSR return address into $21/$22, stacks return+3, reads three inline bytes, saves $8000 pair identity, switches, calls through $23, and restores the pair. $C8E5 writes MMC3 registers 6/7 with 2n and 2n+1. Thus each pair n below 7 executes at $8000–BFFF with [2n,2n+1,14,15]. Fixed code has [null,null,14,15] when low slots unknown. No observed pair violated that layout. A transient switch between register writes is confined to fixed code. The variable indexed store at $C442 was not used to infer low-slot targets. Repeated JMP interfaces start at +1 immediately after pair ID, corroborated by parallel JSR wrappers with pair, interface address and RTS. 206 inline triples were protected. At $C2B5 the doubled accumulator selects a word from after the stacked JSR return. The routine removes the return and tail-jumps, so there is no ordinary continuation.

The 39 bounded handler arrays use this stack idiom or paired indexed loads to consecutive zeropage cells then JMP indirect. Typically the minimum local handler equals table end. Other extents in cfg.py were checked against immediate changes to executable sibling sequences, parallel selector families, local path boundaries or a guard. In particular PRG $D9ED uses CMP #$20 before doubling, and $10027/$12499 have parallel repeated state groups ending immediately before a one-byte ambiguity and coherent first handler. The PRG $187DE/$1A046 tables share handlers followed by player setup using $59. $88CA, $8936 and $89B3 share a prefix, continue into neighboring state handlers and stop at action code. Targets converge on shared tails, change the same state counters, or match adjacent handler contracts. No conflicts or unsupported opcodes in accepted paths. Adjacent opposite flag branches preserve the same flags and preclude fallthrough, notably PRG $10BFA/$10BFC before $10BFE lookup words. A preliminary linear inference there decoded lookup data as operations and stopped at BRK, so it was removed before map edits. Static claims cover layout only.

Independent code contracts at PRG-relative roots in cfg.py extra and final queue include $8428/$8430 sibling calls assigning $4B mode requests, $89D5/$8EC9 timer, carry and three-way sprite generation, $C1C3 and $C34A parallel scene sequences ending at shared joins, $C78D button gating, $C848/$C979 animation accumulation or reset, $CF53/$D570/$D599 sprite descriptor consumers ending in $C073 calls, $D52C/$D615 fixed-point position updates, $D5D2 palette copy from adjacent quartets, $DC28/$DC49/$DD89/$DDE4 mirrored coordinate operations including unrolled updates of four child points, $E884 state dispatch, $ECE3 neighboring field transfer, $101B6/$12532 paired computer actions mirroring adjacent $04 choices with $08 instead, $102E3 input bit merging, $197A5/$197C8 parallel signed comparator exits returning flags, $1C23E two $2002 polling loops, and $1C478 an alternate palette fill mirroring the preceding loop. Their exact endpoints follow from local branches, shared continuations and returns. No assumption that a live caller selects these variants.

Inspected references, end instructions, repeated fields and conflicts before generic data. Long bank suffixes are uniform zeros ending at the next pair or reset, with no inferred allocation purpose. Pair 0 screen attributes and tile runs, pair 1 descending pitch periods and audio stream markers, pair 2 display records, pair 3 sprite offsets and $80 terminators, pair 4 repeated signed offsets and flags, pair 5 screen grids, and pair 6/fixed indexed display directories are separated from executable paths. Short generic regions include addressed constants, cursor records and palette steps. No assumption about original subdivisions. Header establishes CHR extent and independent pattern storage. $C91F/$C925 select MMC3 pattern banks. CHR pages are structural tile slots, with no claim every slot is drawn.

The gaps D1-RESIDUAL require finer discrimination. Several $60 bytes occur beside dispatch arrays, but an RTS byte by itself could also be an unused delimiter. Compare the before-table case at file $1A225 with after-table examples, including adjacent handlers and sites without an extra byte. $8C8 includes a separate candidate $0480 comparison and zero-displacement branch before a valid handler. Investigate whether omitted alternatives elsewhere preserve this conditional skeleton. Fixed $CBA9 INY and INC $0A before $CBAC would skip four bytes while advancing a cursor, but the immediate JMP and both rejection paths go to $CBAC or later. Compare the entry register contract with other sprite rejection paths. These are further redirect questions, with no incentive to replay ordinary drops for unselected fragments.

## R1 on pass-001

[Handoff](redirect-1.md) links the [rejection review](redirect/r1-dispatch/review.md), [controls](redirect/r1-dispatch/controls), [scenarios](scenarios.json) and [leads](leads.json). Two static code proposals ready, nine individual $60 cases remain ambiguous. No accepted changes in redirect.

## Round 2 disassembly, pass-002

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

Incomplete. 43,798 code bytes and 218,353 non-code bytes. Evidence present on all 1,383 regions. All 1,381 prior records preserved.

| Physical storage | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 |
| PRG 0 | 3479 | 4710 | 8189 | 3 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 1254 | 6938 | 8192 | 0 |
| PRG 3 | 105 | 8087 | 8192 | 0 |
| PRG 4 | 3745 | 4446 | 8191 | 1 |
| PRG 5 | 0 | 8192 | 8192 | 0 |
| PRG 6 | 6997 | 1193 | 8190 | 2 |
| PRG 7 | 3314 | 4878 | 8192 | 0 |
| PRG 8 | 4608 | 3583 | 8191 | 1 |
| PRG 9 | 2222 | 5969 | 8191 | 1 |
| PRG 10 | 332 | 7860 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 7713 | 479 | 8192 | 0 |
| PRG 13 | 6092 | 2099 | 8191 | 1 |
| PRG 14 | 3929 | 4263 | 8192 | 0 |
| PRG 15 | 8 | 8184 | 8192 | 0 |
| CHR 0–127, each 1 KiB | 0 | 1024 | 1024 | 0 |

D1-RESIDUAL remains blocked on nine isolated $60 bytes at physical file offsets $00872, $008C8, $00994, $08B86, $0C2B0, $0DA3D, $10071, $124D7, $1A225.

[Checks](d2/verify.py), [decoded instructions and cursor tests](d2/results), [counts](d2/count.py), [lead history](leads.json). Both new regions are Static with unknown entry and natural reachability. Downstream handlers, queue and sprite loop were already classified.

* C1-CONDITIONAL verified at file [$008C9,$008D0), CPU $88B9 [0,1,14,15]. PlayMode compare matches $8893 and $8A0B through BCC. Like title $83B2 in pair 2, the branch displacement is zero. Both edges reach $88C0 with stack and indices untouched. $8A06 overwrites A and renews comparison flags before testing carry, then $88D2 seals the queue. This local predicate and exact join distinguish the fragment from row words. Exclude the preceding $60.
* C1-CURSOR verified at file [$1CBB9,$1CBBC), CPU $CBA9 [null,null,14,15]. From the state after $CB88 INY before saving X, Y=5i+1 and $0A=i. For four origins the prefix and $CBAC tail yield (5,1), (10,2), (15,3), (20,4) and branch to $CB76 with X and stack intact, matching the negative-tag skip. Four increments at the same vertical wrap fork in $C3D6 and $CC86 plus the added origin update support the exact prefix. Live wrap jumps past it with the origin already advanced, reaching Y=5i+4. Substitution there would double-count. Preserve that distinction in commentary.

[R1 controls](redirect/r1-dispatch/controls) and [review](redirect/r1-dispatch/review.md) still apply. Seven post-table bytes lack selected exits, one pre-table byte lacks the guard present at analogous returns, and the adjacent return at $08B86 lacks a separate selector. An optional separator and a spare return both fit. Reopen only on a discriminating binding or structure. No new reference from these five instructions. No ordinary replay or forced PC would resolve their role on this evidence.

Reused [scenarios](scenarios.json) and [samples](redirect/r1-dispatch/samples) covering solo, versus, edited round 80, final interlude, COM trophy and test modes. No distinct boss identified. No new execution runs. Coverage remains 4,423 physical starts and 9,474 instruction bytes including operands, 5,834 controller-only and 3,640 edited-only.

Loaded state, validated, saved and exported via configured server. [Checkpoint map](../maps/pass-002.json), current map and state SHA-256 511bb59c3363930fb8b8e8758942417cf67e33b6dc71838437d93669e6a939a3. [Verification](pass-002-verification.json) passed stock validation and byte-identical [source](../generated/pass-002/game.asm) rebuild matching input SHA-256 45fdc3bb616e939708b7e3e499ac13c550e13d7a9337c440c424081975c33b1b. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary unchanged on pass-001. Next review pass-002 in full, especially generated lines 1265 and 24978, before redirect. Editorial audit pending.

## R2 pass-002

[Terminal review](redirect/r2-placement/review.md) checks protective RTS placement and extra data reads. [Handoff](redirect-2.md) retains D1-RESIDUAL blocked with nine unknown bytes. No new ready leads.

## Round 3 disassembly, pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's explicit exception to structural proof for the nine remaining bytes only. The [pass-002 map](../maps/pass-002.json), current export and loaded store matched before editing. Their physical complement matched the authorized list exactly, below the ten-byte limit. These are half-open hex file ranges including the iNES header in the offset.

| PRG bank | Manual Data ranges |
|---|---|
| 0 | [$00872,$00873), [$008C8,$008C9), [$00994,$00995) |
| 4 | [$08B86,$08B87) |
| 6 | [$0C2B0,$0C2B1), [$0DA3D,$0DA3E) |
| 8 | [$10071,$10072) |
| 9 | [$124D7,$124D8) |
| 13 | [$1A225,$1A226) |

The user authorized generic Data of unknown meaning. Applied map.annotate with Manual provenance, confidence 0.5 to reflect ambiguity, IDs 1384–1392. All 1,383 earlier records remain identical. The [R2 review](redirect/r2-placement/review.md) and [bank contexts](leads.json) still apply to D1-RESIDUAL. Seven bytes after arrays, one before an array and one adjacent to a return each permit a literal marker or spare RTS. Structural interpretation remains blocked pending an independent use or entry. The exception makes no claim of execution or non-execution. No new research, gameplay or lead tests. [Coverage](scenarios.json) remains 4,423 starts and 9,474 instruction bytes including 3,640 edited-only.

Internal store totals are 43,798 code and 218,362 non-code, including nine Manual bytes. The 16-byte header, PRG banks 0–15 at 8,192 bytes each and CHR banks 0–127 at 1,024 bytes each are fully classified with zero unknown in each bank. PRG code counts in bank order are 3479, 0, 1254, 105, 3745, 0, 6997, 3314, 4608, 2222, 332, 0, 7713, 6092, 3929, 8. All remaining bytes are classified as non-code.

Configured server validation passed before and after annotation. Saved state, exported current map and [checkpoint](../maps/pass-003.json) share SHA-256 0cb29746de33ad5ddab54f60ce6e4a1fe6f11a43f503d4657106f40bde56cfe7. Stock validation and [verification](pass-003-verification.json) passed. [Generated source](../generated/pass-003/game.asm) rebuilt byte-identically to input SHA-256 45fdc3bb616e939708b7e3e499ac13c550e13d7a9337c440c424081975c33b1b. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Preserve the pass-002 commentary and audit before reviewing pass-003.

[D3 handoff](disassembly-3.md)
