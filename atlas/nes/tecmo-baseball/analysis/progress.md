# Pass 001 • incomplete

ROM classification: 93.36% (122381 / 131088 bytes classified; 8707 bytes unknown).

[Internal map](state.json) has 46,391 code and 75,990 data bytes including the 16-byte header. All 333 regions have Static evidence. No commentary review yet. [Exact gaps](p1/unknown.json) exclude raw fallback. [Scenarios](scenarios.json) cover selection, strike, All-Star, artificial pitching and fielding, ninth-inning result, seventh win, game over and title return. Accepted sampled fetches span 1,369 physical opcodes or 2,834 instruction bytes, including 1,962 bytes in natural samples. No lead IDs pending on entry. See [ledger and redirect questions](investigation.md), [gameplay](gameplay.md), [toolkit issues](toolkit-issues.md) NES-01 for silent ignored singular input.

| Physical 8 KiB | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8144 | 48 |
| 2 | 0 | 8192 | 0 |
| 3 | 452 | 6908 | 832 |
| 4 | 5631 | 2559 | 2 |
| 5 | 4485 | 3581 | 126 |
| 6 | 6847 | 1216 | 129 |
| 7 | 1680 | 2702 | 3810 |
| 8 | 5588 | 2580 | 24 |
| 9 | 0 | 4626 | 3566 |
| 10 | 6664 | 1502 | 26 |
| 11 | 6634 | 1510 | 48 |
| 12 | 3299 | 4869 | 24 |
| 13 | 1204 | 6940 | 48 |
| 14 | 3883 | 4309 | 0 |
| 15 | 24 | 8144 | 24 |

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) rebuilt byte-identically, SHA-256 b319f1e86f626c90a122388f3d807c26d87d2cf7c9f1b358dc00289ec0aa571b. Internal map.validate OK, [current export](../maps/current.json), [frozen map](../maps/pass-001.json) validated and [source](../generated/pass-001/game.asm) generated. Next review code, especially dispatch boundaries, then investigate repeated page tails. No ROM edits.

## Round 1 · commentary started

