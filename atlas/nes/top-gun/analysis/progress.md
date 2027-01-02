# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no checkpoint or incoming leads. Baseline pending.

## Round 1 disassembly — pass-001, incomplete

[Raw baseline](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) both rebuilt byte-identically. Internal map validation succeeded. [State](state.json), [export](../maps/current.json) and [checkpoint map](../maps/pass-001.json) share SHA-256 ff878c12aadb61bb555112a2a0c259db568c3830c23703797295381548ae4c0f. [Assembly](../generated/pass-001/game.asm) produced zero diagnostics. Input SHA-256 2b13af6da7b28566166b5ddd94dca39ce763c28ce7686b9eac25d3b721cb8cc1 unchanged.

ROM classification: 100.00% (131083 / 131088 bytes classified; 5 bytes unknown).

871 regions with evidence, 192 labels. Commentary review pending. Data includes all non-code structures. Observed counts instruction bytes in sampled windows, including operands.

|8 KiB bank|Code|Data|Classified|Unknown|Observed|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|0|529|7663|8192|0|498|
|1|0|8192|8192|0|0|
|2|0|8192|8192|0|0|
|3|0|8192|8192|0|0|
|4|0|8192|8192|0|0|
|5|0|8192|8192|0|0|
|6|0|8192|8192|0|0|
|7|0|8192|8192|0|0|
|8|0|8192|8192|0|0|
|9|0|8192|8192|0|0|
|10|4990|3200|8190|2|2469|
|11|0|8192|8192|0|0|
|12|5999|2190|8189|3|1964|
|13|1417|6775|8192|0|734|
|14|6247|1945|8192|0|3447|
|15|2038|6154|8192|0|929|
|Total|21220|109863|131083|5|10041|

Percentage rounded up. Exact unknown file offsets 14E83, 156B9, 19CC0, 19E4D and 19F01 are individual 60 bytes lacking conclusive code or data context. [Investigation](investigation.md) documents the claims and follow-up. No incoming leads. Vectors, mapper wrappers, inline handlers, instruction fetches and graphics grammar support the classification. Structural confidence 0.97 Static and 1 Observed. [Scenario checklist](scenarios.json) covers ordinary intro through training combat, then artificial mission 2–4 combat, targets, tanker, landing, ending, restart, defeat and medal. Sampled 4862 distinct opcode starts, including 2846 from controller-only windows. Natural windows covered 5875 instruction bytes. [Game research](gameplay.md). Next phase is full current-source commentary. No publication. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary active

Input pass-001, validated and byte-identical. D1-Returns deferred to redirect. Coordinator confirmed the five gaps against state and reported the rounded percentage. No ready leads.

## Round 1 commentary — pass-001 handoff

