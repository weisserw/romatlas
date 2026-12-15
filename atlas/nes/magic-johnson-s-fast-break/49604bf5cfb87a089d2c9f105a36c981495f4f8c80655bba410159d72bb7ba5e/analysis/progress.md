# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly started

Input is initialized workspace 49604bf5… with no baseline or checkpoint. No incoming leads. Worker disassembly_1 owns this phase.

## Round 1 • disassembly handoff, incomplete

ROM classification: 100.00% (196617 / 196624 bytes classified; 7 bytes unknown).

Rounded percentage only. Internal state has 268 Static regions. Code 23,611 and non-code 173,006 (Data 20,825, Text 18,841, Image 132,800, Padding 540). No incoming lead IDs. No natural reachability inferred from static structures. Counts by physical 8 KiB bank follow.

|Section|Classified|Unknown|Code|
|---|---:|---:|---:|
|Header|16|0|0|
|PRG 0|8189|3|7035|
|PRG 1|8191|1|4430|
|PRG 2|8192|0|2806|
|PRG 3|8192|0|85|
|PRG 4|8192|0|2806|
|PRG 5|8192|0|85|
|PRG 6|8189|3|5883|
|PRG 7|8192|0|481|
|CHR 0–15 each|8192|0|0|

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both rebuilt byte-identically to 49604bf5cfb87a089d2c9f105a36c981495f4f8c80655bba410159d72bb7ba5e. RPC map.validate passed, [state](state.json) saved and [current](../maps/current.json) exported. Verified [map](../maps/pass-001.json) SHA256 c861f152928f552aab38e475f531abb3ac2d069d7ee4b7daffd593333bc3f255, [source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) document natural Rookie gameplay and pause, then artificial quarter advancement to overtime and both win and loss, salary, initials and title return. Sparse aggregate windows produced 2,453 unique physical ROM starts, all reconciled against instruction boundaries. No aggregate drops, detail intentionally disabled. Observed contexts [0,1,6,7] and [2,3,6,7]. No direct edits of ROM or registers. [Flow](flow1.py) and [mapping](map1.py) document static inference, not resume commands. See [investigation](investigation.md) for residuals, table contracts and overlap caveats.

Redirect questions in physical half-open hex intervals, all still unclassified. $1572–1575 (CPU $9562) SEC/BCS to $9577 loop tail after signed table, $2426–2427 ($A416) isolated RTS between JMP and taken branch target, $C22A–C22D ($C21A) apparent JMP $5000 beside callback thunk. No supported entry or data pattern established for these fragments. Revisit possible alternate entry conventions and related copies. Further routine gameplay offers little leverage here.

## Round 1 · commentary started

Input pass-001 verified. No incoming redirect leads. Seven unknown bytes remain. Full current source assigned to commentary_1.

## Round 1 · commentary handoff

[Current-source readability complete](../commentary/progress.md) on pass-001. [Review](../commentary/review.json) covers 271 entries and 728 units including the three explained Unknown intervals. [Fresh byte-identical verification](../commentary/verification.json) passed and [reading copy](../commentary/reading-after.asm) refreshed. No toolkit issues found. Classification unchanged at 196,617 of 196,624. Final editorial audit pending.

[Redirect questions](../commentary/uncertainties.md) include a concrete role correction at physical $CA9B–CB2B. The modulo-based sound label actually covers opening sprite attributes consumed by $CA41 via $CB97. The seven unknown bytes remain at $1572–1575, $2426–2427 and $C22A–C22D. No additional classified-source review backlog.

## Round 1 · redirect started

[Contract review plan](redirect/r1-contracts/plan.md) on pass-001. Testing the scan's return-state contract, guard and hook exits, plus the opening grid and related labels. No prior lead IDs.

## Round 1 · redirect handoff, incomplete

[Pass-001](../maps/pass-001.json) c861f152928f552aab38e475f531abb3ac2d069d7ee4b7daffd593333bc3f255 unchanged. [Verification](pass-001-verification.json) remains applicable. Code 23,611, non-code 173,006, unknown 7. [Review and exact ledger](redirect/r1-contracts/review.md), [leads](leads.json), attempt r1-contracts. Added R1-SCAN and R1-GRID ready. The former proposes 3 static code bytes at $1572–1575 from a preserved scan result and active-slot contract. The latter corrects $CA9B–CB2B and details related tile, attribute and palette bounds. No accepted changes in redirect. Added R1-GUARD and R1-HOOK blocked at $2426–2427 and $C22A–C22D. No independent exit contract or mapped alternate service. No updated IDs.

