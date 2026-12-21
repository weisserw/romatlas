# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Initial empty store, no input checkpoint or lead IDs. Baseline pending.

### Pass 001 · incomplete

No incoming lead IDs. [Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) both verified byte-identical. Internal state validated and saved to [state.json](state.json), exported to [current](../maps/current.json), checkpoint [pass-001](../maps/pass-001.json) SHA256 1c92ae721f6a0c1e5f68edb744505642940599323d6c098f568323b83f3abd7c. [Source](../generated/pass-001/game.asm). Evidence on all 1970 regions. 63014 code bytes, 199142 non-code, including header and CHR. Commentary still pending. No blockers from toolkit, no toolkit issues found, see [report](toolkit-issues.md).

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

|Physical unit|Code|Data incl. images and text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 00|6715|1476|1|
|PRG 01|5625|2566|1|
|PRG 02|5144|3048|0|
|PRG 03|5973|2219|0|
|PRG 04|5306|2885|1|
|PRG 05|3000|5192|0|
|PRG 06|6121|2071|0|
|PRG 07|3525|4667|0|
|PRG 08|5284|2907|1|
|PRG 09|0|8192|0|
|PRG 0A|0|8192|0|
|PRG 0B|2342|5850|0|
|PRG 0C|43|8149|0|
|PRG 0D|907|7285|0|
|PRG 0E|7578|614|0|
|PRG 0F|5451|2741|0|
|CHR 00|0|8192|0|
|CHR 01|0|8192|0|
|CHR 02|0|8192|0|
|CHR 03|0|8192|0|
|CHR 04|0|8192|0|
|CHR 05|0|8192|0|
|CHR 06|0|8192|0|
|CHR 07|0|8192|0|
|CHR 08|0|8192|0|
|CHR 09|0|8192|0|
|CHR 0A|0|8192|0|
|CHR 0B|0|8192|0|
|CHR 0C|0|8192|0|
|CHR 0D|0|8192|0|
|CHR 0E|0|8192|0|
|CHR 0F|0|8192|0|

Rounded percentage does not resolve four singleton gaps. Physical offsets 0064E, 03579, 091C8 and 10261 (bank 0:A63E, 1:B569, 4:B1B8, 8:A251) each contain 60. Three follow RTS and the last follows a JMP over it. No independent entry established. Plausible extra returns, alignment or marker bytes remain ambiguous. Redirect should inspect synthetic return addresses, pointer and branch aliases and compare common tail structures across object handlers. No broad input replay needed unless a selector emerges.

[Scenarios](scenarios.json), [route notation](p1/README.md), [gameplay](gameplay.md). Sampled 6418 ROM opcode positions covering 12876 bytes, including 1955 positions without edits. Map Observed covers 11717 bytes before additional terminal checks. Garden, password diary, Fruit Land, Special Game, Wizard King battle, aftermath dialogue and all-clear score/thank-you sampled. Later visits use artificial state. Sound test and full credits not verified. Title edits overwritten, mid-scene skip lacked dependent state, fresh object-list variant verified terminal. Additional captures confirmed code already structurally mapped.

[Scan](p1/scan.py), [contracts](p1/more.py), [annotation logic](p1/build.py). MMC3 [0,1,14,15] reset FFD0 and IRQ same, NMI C190. Reset analysis.discover_context static-only returned 15 candidates through 8000 store. FFF0 jumps C111. Expanded direct paths from fixed service jumps, samples and contract roots. F200/F203 select 8000/A000 with register 6/7. Views witness instruction storage, unrelated slot values are not guaranteed across calls. FA8E stacks bank and target-minus-one triples. D84B masks selector to eight and consumes 16 inline bytes. D155 consumes object IDs and D22F pairs into A000 vectors with synthetic D181 return. ID 3E special case uses 84BB in bank 11 with object setup at 84AC. F750/F764/F8FB use DE25/DE37 variable screen parameters. F939/F977/F993/F9C3 use counted or terminated inline operands. Bank 6 8797 clear dispatch and 9873 ending text. Conflicts from naive fallthrough removed before annotation. No remaining odd opcodes or overlaps. Static contracts do not assert natural entry.

Reviewed [gaps](p1/gaps.py), indexed references and [candidate runs](p1/runs.py) for embedded instructions and repeated structures. Split out code including 7:8B81 scroll writer and 11:84BB state graph. Repeating object records, packed board streams, pointer runs, audio periods, screen resources, uniform zeros and bounded operands classified as data without inferring complete schemas. F1A0 addresses FBC8 records. FA83 template copied to RAM is stored data, RAM execution kept separate. CHR Image reflects physical PPU storage. Recheck if new control evidence conflicts. Toolkit and input untouched.

