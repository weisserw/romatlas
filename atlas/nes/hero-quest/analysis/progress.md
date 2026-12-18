# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly active
Input initialized workspace, no baseline or incoming leads. Output and verification pending.

## Pass 001 — disassembly handoff

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

| Physical 8 KiB | Code | Data incl. text/images | Classified | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 |
| 0 | 6796 | 1396 | 8192 | 0 |
| 1 | 5880 | 2312 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 3154 | 5037 | 8191 | 1 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 7700 | 491 | 8191 | 1 |
| 15 | 5833 | 2359 | 8192 | 0 |
| total | 29363 | 101723 | 131086 | 2 |

All 519 annotations have evidence, 137 have labels. Separate execution sample covers 2,506 distinct ROM instruction starts and 5,379 bytes including operands (overlaps counted once). Static paths have no implied natural reachability.

[pass-001](pass-001-verification.json) validated and rebuilt byte-identically, map SHA-256 401f329fd6b67976f3440d31c936636045211a3870bf00d434f5068ead88353a. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No incoming leads. Incomplete at physical $085A2 and $1C888.

[Investigation](investigation.md) records static root contracts, consumer and pattern checks, alternative BIT/LDA entries and residuals. [Scenarios](scenarios.json) records natural title and hero setup, edited quest 13 and 23 openings, movement, Witch Lord court, both finales and return. No ROM writes. Observed confidence 1 for direct fetches and Static 0.98 for structural inference. Source commentary and editorial audit pending. [Baseline](baseline-verification.json), [internal state](state.json), [portable map](../maps/current.json), [frozen map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm).

## Round 1 · Commentary active
Input pass-001, verified above. No incoming or produced lead IDs from disassembly. Full current-source review pending.

## Round 1 · Commentary handoff