[Attract route](scenarios.json) reached biography, rankings, credits and automatic play without patches. [Samples](redirect/r1-contracts/attract.log) at 1601, 2002 and 2403 have 605, 817 and 545 contextual roots, no aggregate drops and detail disabled (90291, 90042, 90286 dropped). File starts $AE, $E2 and $107 identify respective hold loops. Process ended with status 143 after the frame 2803 capture during an optional extra trace, so no fourth sample claimed. Existing evidence answers the route question. No further supported experiment remains on these premises. 24 GiB free and scratch 5.2 MiB. [No toolkit issues found](toolkit-issues.md).

## Round 2 · disassembly started

Input pass-001 with R1-SCAN and R1-GRID ready for independent review. Preserve round 1 commentary until the next commentary worker freezes it.

## Round 2 · disassembly handoff, incomplete

ROM classification: 100.00% (196620 / 196624 bytes classified; 4 bytes unknown).

[Pass-002](../maps/pass-002.json) follows pass-001. RPC map.load restored the previous store. map.validate, save and export passed. [State](state.json), [current](../maps/current.json) and checkpoint match SHA256 81f51ab8baecac259c962043260268c8e0226ce4630cb558fe8e2a6cbf08cecc. Stock validation and [byte-identical rebuild](pass-002-verification.json) of [source](../generated/pass-002/game.asm) passed, ROM 49604bf5cfb87a089d2c9f105a36c981495f4f8c80655bba410159d72bb7ba5e. All 277 Static regions have evidence. Non-code includes 19,791 Data, 18,841 Text, 133,834 Image and 540 Padding.

|Physical section|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7038|1154|8192|0|
|PRG 1|4430|3761|8191|1|
|PRG 2|2806|5386|8192|0|
|PRG 3|85|8107|8192|0|
|PRG 4|2806|5386|8192|0|
|PRG 5|85|8107|8192|0|
|PRG 6|5883|2306|8189|3|
|PRG 7|481|7711|8192|0|
|CHR 0–15 each|0|8192|8192|0|
|Total|23614|173006|196620|4|

[Edits and independent checks](map2.py), [results](map2.log), [lead history](leads.json), [prior structural evidence](redirect/r1-contracts/review.md). File ranges below exclude the end. Effective slots [0,1,6,7].

* **R1-SCAN verified** · File $1572–1575, CPU $9562. The mirrored steps occupy only indices 0–9. The ordinary scan stores X at $38 and returns a hit Y with carry clear. Pair comparisons preserve both indices and scratch. SEC and BCS skip initialization to precisely $9577 DEY. Entering one byte later would restart the scan on clear carry. SEC ensures exhaustion at Y=0, where no new comparison intervenes. Checked the eleven formations and [abstract scan](redirect/r1-contracts/check.py) against the loader and pair returns. Independent width/depth model with asymmetric widths and 1,372 coordinate cases covered 32 hit sets, 48 distinct continuations and 12 final-slot hits. Inactive slot zero can return false clear carry via CPY, limiting this contract to active players. No known resume call or fetch. Retain Static unless contrary evidence appears.
* **R1-GRID verified** · Replaced seven prior regions with 15 intervals covering the same 1,313 bytes. $CB3B through $CB97 supply four X by Y rectangles and one sparse grid. $CA0F handles Y wrap. $CA41 advances both indices even over blank cells, reads $CA8B attributes only for 50 occupied cells within 63 available slots. File $CA9B–CB2B is OpeningSpriteAttributes. Eight genuine 36-byte sound tables unchanged. $E8AA–EB3E holds 660 tile indices. $EB3E–EB45 remains generic zero Data before the credit motif. The $23C0 transfer counts 64 and the fade copies 32 descending. Badge, caption and portrait loops give 7×6, 14×7 and 8×12 grids with 7/8 badge and 28/64 portrait OAM slots used. Further change needs conflicting consumer evidence.
* **R1-GUARD and R1-HOOK remain blocked**, no unchanged retry. $2426–2427 ($A416) lacks the exit convention of the [branched return comparators](redirect/r1-contracts/compare.log). The tail transfer and branch around this byte permit a spare literal or old return. $C22A–C22D ($C21A) could encode an external jump or literals. $5000 lacks onboard storage and the installed hook uses $C21D. No independent data pattern in either gap. Reopen on a discriminating stack/entry contract, matching replica or reader.

[Scenarios](scenarios.json) already cover court play, pause, artificial overtime and both outcomes, salary and title return, natural attract credits and demo. No distinct campaign or unvisited terminal route indicated. No new play or debugger edits. Deduplicating the four prior gameplay and three attract samples gives 2,843 physical ROM instruction starts across mixed natural and artificial windows. None selects the new entry. No broader reachability inferred. Commentary still on pass-001 pending full pass-002 review. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 24 GiB free, scratch 5.2 MiB.

## Round 2 · commentary started

Input pass-002. Carry forward pass-001 reviews with R1-SCAN and R1-GRID changes and related dependencies.