## Round 1 · commentary in progress

Input pass-001 verified. No lead IDs produced by disassembly. Four unresolved bytes as above.

### Pass 001 · commentary handoff

[Current-source review](../commentary/progress.md) spans all 1,974 entries and 2,610 units. [Verification](../commentary/verification.json) byte-identical with [refreshed reading copy](../commentary/reading-after.asm). No structural or scenario changes. Four singleton gaps and the suggested return/selector checks remain in [uncertainties](../commentary/uncertainties.md). No toolkit issues found, see [report](toolkit-issues.md). Final editorial audit pending.

### Pass 001 · commentary follow-up

Corrected generic routine summaries and shared branch names across all affected banks after the initial review. [Revised inventory and handoff](../commentary/progress.md), [new byte-identical verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) supersede the earlier listing. Same four unknowns, no map changes and no toolkit issues found.

## Round 1 · redirect in progress

Input pass-001, revised commentary e281a42c, no lead IDs consumed or produced by commentary. Investigate four isolated bytes and any connected questions.

### Round 1 · redirect r01-tails · incomplete

Pass-001, revised commentary e281a42c. [Rejection review and exact complement](redirect/r01-tails/review.md), [results](redirect/r01-tails/results.txt), [leads](leads.json). No incoming IDs. Added four blocked IDs r01-tail-0064e, -03579, -091c8 and -10261, none ready. No proposal or accepted change. 262156/262160 classified. Four isolated $60 bytes remain ambiguous after bank, synthetic return and comparison checks. Added [ceremony and dialogue visits](scenarios.json), final optional capture interrupted. No further structural experiment supported. No toolkit issues found, see [report](toolkit-issues.md). Existing checkpoint and commentary verification unchanged. Coordinator review pending.

### Coordinator rejection review and final acceptance pending

I reran [check.py](redirect/r01-tails/check.py) and compared the output with [results](redirect/r01-tails/results.txt), then inspected the [review](redirect/r01-tails/review.md) against the actual source and bytes. SpawnPlayerEffect finishes its own stores and returns before the first gap. CheckStyleLatch at physical 01579 explains the bank-zero B569 transfers, with the different bank-one motion routine returning at B568. DispatchEight stacks a stored address and returns one beyond it, so the two B1B8 entries reach SpawnSecondEncounterActor. At 0983C the apparent 91B8 words straddle consecutive B8xx values, as confirmed in the byte stream starting at 0982B. SkipStageReturn at A24E is selected as a trampoline. The other four one-byte skips have separate, independently targeted exits. Their pattern makes an extra return plausible here, but does not distinguish a redundant instruction from a separator. None of the four has a separate supported stub contract or a discriminating non-code pattern. No further splitting is possible. This conclusion allows static evidence and does not require execution.

Accepted the four unresolved lead outcomes for this checkpoint. No ready IDs, changed premise or pending discriminating test. A later optional cinematic sample stopped after the ceremony. Already reached Special and all-clear separately, and later dialogue has no identified path to these bytes. Retain the replay recipe without inferring credits. No structural blocker prevents handoff. Final editorial acceptance in progress on unchanged pass-001.

### Round 1 · final editorial acceptance

[Review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) accepted 1,974 regions and 2,610 units. Byte-identical verification passed and the [reading copy](../commentary/reading-after.asm) was refreshed. Corrected the RAM $010E interpretation to the per-interrupt video conversion limit plus one. Lines 37357–37386 explain the predecrement. Current assembly calls the former SkipStageReturn jump JumpToStageReady. The map and four unresolved bytes are unchanged. No toolkit issues found, see [report](toolkit-issues.md).

## Round 1 · terminal incomplete handoff

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