Disassembly ran from initialization via baseline to pass-001 with no lead IDs consumed or produced. Percentage reported before commentary. NES-01 is a suspected documentation bug with a working input recipe. Coordinator checked the PRG CRC32 AD12A34F against the [US cartridge listing](https://gamehacking.org/game/31102). [Giant Bomb](https://wiki-origin.giantbomb.com/wiki/Games/Tecmo_Baseball) lists the 1989 US NES release. [Computer Entertainer](https://upload.wikimedia.org/wikipedia/commons/2/26/Computer_Entertainer_7-12.pdf#page=12) describes the outfield view and base runner displays.

## Round 1 · commentary handoff

[Current-source review](../commentary/progress.md) covers all 333 classified regions plus boundary notes on 25 unknown intervals. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Examples include [game results](../commentary/source/game.asm#L5634), [flight](../commentary/source/game.asm#L13497), [field strip construction](../commentary/source/game.asm#L16312), [runner regions](../commentary/source/game.asm#L30275) and [sound events](../commentary/source/game.asm#L28037). Classification remains 93.36%. [Redirect questions](../commentary/uncertainties.md) include a 55-byte match at the end of the copied field data. No final editorial audit.

## Round 1 · redirect started

Accepted pass-001 commentary after reading the result branches, map strip decoder, sound token logic and coordinate comparisons. The repair distinguishes the palette shifts and shared rest/bias destinations, aligns the step note with the actual increment and corrects the saved borrow interpretation. Rechecked source hash against verification. No lead IDs changed in commentary. Redirect starts from 25 gaps and the linked questions.

## Round 1 · redirect handoff

[Attempt r1-copies](redirect/r1-copies/handoff.md) compared the [exact residual](redirect/r1-copies/results.txt) at pass-001 with dispatch, operand, serial and transfer contracts. [Six ready IDs](leads.json) R1-field, R1-results, R1-selection, R1-transfer, R1-message and R1-reset propose 8,703 unique bytes. No classifications changed. Still 122,381/131,088 classified (93.36%), 8,707 unknown. Four isolated bytes without proposals at 37400, 50715, 82210 and 84243. Next independent disassembly review. No new toolkit findings, NES-01 suspected documentation issue remains unblocked.

## Round 2 · disassembly started

Input pass-001, six R1 leads above. Preserve verified commentary for carry-forward.

## Pass 002 · incomplete

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).

51,707 code and 79,377 data including the separate 16-byte header. The percentage rounds up. All 426 regions have Static evidence. Preserved all 333 earlier regions and accepted 93 additions from [six verified leads](leads.json), +8,703 bytes. No new execution claims. Reused [broad gameplay](scenarios.json) through artificial series victory and title return. Accepted samples unchanged at 1,369 opcodes covering 2,834 bytes including 1,962 natural. No remaining progression obstacle tied to a gap. Replaying other controller modes or forcing lone opcodes would not distinguish the candidate roles.

[Validation and counts](p2/results.txt) • [frozen map](../maps/pass-002.json) identical to [internal state](state.json) and [current export](../maps/current.json) • [verified source](../generated/pass-002/game.asm) • [byte-identical report](pass-002-verification.json), ROM SHA-256 b319f1e86f626c90a122388f3d807c26d87d2cf7c9f1b358dc00289ec0aa571b. [Toolkit issues](toolkit-issues.md) has one suspected documentation bug NES-01, workaround available, no blocker or new findings.

| Physical 8 KiB | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 48 | 8144 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 500 | 7692 | 0 |
| 4 | 5632 | 2559 | 1 |
| 5 | 4563 | 3629 | 0 |
| 6 | 6928 | 1263 | 1 |
| 7 | 4138 | 4054 | 0 |
| 8 | 5612 | 2580 | 0 |
| 9 | 2410 | 5782 | 0 |
| 10 | 6688 | 1502 | 2 |
| 11 | 6682 | 1510 | 0 |
| 12 | 3323 | 4869 | 0 |
| 13 | 1252 | 6940 | 0 |
| 14 | 3883 | 4309 | 0 |
| 15 | 48 | 8144 | 0 |

[Lead outcomes and boundaries](investigation.md#pass-002--incomplete) cover R1-field, R1-results, R1-selection, R1-transfer, R1-message and R1-reset. All verified structurally. Next review pass-002 against existing commentary, particularly copied references, $C843, split selection word and mapper transitions. Previous reading copy retained unchanged. No pass-002 editorial review yet.

[Seam checks](p2/seams.txt) from [script](p2/seams.py) leave four singletons by file offset and page. 37400 (2 $9208), 50715 (3 $860B) and 84243 (5 $8903) follow JSR/RTS with another $60. The two page 6 parallels are near copies of one another with direct callers to the second RTS. No common dispatch layout here. A redundant function exit and a leftover byte both fit. 82210 (5 $8112) is $EA between terminal JMP and explicitly targeted $8113. Alignment intent and alternate entry unresolved. No local/fixed word including return-minus-one, direct high alias call or supported index identifies these. Nearby indexed bases on pages 2 and 3 require indices well beyond the adjacent tables. No basis for declaring generic data or inferring execution. Revisit with independent layout or entry evidence.

## Round 2 · commentary started

Input pass-002, percentage reported with four unknowns. Carry forward pass-001 edits and review where supported.

## Round 2 · commentary accepted, redirect started

[Pass-002 commentary](../commentary/progress.md) covers 430 entries including four unknown boundaries. Reviewed copied tag detection from bounds through runner selection, signed distance branches, the changed message call and MMC1 bank change at the fifth write. [Verification](../commentary/verification.json) matches current source, baseline and state match pass-002. No leads consumed or produced. Redirect resumes from the [remaining alternatives](../commentary/uncertainties.md).

## Round 2 · redirect handoff

[Attempt r2-exits](redirect/r2-exits/handoff.md) on verified pass-002 extended seam checks with [terminal controls, adjacent bytes on other pages, NOP entry targets, indirect jumps and exact contact windows](redirect/r2-exits/results.txt). No recurring redundant exit slot, skipped NOP separator convention or bounded data extension identified. 131084/131088 classified, unknown singletons 37400, 50715, 82210 and 84243. Zero proposals or acceptances, [empty lead delta](leads.json). No new toolkit findings. Incomplete pending coordinator rejection review.

## Round 2 · terminal incomplete handoff

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).

The displayed percentage rounds up. Pass-002 remains structurally incomplete. The 51,707 code and 79,377 data bytes include no raw fallback. The [six R1 outcomes](leads.json) are verified and round two produced no new proposal. No investigation is blocked. Reopen if new evidence distinguishes the roles below.

### Coordinator rejection review

I reproduced [the primary comparisons](redirect/r2-exits/results.txt) and checked the [review](redirect/r2-exits/handoff.md) against the [earlier word and index checks](p2/seams.txt), actual instructions, neighboring data and bank views. A missing caller alone would not rule out a static routine. Unlike the repeated menu dispatch slot, none of the three extra returns occupies an independently established handler slot. The two audio examples have their own calls and closely related bodies. They establish that paired returns can be code, without distinguishing a spare stub from a remnant in these three different settings.

* File 37400, page 2 at $9208. Printing the two names already returns once. The equivalent printing sequence needs only one exit, and league setup starts after the spare byte.
* File 50715, page 3 at $860B. The low-exclusive, high-inclusive horizontal test and subtraction of low plus one constrain both orientation indices to 0 through 15. The two overlapping windows therefore begin strictly after this byte. This rejects an extension of the band table and leaves the second return versus residual byte unresolved. The [pose correction](../commentary/editorial-audit.md) occurs after indexing and does not change this constraint.
* File 84243, page 5 at $8903. Both catch paths already share the preceding return. Page four matches only the byte, without matching either flank. The pickup entry follows it.
* File 82210, page 5 at $8112. The six jump slots end immediately before the byte. The first targets the next instruction. Other NOP-prefixed handlers in these slots target their NOPs. This rules out timing on the known path, while a skipped prefix or isolated spacing both remain plausible.

Each gap is a single byte. No independent generic data pattern, bank transition, or justified new test emerged. [Progression](scenarios.json) reached the series ending and title via recorded RAM edits. Remaining control variants offer no new milestone or connection to these gaps. No natural series completion claimed.

### Acceptance

[Pass-002](pass-002-verification.json) and [final commentary](../commentary/verification.json) rebuilt byte-identically. Both current map validations passed. [Editorial audit](../commentary/audit.json) covers 430 entries and 1,574 units, including separate notes for all four unknowns in the [reading copy](../commentary/reading-after.asm). See [source review](../commentary/progress.md), [uncertainties](../commentary/uncertainties.md) and [toolkit report](toolkit-issues.md). NES-01 remains one suspected documentation issue with a working input convention. The [archive selection](../archive-options.json) keeps both redirect plans and handoffs and prior commentary conclusions. Only redundant historical instruction copies are marked for omission. No archive, cleanup or publication performed at handoff.

## Pass 003 · disassembly handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Before editing, the [pass-002 report](pass-002-verification.json), frozen map, internal state, export and ROM hashes matched. The exact complement was four one-byte gaps, within the ten-byte limit. The user explicitly authorized generic Data of unknown meaning for these four physical file offsets only, waiving structural proof for them. Added Manual IDs 427–430 via map.annotate, without labels or execution views. The 0.5 confidence marks unresolved ambiguity. All 426 Static regions remain identical. All 430 regions have evidence notes. Of 79,381 data bytes including the 16-byte header, four rely solely on this exception. Code remains 51,707 bytes.

[Previous review](redirect/r2-exits/handoff.md) and [comparisons](redirect/r2-exits/results.txt) still apply. CPU aliases use effective PRG slots in ascending CPU order.

* 37400, $9208 [4,5,14,15]. Name printing already returns. A spare return and a residual byte both fit.
* 50715, $860B [6,7,14,15]. The contact test returns and the bounded bands start one byte later. Spare return versus remnant remains open.
* 82210, $8112 [10,11,14,15]. The jump selects $8113. A skipped NOP prefix and spacing both fit.
* 84243, $8903 [10,11,14,15]. Catch paths share the preceding exit. An extra return and a remnant both fit.

No lead changes. All six [R1 leads](leads.json) remain verified and r2-exits produced no proposal. Reused [gameplay](scenarios.json) through artificial victory and title return. No new execution claims or inputs. Prior samples span 1,369 opcodes and 2,834 instruction bytes, including 1,962 natural bytes.

| Physical 8 KiB | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 48 | 8144 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 500 | 7692 | 0 |
| 4 | 5632 | 2560 | 0 |
| 5 | 4563 | 3629 | 0 |
| 6 | 6928 | 1264 | 0 |
| 7 | 4138 | 4054 | 0 |
| 8 | 5612 | 2580 | 0 |
| 9 | 2410 | 5782 | 0 |
| 10 | 6688 | 1504 | 0 |
| 11 | 6682 | 1510 | 0 |
| 12 | 3323 | 4869 | 0 |
| 13 | 1252 | 6940 | 0 |
| 14 | 3883 | 4309 | 0 |
| 15 | 48 | 8144 | 0 |

Internal map.validate passed before and after edits. [Saved state](state.json), [export](../maps/current.json) and [validated checkpoint](../maps/pass-003.json) match SHA-256 c8f7a0ffab807fe2db8613d58b9f292c97db0204da9137e3c19871e665b7e758. [Generated source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json) with ROM SHA-256 b319f1e86f626c90a122388f3d807c26d87d2cf7c9f1b358dc00289ec0aa571b. [Toolkit report](toolkit-issues.md) retains NES-01, one suspected documentation issue with a buttons-array workaround. No new issue or blocker. Next review the full current source and update the four boundary notes before final editorial acceptance.

## Round 3 · commentary started

Pass-002 → pass-003 changed only the user-authorized Manual Data ranges `[[37400,1],[50715,1],[82210,1],[84243,1]]` in decimal file offset and length. The coordinator independently checked the old partition, the four additions, the unchanged prior records and checkpoint digest. Percentage reported before commentary. No leads consumed or produced.

## Round 3 · commentary accepted, redirect closure started

[Commentary](../commentary/progress.md) at pass-003 covers all 430 regions and 1,578 units. No leads consumed or produced. Checked [the reading copy](../commentary/reading-after.asm) from the contact bounds through the overlapping band windows and vertical lookup, then from action priority through control and retirement. The catch pose comparisons match the subtraction helper's equality and borrow results. Runner equality takes BPL before BEQ at the first three cuts. [Strict audit](../commentary/audit.json) and [verification](../commentary/verification.json) match current source. Redirect is limited to closure on unchanged evidence under the four-byte exception.

## Round 3 · terminal handoff under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Redirect closure](redirect/r3-closure/handoff.md) retained pass-003 as input and output. No lead IDs consumed, proposed or changed, zero bytes proposed or accepted in redirect. The [six prior leads](leads.json) remain verified. Structural evidence supports 51,707 code and 79,377 data bytes. The other four are user-authorized Manual Data with [unknown original roles](../commentary/uncertainties.md). No additional execution claim.

The coordinator revalidated both maps, compared the checkpoint image directly with the input, reran the [strict editorial audit](../commentary/audit.json) and verified all 1,578 cited unit labels and the contiguous inventory. [Source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm) agree. Both [pass-003](pass-003-verification.json) and the [commented rebuild](../commentary/verification.json) are byte-identical. The [archive options](../archive-options.json) retain the exception, NES profile, redirect records and earlier commentary conclusions. Only historical copies of worker instructions are marked for omission. No archive, publication or cleanup performed. NES-01 remains nonblocking.