## Round 2 · commentary handoff

[Pass-002 readability complete](../commentary/progress.md) after preserving [round 1](round-1/commentary/). [Review](../commentary/review.json) covers all 279 entries and 735 units including both explained gaps. R1-SCAN and R1-GRID incorporated with dependent callers, bounds and preserved-state assumptions. [Fresh byte-identical verification](../commentary/verification.json) passed and [reading copy](../commentary/reading-after.asm) refreshed. No deferred classified source. Final editorial audit pending.

Classification remains 196,620 of 196,624. [Uncertainties](../commentary/uncertainties.md) include blocked R1-GUARD at $2426–2427 and R1-HOOK at $C22A–C22D. No new structural questions or scenarios. [No toolkit issues found](toolkit-issues.md). 24 GiB free and scratch 5.2 MiB.

## Round 2 · redirect started

[Neighbor and indexed read checks](redirect/r2-neighbors/plan.md) on pass-002 for R1-GUARD and R1-HOOK. R1-SCAN and R1-GRID verified.

## Round 2 · redirect handoff, incomplete

[Pass-002](../maps/pass-002.json) 81f51ab8baecac259c962043260268c8e0226ce4630cb558fe8e2a6cbf08cecc unchanged. [Reviewed commentary](../commentary/progress.md) 279 entries and 735 units, [byte-identical verification](../commentary/verification.json) current. Final editorial audit pending. Static Code 23,614, non-code 173,006, 196,620 / 196,624 classified. Zero proposed or accepted this pass. [Ledger and rejection review](redirect/r2-neighbors/review.md), [checked results](redirect/r2-neighbors/checked.log), [leads](leads.json). No new or ready IDs. Updated blocked R1-GUARD file $2426–2427 and R1-HOOK $C22A–C22D, ends excluded.

No absolute indexed base reaches either gap. The guard tail supplies no separate exit contract. The possible hook has no matching slot or onboard destination. A suffix branch lands at AdvanceScript but lacks its script state and flag contract. No independently bounded data alternative. Reopen for a discriminating service, selector, stack or reader contract. [Scenarios](scenarios.json) cover both outcomes, overtime and credits. No new runtime tests, no gameplay milestone left with a distinct supported shortcut. No toolkit issues found in [report](toolkit-issues.md). 24 GiB free and 5.2 MiB scratch.

## Coordinator rejection review · pass-002

Accepted the [round 2 review](redirect/r2-neighbors/review.md) after comparing the [indexed check](redirect/r2-neighbors/inspect_map.py), [physical neighbors](redirect/r2-neighbors/checked.log), [branch comparators](redirect/r1-contracts/compare.log), current assembly and configured MMC1 mapping. The 17 selected returns establish a common idiom. This does not settle an unselected $60. The guard jump preserves the caller's continuation and the branch targets FollowCarrier beyond the gap. A vestigial RTS and a spare byte remain indistinguishable. The actual frame callback skips $4C $00 $50. Open bus at $5000 excludes ordinary onboard storage only. Neither a separate external interface nor a format for literal bytes is supported. The overlapping BVC lands on a real script boundary but supplies neither its pointer and index state nor a reason for the overflow flag to select that path. In contrast, the accepted overlap scan has a producer of the preserved state, a flag repair and an exact loop rejoin. The indexed check cannot exclude indirect readers. Neither gap has a repeated data pattern or a layout contract comparable to the one-byte service padding. Forced entry would assume the role under test. No corrected inference or productive route remains on these premises. Proceed to final editorial acceptance with classification incomplete.

## Terminal handoff · round 2 · justified incomplete

ROM classification: 100.00% (196620 / 196624 bytes classified; 4 bytes unknown).