Pass-001 current-source readability reviewed throughout. See [scope and examples](../commentary/progress.md), [review inventory](../commentary/review.json), [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [byte-identical verification](../commentary/verification.json). All 521 entries reviewed, including two explained unknown bytes. No changes to maps, confidence, scenarios, classification or observed coverage. Editorial acceptance pending. [Open questions](../commentary/uncertainties.md) cover $085A2 and $1C888. No incoming or new lead IDs. No toolkit issues found in commentary. [Toolkit record](toolkit-issues.md).

## Round 1 · Redirect active
Commentary on pass-001 verified byte-identically, all 521 entries and 974 unit records covered. No new lead IDs. See [handoff](../commentary/progress.md) and [open questions](../commentary/uncertainties.md). Final editorial acceptance pending. Redirect input unchanged pass-001.

## Round 1 · Redirect handoff

Input [pass-001](pass-001-verification.json), unchanged. Added blocked [R1-AUDIO and R1-FIXED](leads.json), none ready. [Rejection review](redirect/r1/review.md) and [results](redirect/r1/result.txt) compare known stubs, stacked returns, split tables, indexed reads and alternate entries. No useful revised test remains. Zero proposed or accepted bytes. Incomplete at $085A2 and $1C888, 131086/131088 classified. No new runtime runs or toolkit issues found. [Toolkit record](toolkit-issues.md). Coordinator review pending.

## Round 1 · Coordinator rejection decision

I accept the [rejection review](redirect/r1/review.md) for pass-001. I inspected the local byte windows, vector lists, stack exceptions, word neighborhoods and comparison counts in [the primary output](redirect/r1/result.txt), the [test](redirect/r1/check.py) and the corresponding audio and fixed-bank assembly. The 33 direct and 29 vector matches show a strong convention, but they are clustered around actual callback arrays and branch exits. That convention supports a plausible return in each gap without identifying a job for either byte. It does not establish that every post-jump or repeated return byte is a separate routine.

* R1-AUDIO at physical $085A2, pair 4/5, CPU $8592. The tail transfer to TickEffects preserves the original return and the next lookup starts one byte later. Neither of the two raw matches supplies an audio command. No independent guard or stacked continuation distinguishes a stub from leftover material.
* R1-FIXED at $1C888, pair 14/15, CPU $C878. The preceding RTS already returns both palette pointers and the reset call begins after the gap. The matched words repeat in unrelated packed data. The known exit cannot also be counted as evidence of a two-byte data run.

The stack check assumes balanced ordinary calls and cannot exclude arbitrary indirect transfers. Neither the absence of sampled execution nor uncertainty about natural callers is the deciding test. Both exact one-byte claims lack a discriminating structural constraint, even allowing unreachable code and unlabeled data. No smaller proposal, improved experiment or ready lead remains. The scenario checklist includes edited visits to both finales and the boss room. It does not claim a natural victory. These are exhausted hypotheses under current evidence, with no operational blocker. No additional disassembly cycle warranted. Final editorial acceptance in progress.

## Final editorial acceptance · pass-001

[Audit](../commentary/audit.json) passed all 521 regions and 974 units with a fresh byte-identical rebuild. [Editorial handoff](../commentary/editorial-audit.md) documents bank-aware split operands, 178 direct message offsets and a title credits route newly identified from local code and packed strings. [Reading copy](../commentary/reading-after.asm) refreshed. Working map and state unchanged. No toolkit issues found. Still incomplete at $085A2 and $1C888. No new classification proposals.

## Redirect 001 continuation · pass-001

[Title credits and exits](redirect/r1-credits/review.md) confirmed from fresh start without edits. The [comparison](redirect/r1-credits/result.txt) adds 11 sampled ROM starts, now 2,517 distinct and 5,405 bytes including operands. No changes to annotations, maps, source or prior structural rejection. Zero proposed or accepted bytes. Still incomplete at $085A2 and $1C888. No new or updated lead IDs. No [toolkit issues](toolkit-issues.md) found.

## Terminal handoff · round 1 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

The displayed percentage rounds up. [Pass-001](pass-001-verification.json) is the final structural checkpoint with 29,363 code and 101,723 non-code bytes. The [lead ledger](leads.json) retains R1-AUDIO and R1-FIXED at $085A2 and $1C888. The [credits comparison](redirect/r1-credits/review.md) adds no overlapping fetch, new dispatch domain or return contract. The [review decision](redirect/r1/review.md) stands. No actionable lead or pending experiment remains. Combined sampled execution covers 2,517 starts and 5,405 bytes, including edited scenarios.

The configured release binary validated both the internal store and current map and verified the [annotated assembly](../commentary/source/game.asm) byte-identically after the [final audit](../commentary/audit.json). The coordinator checked the frozen inputs, source hashes, 131,088-byte review partition, code unit coverage and [reading copy](../commentary/reading-after.asm). [Editorial findings](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md) remain distinct from classification. No toolkit issues found. [Archive options](../archive-options.json) preserve the additional rejection and credits records. No archiving, publication or cleanup performed.

## Round 2 · Disassembly handoff · pass-002

Resumed the round 1 terminal [pass-001](pass-001-verification.json). The entire physical unknown complement was exactly `[[34210,1],[116872,1]]` (decimal offset and length), two bytes within the ten-byte limit. The user explicitly authorized only these exceptions to structural proof. Both are unlabeled generic Data of unknown meaning via map.annotate, Manual confidence 0, without execution views.

* R1-AUDIO, physical $085A2–$085A2, CPU $8592 in PRG 4/5, ID 520. The preceding audio tail jump bypasses the byte.
* R1-FIXED, physical $1C888–$1C888, CPU $C878 in fixed PRG 14/15, ID 521. The palette return precedes it and the reset call follows it.

Both could be separate RTS stubs or leftover material. The [prior review](redirect/r1/review.md) and blocked [lead hypotheses](leads.json) stand. No new research, runtime observations or reachability claims. All 519 earlier regions are unchanged.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This count applies the authorized exceptions. Independent structural evidence covers 131086 bytes (29363 code and 101723 non-code). Two Manual fallback bytes bring mapped non-code to 101725. Header 16/0 and each physical PRG bank 0–15 now 8192/0 classified/unknown. Only banks 4 and 14 gained one byte each.

[State](state.json) and [current map](../maps/current.json) validated and match the [frozen map](../maps/pass-002.json), SHA-256 e8f29c5e2b80b86b3035d868666f2acf69215772a0db4bdf60ee4f36d401a585. [Fresh checkpoint](pass-002-verification.json) rebuilt [source](../generated/pass-002/game.asm) byte-identically to the unchanged ROM. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Ready for coordinator handoff. Prior commentary and editorial review cover pass-001.

## Round 2 · Commentary handoff · pass-002

Preserved [round 1](round-1/commentary/progress.md) and reconciled [all 521 entries and 974 units](../commentary/progress.md). No deferred ranges. The [audio](../commentary/source/game.asm#L8173) and [fixed](../commentary/source/game.asm#L10954) bytes are Manual Data by exception with [unknown meaning](../commentary/uncertainties.md). No new lead IDs, evidence or toolkit issues. [Verification](../commentary/verification.json) passed byte-identically and the [reading copy](../commentary/reading-after.asm) is current. Redirect input unchanged pass-002. Final editorial acceptance pending.

## Round 2 · Redirect closure · pass-002

Confirmed [pass-002](pass-002-verification.json) matches the current map and [state](state.json) covers all 131088 bytes without gaps or overlaps. Exact unknown complement `[]`. The [prior review](redirect/r1/review.md) stands after checking [vector and word results](redirect/r1/result.txt) against the current source. The [audio jump](../commentary/source/game.asm#L8170) bypasses $085A2 ($8592 in PRG 4/5). The [palette exit and reset entry](../commentary/source/game.asm#L10951) bracket $1C888 ($C878 in fixed PRG 14/15). Neither contract distinguishes a separate return from spare material. Both remain user-authorized Manual Data of unknown meaning without a reachability claim.

[Redirect-002](leads.json) retains the two blocked hypotheses. No changed premise, new or updated lead, ready recipe or runtime replay. Zero bytes proposed or accepted in redirect. Final editorial audit and verification remain separate.

## Round 2 · Final editorial acceptance · pass-002

[Editorial review](../commentary/editorial-audit.md) complete. The [strict audit](../commentary/audit.json) passed for 521 regions and 974 units with a fresh byte-identical [rebuild](../commentary/verification.json) and refreshed [reading copy](../commentary/reading-after.asm). No deferred review. Physical $085A2 and $1C888 remain user-authorized Manual Data of unknown meaning. Classification and evidence unchanged.

## Round 2 · Terminal handoff · pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The map is complete under the explicit user exception. The [prior review](redirect/r1/review.md) and its vector, stack and byte-window checks still leave both $60 bytes ambiguous. The audio jump already transfers control and the palette helper already returns. Neither needs an extra return. The comparison with known stubs does not establish separate entries. Structural evidence covers 131086 bytes. Only decimal [34210,1] and [116872,1] are Manual generic Data by waiver, with unknown meaning. [R1-AUDIO and R1-FIXED](leads.json) remain unresolved hypotheses. No ready leads or pending phases.

The configured release binary validated the store and both current and checkpoint maps. Coordinator checks confirmed all 519 earlier regions unchanged, exact coverage including both additions, matching frozen inputs, complete code unit coverage and matching [audit](../commentary/audit.json) and [source verification](../commentary/verification.json) hashes. Both [checkpoint](pass-002-verification.json) and [annotated source](../commentary/source/game.asm) rebuilt byte-identically. The [reading copy](../commentary/reading-after.asm) matches the expanded source. [No toolkit issues found](toolkit-issues.md).

[Archive options](../archive-options.json) retain the exception, prototype profile, prior final commentary and redirect records. All 19 Markdown files were accounted for under the document-selection contract. Only three superseded copies of worker instructions were explicitly omitted. The NES game was unreleased, so no US release year is given. See [publication evidence](gameplay.md#publication-status). No archive, publication or cleanup performed.