[Scope and reading checks](../commentary/progress.md), [review](../commentary/review.json), [verified listing](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [byte-identical verification](../commentary/verification.json). All 876 entries covered for current-source readability. Map and state unchanged. Code 21,220 bytes, data 109,863 bytes and five bytes unknown. [D1-Returns and semantic limits](../commentary/uncertainties.md) remain separate from editorial audit. No new scenarios or structural classifications. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — redirect active

Input pass-001 unchanged. Coordinator inspected sprite packet decoding, projection, motion commands, voice calls and buffered video transfers in the reading copy. Stage comments and symbols track fields, branch outcomes and limits. Fresh source verification passed. D1-Returns is the pending question.

## Round 1 redirect — R1-tails, incomplete

Input and output pass-001 unchanged. [Review](redirect/r1-tails/review.md), [results](redirect/r1-tails/results.txt), [leads](leads.json). D1-Returns recorded as blocked after comparing independently entered returns with local stack paths, inline targets, indirect data origins and placement/table bounds. No ready lead, 0 proposed and 0 accepted. Exact residuals 14E83 and 156B9 in bank 10 and 19CC0, 19E4D, 19F01 in bank 12. Five isolated 60 bytes remain ambiguous. Code 21,220, data 109,863, classified 131,083 of 131,088. All per-bank, execution, source review and verification figures above unchanged. All [milestones](scenarios.json) visited, with assisted routes preserved. No new gameplay, map changes or publication. Coordinator review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 terminal handoff — incomplete, pass-001

ROM classification: 100.00% (131083 / 131088 bytes classified; 5 bytes unknown).

The percentage rounds up. The per-bank totals above remain current. The coordinator reviewed [R1-tails](redirect/r1-tails/review.md), reproduced its [primary results](redirect/r1-tails/results.txt) and checked the [assembly](../commentary/source/game.asm) at the five boundaries. D1-Returns remains unresolved in the [ledger](leads.json). There are no ready proposals, pending experiments or workflow blockers.

Four tail jumps bypass individual $60 bytes. At file $14E83 the other three preset pairs go straight to the next block after the jump. At $19CC0, $19E4D and $19F01 the writers restore the voice index and return through the existing frame. A separate branch reaches HoldVoiceVolume after a comparable jump. All six known returns immediately after jumps have independent entries. That evidence does not transfer to these four positions. A retained return and a separator both fit. At $156B9 the placement base ends before the byte and the transfer branch starts beyond it. The two carry adjustments index forward from $9C95, excluding this byte from those reads without establishing another role. Neither a lone opcode nor a one-byte gap establishes code or generic data here. No live caller requirement was imposed. Reopen on independent evidence of entry, layout or consumption. Replaying the same routes cannot distinguish the surviving interpretations.

The [scenario record](scenarios.json) includes artificial late-game visits. The ending's two indexed strips and the restart transition give no supported path to a separate staff roll. The [editorial review](../commentary/editorial-audit.md) and [final audit](../commentary/audit.json) passed. The internal store and portable map independently validated, matching [pass-001](../maps/pass-001.json) and the frozen commentary inputs. The final audit rebuilt byte-identically and refreshed the [reading copy](../commentary/reading-after.asm). A separate in-memory ld65 link also matched input/game.nes. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Archive options retain the redirect plan and review alongside the standard documents. No archive or publication performed.

## Round 2 disassembly — pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user authorized a batch exception to structural proof solely for the five residual bytes. The physical complement of pass-001 and restored `analysis.unknown` both matched the authorized decimal [offset,length] list exactly, five bytes within the ten-byte limit. `map.annotate` added IDs 872–876 as unlabeled generic Data of unknown meaning with Manual provenance and confidence 0.0 to convey unresolved structure. Evidence supports 131083 bytes. Five bytes count only by this exception.

|Physical pair|File hex|CPU alias|Effective 8 KiB slots|Prior ambiguity|
|---|---|---|---|---|
|[85635,1]|$14E83|$8E73|10,11,14,15|Spawn tail jump bypasses possible return or separator|
|[87737,1]|$156B9|$96A9|10,11,14,15|Between placement word and transfer handler, no role established|
|[105664,1]|$19CC0|$9CB0|12,13,14,15|Voice tail jump bypasses possible return or separator|
|[106061,1]|$19E4D|$9E3D|12,13,14,15|Voice tail jump bypasses possible return or separator|
|[106241,1]|$19F01|$9EF1|12,13,14,15|Voice tail jump bypasses possible return or separator|

[D1-Returns](leads.json) remains unresolved on the [existing evidence](redirect/r1-tails/review.md). No new research, gameplay, execution claims or retries. All 871 prior annotations preserved. The 876 regions retain 192 labels. Data totals include all non-code classes and the Manual subset. Observed counts sampled instruction bytes.

|8 KiB bank|Code|Data|Manual subset|Classified|Unknown|Observed|
|---|---:|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|0|
|0|529|7663|0|8192|0|498|
|1|0|8192|0|8192|0|0|
|2|0|8192|0|8192|0|0|
|3|0|8192|0|8192|0|0|
|4|0|8192|0|8192|0|0|
|5|0|8192|0|8192|0|0|
|6|0|8192|0|8192|0|0|
|7|0|8192|0|8192|0|0|
|8|0|8192|0|8192|0|0|
|9|0|8192|0|8192|0|0|
|10|4990|3202|2|8192|0|2469|
|11|0|8192|0|8192|0|0|
|12|5999|2193|3|8192|0|1964|
|13|1417|6775|0|8192|0|734|
|14|6247|1945|0|8192|0|3447|
|15|2038|6154|0|8192|0|929|
|Total|21220|109868|5|131088|0|10041|

Internal validation passed before and after save/export. [State](state.json), [export](../maps/current.json) and validated [pass-002 map](../maps/pass-002.json) share SHA-256 083f36948bd3c6a5daa1214ac40ce1d912018699dc24ad79aed0e2ac9473b38a. [Fresh assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). ROM SHA-256 unchanged at 2b13af6da7b28566166b5ddd94dca39ce763c28ce7686b9eac25d3b721cb8cc1. Handoff to current-source commentary and editorial review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 commentary handoff — pass-002

[Full scope and reading checks](../commentary/progress.md), [inventory](../commentary/review.json), [verified listing](../commentary/source/game.asm), [refreshed reading copy](../commentary/reading-after.asm) and [byte-identical verification](../commentary/verification.json). All 876 entries and 1,067 unit fragments reviewed. No readability gaps. [Prior commentary](round-1/commentary/) preserved before fresh preparation. The five Manual Data exceptions remain [structurally unresolved](../commentary/uncertainties.md). Map, state and execution figures unchanged. Coordinator editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no new issues.

## Round 2 redirect — pass-002

Input and output [pass-002](../maps/pass-002.json) unchanged. Checked the internal map against this checkpoint. All 131,088 bytes are covered with zero unknown ranges. Evidence supports 131,083 bytes. The five [D1-Returns](leads.json) singletons count solely by the user's Manual Data exception in disassembly. Redirect proposed and accepted zero bytes.

The [R1-tails review](redirect/r1-tails/review.md) still applies. Four jumps bypass possible returns or separators, and the placement word and transfer entry bound the fifth byte without identifying its role. No independent entry, reader or layout evidence changes those conclusions. D1-Returns remains structurally blocked. No ready leads, retries, new execution claims or further disassembly cycle. Coordinator final audit pending.

## Round 2 terminal handoff — pass-002, complete under the batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Structural evidence supports 131,083 bytes. The five one-byte Manual Data annotations at decimal offsets 85635, 87737, 105664, 106061 and 106241 rely solely on the user authorization recorded in [conclusions](investigation.md). The [lead ledger](leads.json) retains D1-Returns as unresolved. No new execution evidence or ready leads. The pass-002 bank totals above stand.

The coordinator checked all region and unit spans, reviewed the changed source and traced representative complex routines in the [reading copy](../commentary/reading-after.asm). [Editorial acceptance](../commentary/editorial-audit.md) and the [strict audit](../commentary/audit.json) passed. Both the [checkpoint](pass-002-verification.json) and [current source](../commentary/verification.json) rebuilt byte-identically. Store and portable map validation passed again. The [archive options](../archive-options.json) preserve the fallback, game profile, redirect documents and previous review results. Only duplicate historical instructions were marked for omission. No archive, publication or workspace cleanup performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