Rounding hides one byte at file $2426 and three at $C22A–$C22C inclusive. [Pass-002](../maps/pass-002.json) is final. The configured release binary validated the internal store and portable map. Both match the frozen commentary inputs and checkpoint hash 81f51ab8baecac259c962043260268c8e0226ce4630cb558fe8e2a6cbf08cecc. [Checkpoint verification](pass-002-verification.json) and [final editorial audit](../commentary/audit.json) confirm byte identity against the unchanged input. [Commentary](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [uncertainties](../commentary/uncertainties.md) and [verification](../commentary/verification.json) are current. All 279 review entries and 735 units were accepted. Sampled execution remains separate at 2,843 distinct physical ROM starts.

[Leads](leads.json) R1-SCAN and R1-GRID verified, R1-GUARD and R1-HOOK retained as unresolved with no actionable successor. See [final rejection review](redirect/r2-neighbors/review.md) and coordinator assessment above. No outstanding phase or pending editorial work. [No toolkit issues found](toolkit-issues.md). [Archive options](../archive-options.json) select six additional research and handoff documents and omit only three superseded instruction copies. All additional Markdown paths accounted for. No archive, publication or cleanup performed.

## Round 3 · disassembly handoff · pass-003

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

The user authorized [Manual generic Data](manual-fallback.md) only for the exact pass-002 complement, rechecked before editing. File $2426 (9254, one byte) may be an old return or literal. File $C22A–$C22C inclusive (49706, three bytes) may be an external jump or literals. Meaning remains unknown. [R1-GUARD and R1-HOOK](leads.json) retain their blocked structural status. No new execution or static evidence. R1-SCAN and R1-GRID remain verified. No further investigation or gameplay. Prior mixed samples cover 2843 physical instruction starts.

|Physical section|Code|Non-code including Manual|Manual subset|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|7038|1154|0|0|
|PRG 1|4430|3762|1|0|
|PRG 2|2806|5386|0|0|
|PRG 3|85|8107|0|0|
|PRG 4|2806|5386|0|0|
|PRG 5|85|8107|0|0|
|PRG 6|5883|2309|3|0|
|PRG 7|481|7711|0|0|
|CHR 0–15 each|0|8192|0|0|
|Total|23614|173010|4|0|

All 279 regions annotated. 277 unchanged Static regions cover 196620 bytes and two Manual regions cover four. Internal and portable validations passed. State, current map and [pass-003](../maps/pass-003.json) share SHA-256 8dff4a557cf8d641a800f91960f514341a92d40777f894f7da2a10ce252e451a. [Fresh verification](pass-003-verification.json) confirms byte identity. Classification complete under the explicit exception. Next phase is pass-003 commentary and editorial review. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 24 GiB free, scratch 5.2 MiB.

## Round 3 · commentary handoff · pass-003

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

[Preserved round 2](round-2/commentary/) before fresh preparation. [Commentary](../commentary/progress.md) covers all 279 entries and 735 units with no deferred ranges. Retained 277 unchanged Static entries. Reviewed GuardBoundaryByte and FrameBoundaryBytes against their neighbors. The [four Manual Data bytes](manual-fallback.md) remain of [unknown meaning](../commentary/uncertainties.md). No new structural or execution claims. [Fresh byte-identical verification](../commentary/verification.json) passed and the [reading copy](../commentary/reading-after.asm) was refreshed. Final editorial audit pending. [No toolkit issues found](toolkit-issues.md).

## Round 3 · redirect closure · pass-003

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

[Pass-003](../maps/pass-003.json), current map, internal state and both frozen commentary inputs match SHA-256 8dff4a557cf8d641a800f91960f514341a92d40777f894f7da2a10ce252e451a. Sorted physical intervals cover [0, 196624) exactly once in each of the map, 279 reviewed entries and 735 reviewed units. [Verification](../commentary/verification.json) matches current source and ROM hashes. All 277 Static records match pass-002.

The [Manual exception](manual-fallback.md) covers only file $2426 and $C22A–$C22C inclusive. R1-GUARD and R1-HOOK remain structurally unresolved. No research reopened. R1-SCAN and R1-GRID remain verified. The [prior review](redirect/r2-neighbors/review.md#other-avenues) still applies to the unchanged structures and [remaining semantic questions](../commentary/uncertainties.md). No unrelated blocker or ready lead. [Ledger](leads.json) records zero added or updated IDs, zero bytes proposed or accepted in redirect. Coordinator editorial review and strict audit remain pending.

## Round 3 · final handoff under the authorized exception

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

The [final map](../maps/current.json) retains 196,620 Static bytes. The user explicitly authorized the other four as [Manual Data of unknown meaning](manual-fallback.md). File $2426 may be a return or literal, and $C22A through $C22C inclusive may be an external jump or literals. Neither interpretation is proven. [R1-GUARD and R1-HOOK](leads.json) remain unresolved. The classification change adds no execution evidence.

Both map validations passed. [Pass-003 verification](pass-003-verification.json) and the [strict editorial audit](../commentary/audit.json) independently confirmed byte identity against the unchanged input. The [commentary](../commentary/progress.md), [reading copy](../commentary/reading-after.asm) and [review](../commentary/review.json) match pass-003. All 279 regions and 735 units cover the file, with no pending editorial work. [Uncertainties](../commentary/uncertainties.md) remain explicit.

[Archive options](../archive-options.json) account for all 24 Markdown paths under the selection contract. Nine additional documents retain the fallback, research and earlier handoffs. Six superseded instruction copies are marked for omission. The game metadata agrees with the [release and manual sources](gameplay.md#us-release-and-description-sources). No archive, cleanup or publication performed. [No toolkit issues found](toolkit-issues.md). Free space 24 GiB, scratch 5.2 MiB.
