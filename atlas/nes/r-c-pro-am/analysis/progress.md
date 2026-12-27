# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly started

Input is the initialized workspace with no prior checkpoint or leads. Baseline pending.

## Round 1 · Disassembly handoff · incomplete

ROM classification: 99.99% (65548 / 65552 bytes classified; 4 bytes unknown).

| Physical | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 5704 | 2485 | 3 |
| PRG 1 | 6837 | 1355 | 0 |
| PRG 2 | 3237 | 4954 | 1 |
| PRG 3 | 37 | 8155 | 0 |
| PRG 4 | 860 | 7332 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 30 | 8162 | 0 |

16,705 code bytes and 48,843 other classified bytes. All 498 regions have evidence. Physical starts 3,714 natural plus 1,076 artificial only, 10,180 observed instruction bytes in total. [Scenarios](scenarios.json) cover level 1, edited races 13 and 24, trophy room, rollover to 25, Game Over and name registration. Trace aggregates had zero drops. No incoming leads. [Investigation](investigation.md) documents dispatch and bank evidence and the two open questions at file 0033C..0033E and 048FB, both window [0,1,2,3]. Review complete generated source in commentary, then investigate the possible audio-reset preamble and isolated return in redirect. Editorial review pending.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. Internal [state](state.json) validated and exported to [current](../maps/current.json), frozen [map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm). [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

## Round 1 · Commentary started

Input pass-001, no lead IDs. Review all classified source and mark both gaps.

## Round 1 · Commentary handoff · pass-001

Current-source review complete across 500 regions and 455 distinct units in [review](../commentary/review.json). [Source](../commentary/source/game.asm), [fresh byte-identical rebuild](../commentary/verification.json), [reading copy](../commentary/reading-after.asm) and [handoff](../commentary/progress.md) ready. No classified source deferred. The two [redirect questions](../commentary/uncertainties.md) remain at file $33C–$33E and $48FB in [0,1,2,3]. Check alternate sound reset and collision return contracts. Classification and execution coverage unchanged. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · Redirect started

Input pass-001 and current commentary. No incoming lead IDs.

## Round 1 · Redirect handoff · pass-001

[Exact residuals and review](redirect/r001-contracts/review.md) from internal state. Classification unchanged at 65,548 / 65,552, 16,705 code, 48,843 other, four unknown. [Leads](leads.json) added R001-audio ready for three Static code bytes at file $033C–$033E, zero accepted pending disassembly. Repeated transition call and score/voice contracts distinguish the preamble from a coincidental pointer. R001-contact blocked at file $48FB after guard and carry comparison. Both in [0,1,2,3]. [Additional artificial scenarios](scenarios.json) confirmed firing and the full-set vehicle upgrade, no residual starts in traced intervals. No separate ending identified. No additional promising avenues pending. Fidelity and editorial gates unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · Disassembly started

Input pass-001 with R001-audio ready and R001-contact retained for review.

## Round 2 · Disassembly handoff · pass-002 · incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

| Physical | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 5707 | 2485 | 0 |
| PRG 1 | 6837 | 1355 | 0 |
| PRG 2 | 3237 | 4954 | 1 |
| PRG 3 | 37 | 8155 | 0 |
| PRG 4 | 860 | 7332 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 30 | 8162 | 0 |

16,708 code bytes and 48,843 other classified bytes. All 499 regions have evidence. Prior regions unchanged. [Lead outcomes](leads.json) and [independent decode](r2/verify.log) from [pass-001 check](r2/verify.py). File offsets include header. Both candidates use game slots [0,1,2,3].

R001-audio verified Static at file $033C–$033E, CPU $832C. One JSR fits between observed boundaries 13 and 14. Nine matching reset calls include seven after $A806. The reset loops over Y = 0,4,8,12, clearing the voice tested at $830C. Its RTS restores the dispatch stack with no bank switch. At $832F the ranking call initializes Y, count, A and carry before comparing unaffected page-three scores. This state relationship and repeated screen operation favor code over an isolated tag and pointer. The sole $832C operand at graphics $824C reads the other window [4,5,6,7], base file $833C. Both game routes bypass the preamble. Entry remains unconfirmed. All connected routines already classified.

R001-contact remains blocked at file $48FB, CPU $C8EB. [Comparison](redirect/r001-contracts/check.log), [walk](r1/walk.txt#L6674) and [rejection review](redirect/r001-contracts/review.md) stand. The matching $C864 suffix has a branch to its RTS, $C890 jumps without one, and $C8DF transfers unconditionally. The byte does not set the carry result of a contact test. A leftover return and a spare byte remain plausible. Reopen for independent evidence of an unguarded return convention, alternate entry or non-code structure.

Reused [scenarios](scenarios.json) covering levels 1, 13, 24, weapons, upgrade, trophies, rollover, Game Over and registration. No distinct ending identified or productive new route. No fresh state edits or execution claims. Pass-001 measured 3,714 natural and 1,076 additional artificial starts spanning 10,180 bytes. Redirect traces did not establish either entry.

Internal [state](state.json) and [export](../maps/current.json) validated, identical to [frozen map](../maps/pass-002.json). [Generated source](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). Review the new source in commentary and retain the contact question for redirect. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · Commentary started

Input pass-002. Carry prior review with R001-audio change, R001-contact unresolved.

## Round 2 · Commentary handoff · pass-002

[Previous commentary](round-1/commentary/progress.md) preserved. [Current handoff](../commentary/progress.md) covers all 500 entries and 455 distinct units across both windows. R001-audio is a static reset before ranking with entry unconfirmed. Clarified pickup guards, ammunition cap and screen delay. No classified source deferred. [Fresh byte-identical verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) complete. Classification unchanged at 65,551 / 65,552. [R001-contact](../commentary/uncertainties.md) remains unknown at file $48FB, CPU $C8EB in [0,1,2,3]. Redirect should assess whether any independent constraint distinguishes a vestigial return from a spare byte. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · Redirect started

Input pass-002 with verified current commentary. Review remaining R001-contact on updated evidence.

## Round 2 · Redirect handoff · pass-002 · incomplete

[Exact complement and rejection review](redirect/r002-contact/review.md) and [lead history](leads.json) updated. No ready leads, zero bytes proposed or accepted. 65,551 / 65,552 classified with one unknown at file $48FB, CPU $C8EB [0,1,2,3]. R001-contact remains blocked. The per-slot protection effect differs from the family-guarded shared benefits. No distinguishing return contract, indexed data reference or alignment pattern. Prior progression and rollover evidence reused. No productive next experiment identified. Coordinator review pending. Editorial audit pending. No toolkit issues found.

## Round 2 · Terminal incomplete handoff · pass-002

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Rounding masks the single unknown. The pass-002 bank table above remains current. Both the internal store and portable NES map passed validation. The [checkpoint](pass-002-verification.json) and [final editorial audit](../commentary/audit.json) verified byte-identical rebuilds. [Annotated source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [review](../commentary/editorial-audit.md) and [lead history](leads.json) are current. No toolkit issues found. See [report](toolkit-issues.md).

Coordinator reviewed [first comparison](redirect/r001-contracts/review.md) and [narrowed rejection](redirect/r002-contact/review.md), reproduced the latter's check.log and checked the physical listing and source. R001-audio is verified static, with nine matching calls and a specific effect on the tested channel. R001-contact remains unresolved. File $48FB is $60 at CPU $C8EB in PRG 2, slots [0,1,2,3]. Record 7's per-car effect explains an unguarded transfer. Records 6 and 8 return early on failed checks and end in jumps, so even first-class responses have no obligatory trailing return. The similar $C868 and $C8DB tails have branches to their returns. The following CLC/RTS supplies its own result. These facts leave a vestigial return possible without distinguishing it from a spare byte. The three candidate absolute operands within indexing distance are all control transfers. The mixed exit alignments and uniform FF gateway fills offer no positive data pattern. No live caller is required for static classification. A forced RTS would behave identically under both interpretations.

No ready leads or outstanding productive experiments. The [progression checklist](scenarios.json) includes course 24 rollover, weapons and upgrades. No separate ending identified. Reopen on a supported computed reference, independent unguarded exit convention or data layout that discriminates the byte. This ends investigation under the rejection policy with ROM classification incomplete. No archive or publication performed.

## Round 3 · Disassembly handoff · pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

This total uses the explicit user batch exception. Structural evidence supports 65,551 bytes. The remaining byte has a user-authorized generic Data designation with unknown meaning, Manual provenance and zero structural confidence. Before annotation the internal state matched both current and frozen pass-002 maps. The entire physical complement was `[[18683,1]]`, within the ten-byte limit. Region 500 alone was added using map.annotate at [18683,18684), file $48FB, PRG 2, CPU $C8EB in slots [0,1,2,3]. All 499 earlier regions were preserved.

[R001-contact](redirect/r002-contact/review.md) remains ambiguous. The preceding unconditional transfer and separate following CLC/RTS leave both a vestigial return and a spare byte plausible. Authorization resolves map treatment only. [Lead history](leads.json) stands. No new research or execution. [Prior scenarios](scenarios.json) measured 3,714 natural and 1,076 additional artificial instruction starts spanning 10,180 bytes.

| Physical bank | Code | Other including Manual | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 5707 | 2485 | 0 |
| PRG 1 | 6837 | 1355 | 0 |
| PRG 2 | 3237 | 4955 | 0 |
| PRG 3 | 37 | 8155 | 0 |
| PRG 4 | 860 | 7332 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 30 | 8162 | 0 |
| Total | 16708 | 48844 | 0 |

All 500 annotations have a recorded basis. [Internal state](state.json) and [export](../maps/current.json) validated and match the [checkpoint map](../maps/pass-003.json). [Generated assembly](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json) with input hash unchanged. Current-source editorial review remains separate. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · Commentary started

Input pass-003. Reconcile the single Manual Data change for R001-contact with the reviewed pass-002 source. Preserve all prior work.

## Round 3 · Commentary and final editorial handoff · pass-003

Preserved [pass-002 commentary](round-2/commentary/) and checked the [single changed boundary and full inventory](r3/carry.py). All 500 regions and 677 fragments of 455 distinct units reviewed with no deferred ranges. [GrantProtection and UnresolvedContactByte](../commentary/source/game.asm#L10581) distinguish the per-slot timer, unconditional transfer and Manual Data exception. File $48FB retains [unknown meaning](../commentary/uncertainties.md) with no new structural or execution evidence.

[Editorial review](../commentary/editorial-audit.md) complete. [Strict audit](../commentary/audit.json) passed with a fresh byte-identical rebuild. [Reading copy](../commentary/reading-after.asm) refreshed and checked against source. No toolkit issues found.

## Round 3 · Redirect closure started

Input pass-003 with accepted commentary. Check disposition only under the batch exception and reuse the completed rejection review.

## Round 3 · Redirect closed · pass-003

Verified [pass-003](../maps/pass-003.json) matches [current](../maps/current.json) byte for byte. Sorting the 500 regions by physical offset confirmed contiguous coverage of [0, 65552) without overlap. Unknown complement `[]`. [Commentary verification](../commentary/verification.json) and [editorial audit](../commentary/audit.json) passed.

The [round 2 rejection review](redirect/r002-contact/review.md) still applies. R001-contact at file $48FB remains ambiguous between a vestigial RTS and a spare byte. The [user exception](manual-fallback.md) covers only that byte as Manual Data with zero structural confidence. No new execution evidence, actionable leads or proposed changes.

## Round 3 · Terminal handoff under user exception · pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The map is complete under the explicit batch exception. The [fallback record](manual-fallback.md) separates 65,551 structurally supported bytes from one Manual Data byte at decimal [[18683,1]]. The original role is still unknown. The [prior rejection review](redirect/r002-contact/review.md), transfer listing and guard comparisons support keeping both interpretations open. No new evidence changes that assessment or the [lead history](leads.json). No new execution claims.

Coordinator checked the internal state, exported map and frozen commentary inputs against [pass-003](../maps/pass-003.json). Both validators passed. The [checkpoint](pass-003-verification.json) and [editorial audit](../commentary/audit.json) rebuilt byte-identically. The [review](../commentary/review.json) matches all 500 map regions and its 677 unit records cover all 65,552 bytes. The [reading copy](../commentary/reading-after.asm) matches the [annotated source](../commentary/source/game.asm). See [final review](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md).

The [document selection](../archive-options.json) retains the fallback, both redirect reviews and prior commentary conclusions. All 27 Markdown files in analysis and commentary are accounted for under the toolkit selection rules. The seven omissions are copied instructions and a duplicate round 1 count table. The [game metadata sources](gameplay.md) support the retained title and release year. No archive, cleanup or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