The coordinator workflow ends with [pass-001](pass-001-verification.json). Physical 0064E, 03579, 091C8 and 10261 remain unknown. Each has its own unresolved r01-tail ID in [leads](leads.json). No supported next structural step remains after [rejection review](redirect/r01-tails/review.md). The [per-bank breakdown above](#pass-001--incomplete) is unchanged. The 35 [scenario records](scenarios.json) include 24 visits and 11 attempts. Physical instruction samples across scenarios total 6,429 distinct starts, including 1,955 without edits. Later confirmations leave original provenance intact. Full credits and natural completion unverified.

Both configured store and map validations returned ok. Internal, exported, checkpoint, frozen and source maps match. The [audit](../commentary/audit.json) and [verification](../commentary/verification.json) match current source hashes and the original ROM. Checked reading copy expansion and complete reviewed interval coverage. See [editorial findings](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md). No toolkit issues found in this round, see [report](toolkit-issues.md).

[Archive options](../archive-options.json) account for all seven additional Markdown files. Five preserve the replay and commentary methods, research plans and rejection review. The other two are verbatim pass summaries already embedded here and in the investigation ledger. Local evidence retained. No archive, cleanup or publication performed.

## Round 2 · disassembly pass-002 · handoff to commentary

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Resumed terminal pass-001. Independently computed the unknown complement of [state](state.json) and [export](../maps/current.json) before editing. Both matched pass-001 and yielded exactly four physical decimal [offset,length] pairs `[[1614,1],[13689,1],[37320,1],[66145,1]]`, within the ten-byte cap. The user authorized a batch fallback only for these four bytes, waiving further research and structural proof. Each $60 has unknown meaning and could be an RTS or a separator. Applied map.annotate as unlabeled Data with Manual provenance and zero confidence in the structural inference. The [prior review](redirect/r01-tails/review.md) and [blocked leads](leads.json) r01-tail-0064e, -03579, -091c8 and -10261 remain valid historical findings. No leads reopened or produced. No reachability claim or new execution. Prior 6,429 sampled instruction starts include 1,955 without edits.

All 1,970 prior regions unchanged. IDs 1971–1974 document the exception, giving 1,974 annotated regions, 63,014 code bytes and 199,146 data bytes including header, text and CHR. [Pass-001 bank counts](#pass-001--incomplete) carry forward except these rows.

|Physical unit|Code|Data|Unknown|
|---|---:|---:|---:|
|PRG 00|6715|1477|0|
|PRG 01|5625|2567|0|
|PRG 04|5306|2886|0|
|PRG 08|5284|2908|0|

Internal and exported validation passed. State, export and [pass-002](../maps/pass-002.json) match SHA256 45a6e271a3b56ab568fae771482afa44c4e2390e23078fed5e74b24a8cc1b849. [Rebuilt source](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) to the unchanged input. Classification complete under the explicit exception. Commentary review pending for pass-002. [No toolkit issues found](toolkit-issues.md).

### Round 2 · commentary handoff

[Current-source review](../commentary/progress.md) covered all 1,974 regions and 2,610 units on unchanged pass-002. No new leads or deferred units. [Byte-identical verification](../commentary/verification.json) matches the ROM and both source hashes. [Reading copy](../commentary/reading-after.asm) refreshed.

### Round 2 · redirect closure r02-closure

[Pass-002](../maps/pass-002.json) matches the current export. Verified contiguous coverage of 262,160 bytes with zero gaps. Only IDs 1971–1974 received the authorized Manual Data fallback. The [accepted review](redirect/r01-tails/review.md) still applies to r01-tail-0064e, r01-tail-03579, r01-tail-091c8 and r01-tail-10261. The waiver supplies no new evidence distinguishing RTS from separator or establishing reachability. Preserved all four blocked outcomes in [lead history](leads.json). No IDs added, updated or ready, no new proposals or accepted bytes in redirect. Return to coordinator for final editorial acceptance.

## Round 2 · terminal handoff under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) is the final checkpoint. There are 262,156 evidence-backed bytes and four [user-authorized Manual Data bytes](manual-fallback.md). The physical decimal pairs are `[[1614,1],[13689,1],[37320,1],[66145,1]]`. The distinction between a separate RTS and a separator remains unresolved for each. No lead consumed or produced by final acceptance. Prior reachability limitations stand.

Both configured validations passed. The saved state, exported map, checkpoint, generated mapping and commentary maps agree. Matched all 1,974 reviewed regions in physical order and checked all 2,610 unit intervals through EOF. [Editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed. Fresh [verification](../commentary/verification.json) reproduced the original ROM and the source hashes match. Checked the [reading copy](../commentary/reading-after.asm) against the expanded source. No toolkit issues found in round 2, see [report](toolkit-issues.md).

[Archive options](../archive-options.json) retain nine additional documents, including the exception and the earlier commentary handoffs. The five omissions are two duplicate pass summaries and three superseded instruction files. All 14 additional Markdown paths are accounted for under the archive selection rules. No archive, cleanup or publication performed.
