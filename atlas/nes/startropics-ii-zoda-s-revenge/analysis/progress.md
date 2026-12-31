# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no prior checkpoint or leads. Baseline pending.

## Pass 001 • disassembly incomplete

ROM classification: 91.15% (477905 / 524304 bytes classified; 46399 bytes unknown).

Internal map union gives 22057 code and 455848 non-code bytes. All 974 regions carry structural evidence, 175 have labels. Commentary and readability review pending. 268 gaps in [physical complement](pass-001-unknown.json). Accepted trace coverage is 5,107 distinct opcode locations including 4,599 controller-only. Including operands, 10717 observed code bytes of which 9714 had controller-only evidence. The rest of the code is static. No prior leads to verify.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both verified byte-identical. Internal validate, save, export and stock map validation succeeded. [Map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm) match input SHA-256 2f13832fb970600412863df1fa414e85a70c0cedf40986a4e788e9160e39e705. [Toolkit issues](toolkit-issues.md) records one board-selection limitation, NES-001, affecting saves and battle entry. No mapping blocker.

[Routes and gains](scenarios.json) include initialization, registration, review, chapter 2 dialogue and exploration, artificial chapter 9 island and beach-to-title transition, and failed combat tests. See [investigation](investigation.md) for evidence, uncertainty and next tasks.

|Physical bank (8 KiB)|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|111|8081|8192|0|
|PRG 1|111|8081|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|111|8081|8192|0|
|PRG 5|111|8081|8192|0|
|PRG 6|111|8081|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|111|8081|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|111|8081|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|111|8081|8192|0|
|PRG 16|111|8081|8192|0|
|PRG 17|111|8081|8192|0|
|PRG 18|0|8192|8192|0|
|PRG 19|111|8081|8192|0|
|PRG 20|111|8081|8192|0|
|PRG 21|111|8081|8192|0|
|PRG 22|111|8081|8192|0|
|PRG 23|1222|978|2200|5992|
|PRG 24|361|2|363|7829|
|PRG 25|963|1709|2672|5520|
|PRG 26|1418|2924|4342|3850|
|PRG 27|1348|74|1422|6770|
|PRG 28|1656|83|1739|6453|
|PRG 29|3551|686|4237|3955|
|PRG 30|5322|314|5636|2556|
|PRG 31|4662|56|4718|3474|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|
|CHR 16|0|8192|8192|0|
|CHR 17|0|8192|8192|0|
|CHR 18|0|8192|8192|0|
|CHR 19|0|8192|8192|0|
|CHR 20|0|8192|8192|0|
|CHR 21|0|8192|8192|0|
|CHR 22|0|8192|8192|0|
|CHR 23|0|8192|8192|0|
|CHR 24|0|8192|8192|0|
|CHR 25|0|8192|8192|0|
|CHR 26|0|8192|8192|0|
|CHR 27|0|8192|8192|0|
|CHR 28|0|8192|8192|0|
|CHR 29|0|8192|8192|0|
|CHR 30|0|8192|8192|0|
|CHR 31|0|8192|8192|0|

Pass 001 stopping point. [Evidence and next tasks](investigation.md#pass-001-evidence-and-bounds) include JSR return contracts and inline dispatch investigation. No inherited leads. Controller-only travel produced diminishing gains. Both combat paths froze even after gating NMI. Chapter 9 terminal scene returned to title, staff roll not confirmed. Scratch 8 KiB, disk about 20 GiB free at handoff.

## Round 1 — commentary active

Input pass-001 verified, current map SHA-256 005540cec9e45d54187c0612c508b54c6033706104c2794bc1bc9bee331477a7. No lead IDs consumed or produced. Coordinator independently counted physical coverage and reported it before commentary.

## Round 1 — commentary complete on pass-001

[Commentary handoff](../commentary/progress.md) and [redirect questions](../commentary/uncertainties.md). All 477,905 classified bytes reviewed, 46,399 unknown bytes retain gap notes and previous classification. [Fresh byte-identical verification](commentary-1-verification.json) passed and the [reading copy](../commentary/reading-after.asm) was refreshed. Representative paths include save checksum and marker comparison at lines 3120–3175, movement component and lifetime handling 6329–6520, NMI bank calls 12351–12440, map run decoding 14095 and 14400, palette staging 16966, and audio events 19533. Reviewed the STX flag path and corrected the row decoder comments before the final rebuild. No deferred current-source work or new toolkit findings. NES-001 remains relevant. Editorial audit pending.

## Round 1 — redirect active

Input pass-001, commentary-1 verified. Coordinator checked source digest and reading copy. DecodePointerRun explains run classes, low-nibble counts, carrying deltas and flag preservation. ResolveScene walks both directory levels, stages palette triples and separates mode flags. DecodeVoiceEvent separates octave, tempo, indirect handlers and duration paths. Reuse these checks on unchanged source. No lead IDs yet.

## Round 1 — redirect complete

Input pass-001, commentary-1 verified. Map unchanged at 477,905 classified and 46,399 unknown across 268 intervals. [Redirect handoff](redirect/r1/README.md) and [leads](leads.json) propose 46,398 bytes for independent review. R1-FETCH 7,476 artificial instruction bytes, R1-FLOW 27,219 static instruction bytes, R1-TABLE 1,014 data and R1-DATA 10,689 further non-code bytes. R1-RTS blocked on one byte at file $33527. No new acceptances. [Scenarios](scenarios.json) include chapter 2 and 9 combat, room variants and rescue. [NES-001](toolkit-issues.md) remains a missing feature with battle workaround, no new toolkit findings. 20 GiB free, scratch 8 KiB. ROM and state digests unchanged.

## Round 2 — disassembly active

Input pass-001 and redirect-1. Independently assess R1-FETCH, R1-FLOW, R1-TABLE and R1-DATA. R1-RTS remains open.

## Pass 002 • disassembly incomplete

ROM classification: 100.00% (524303 / 524304 bytes classified; 1 bytes unknown).

Rounding hides [one unknown byte](pass-002-unknown.json) at file $33527, PRG 25 $B517. 56752 code, 467551 non-code. All 1891 regions have evidence, 260 labeled. Map Observed covers 8,617 opcode starts including 4,599 controller-only, 18312 bytes with operands including 9714 controller-only. These totals retain earlier static annotations even where later samples corroborate them. Full current commentary and editorial gates pending.

[Lead histories](leads.json) and [candidate evidence](redirect/r1/README.md). R1-FETCH verified 7,476 artificial bytes. R1-FLOW verified 27,219 bytes, including 119 upgraded to Observed through [pause2](pause2.log). R1-TABLE verified 1,014 non-code bytes and R1-DATA verified 10,689. No retry warranted absent a conflict. [Decoder and control checks](check2.py), [annotations](map2.py) and [scenarios](scenarios.json). Resume state now pass-002. The annotation script was a one-time pass from pass-001.

[Verification](pass-002-verification.json) passed after internal validation, save, export and stock validation. [Map](../maps/pass-002.json) SHA-256 a2a6b6c61da093bfb9d6514ebd0fd1e3ca6a84f25a2ea3ec48e0517623f2677f. [Assembly](../generated/pass-002/game.asm) rebuilt byte-identically, ROM SHA-256 2f13832fb970600412863df1fa414e85a70c0cedf40986a4e788e9160e39e705. [Toolkit report](toolkit-issues.md) has one missing feature NES-001, board selection. Artificial battle workaround sufficient here. No new issues or toolkit blockers.

|Physical bank (8 KiB)|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|111|8081|8192|0|
|PRG 1|111|8081|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|111|8081|8192|0|
|PRG 5|111|8081|8192|0|
|PRG 6|111|8081|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|111|8081|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|111|8081|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|111|8081|8192|0|
|PRG 16|111|8081|8192|0|
|PRG 17|111|8081|8192|0|
|PRG 18|0|8192|8192|0|
|PRG 19|111|8081|8192|0|
|PRG 20|111|8081|8192|0|
|PRG 21|111|8081|8192|0|
|PRG 22|111|8081|8192|0|
|PRG 23|6616|1576|8192|0|
|PRG 24|5027|3165|8192|0|
|PRG 25|5820|2371|8191|1|
|PRG 26|4520|3672|8192|0|
|PRG 27|6794|1398|8192|0|
|PRG 28|5798|2394|8192|0|
|PRG 29|6992|1200|8192|0|
|PRG 30|7503|689|8192|0|
|PRG 31|6128|2064|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|
|CHR 16|0|8192|8192|0|
|CHR 17|0|8192|8192|0|
|CHR 18|0|8192|8192|0|
|CHR 19|0|8192|8192|0|
|CHR 20|0|8192|8192|0|
|CHR 21|0|8192|8192|0|
|CHR 22|0|8192|8192|0|
|CHR 23|0|8192|8192|0|
|CHR 24|0|8192|8192|0|
|CHR 25|0|8192|8192|0|
|CHR 26|0|8192|8192|0|
|CHR 27|0|8192|8192|0|
|CHR 28|0|8192|8192|0|
|CHR 29|0|8192|8192|0|
|CHR 30|0|8192|8192|0|
|CHR 31|0|8192|8192|0|

[Review and next question](investigation.md#pass-002-review). R1-RTS blocked between B516 return and B518 distance arrays. Preserve uncertainty unless new entry or independent layout constraints emerge. [Combat continuation](pause2.png) after the artificial E5 route left battle active. No confirmed boss defeat or separate staff roll. Disk 20 GiB free and scratch 8 KiB at handoff.

## Round 2 — commentary active

Pass-002, verified map a2a6b6c61da093bfb9d6514ebd0fd1e3ca6a84f25a2ea3ec48e0517623f2677f. Coordinator confirmed union and reported rounding. R1-RTS unresolved. Preserve first commentary before preparing changed baseline.

## Round 2 — commentary complete, redirect active

Pass-002 unchanged. [Commentary handoff](../commentary/progress.md) covers 1,892 regions and 3,382 units. [Verification](commentary-2-verification.json) matches current source. Coordinator checked the repaired terrain filters at CheckActorTerrain, packed run counters and cursor arithmetic at ExpandBattleRow, and split VoiceLowPlane/VoiceHighPlane handlers. No new lead ID. [R1-RTS](../commentary/uncertainties.md) is the sole remaining gap for redirect review.

## Round 2 — redirect complete, incomplete classification

Input pass-002, commentary-2 verified. [R1-RTS](leads.json) updated, none ready. [Review and exact ledger](redirect/r2/README.md) cover the single unknown file $33527 in PRG 25, CPU $B517. 56,752 code and 467,551 non-code unchanged. Zero proposed, zero accepted. Artificial defeat reaches B516, alternate dispatch and layout checks still leave code versus data ambiguous. New [scenarios](scenarios.json) reach E5 actor defeat, staff credits and THE END with shortcuts. No change to map provenance, source or verification. [NES-001](toolkit-issues.md) remains one missing feature with workaround, no new issues. Disk 19 GiB free, scratch 8 KiB. Coordinator rejection review pending.

## Coordinator rejection review — final editorial acceptance pending

Accepted [redirect 2 review](redirect/r2/README.md) on pass-002. I checked the ROM at the boundary and [aligned roots](redirect/r2/aligned.roots). The [30,25,21,31] defeat trace includes both the store at file $33523 and return at $33526 twice. Neither that return nor the conditional branches supply an entry at $33527. Independent PRG checks found no literal B517 or B516. I verified the other three paired branch destinations from their relative operands and the AA80 dispatch word at $369F8. Those comparisons support independent entries only at their own sites. [Review output](redirect/r2/review.log) also shows the split targets and irregular post-return boundaries. The next 216 bytes fit nine distance arrays, leaving a single ambiguous $60 outside them. There is no pattern supporting generic data across the known executable boundary, and opcode legality alone cannot justify a redundant return. A direct forced fetch would add no discriminating evidence. No concrete revised method or ready lead remains. The credit and end captures confirm the artificial late-game visits. Accept terminal incomplete pending editorial and verification gates.

## Terminal handoff — round 2, classification incomplete

ROM classification: 100.00% (524303 / 524304 bytes classified; 1 byte unknown).

The displayed percentage rounds up. [Pass-002](pass-002-verification.json) is final with 56,752 code bytes and 467,551 non-code bytes. The internal store and portable map both passed validation and match the frozen commentary inputs. Four verified leads and no ready leads remain in [history](leads.json). R1-RTS stays unresolved at file $33527 in bank 25. Reopen for independent control or layout evidence as described in the [rejection review](redirect/r2/README.md). Classification and natural gameplay remain distinct from rebuild and editorial acceptance.

[Final commentary](../commentary/progress.md) addresses the revised defeat and ending evidence. [Reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json) and [audit](../commentary/audit.json) cover 1,892 entries including the explained gap and 3,386 units after final edits. [Scenarios](scenarios.json) include artificial combat and credits. [NES-001](toolkit-issues.md) is one missing board-selection feature with a bounded workaround. Normal save behavior and unassisted completion remain unverified.

[Document choices](../archive-options.json) preserve both redirect plans and findings plus the prior commentary handoff and questions. Only the copied round 1 instructions are omitted from additional Markdown. Current standard documents follow the toolkit defaults. No archive, cleanup or publishing performed.

## Round 3 — pass-003 disassembly

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

The [saved prior state](pass-002-state.json) matched pass-002 and had exactly one gap, decimal [[210215,1]]. Under the user's sole exception, map.annotate added region 1892 as Manual generic Data with unknown meaning and confidence 0.5. [R1-RTS](redirect/r2/README.md) remains ambiguous between a spare return and a spacer at file $33527, PRG 25, CPU $B517. No new reachability or structural evidence. PRG 25 now has 5,820 code and 2,372 non-code bytes, all 8,192 classified. All other bank counts and all 1,891 prior regions are unchanged.

Total 56,752 code (18,312 Observed and 38,440 Static) and 467,552 non-code (467,551 Static and one Manual). Internal validation passed before and after the edit. Saved state, export and [checkpoint map](../maps/pass-003.json) match with no gaps or overlaps. Stock validation passed and [verification](pass-003-verification.json) confirms a byte-identical rebuild. [NES-001](toolkit-issues.md) unchanged. Commentary refresh pending.

## Round 3 — commentary active

Confirmed the previous state and portable map have the same physical complement. The pass-003 diff adds only the authorized region and advances next_id. Reported the percentage with the separate Manual count. Commentary starts from pass-003, retaining pass-002 review credit wherever source, storage and context match. No new leads.

## Round 3 — commentary accepted, redirect closeout active

[Commentary](../commentary/progress.md) on pass-003 retains all prior reviewed units. I matched the frozen map, internal state and source mapping against the checkpoint and checked the [audit](../commentary/audit.json) against the assembly and refreshed [reading copy](../commentary/reading-after.asm). All 1,892 entries and 3,386 units reviewed. The user exception appears at the exact boundary after DefeatActor. I checked repeat and packed motion fields, battle-row triple and run expansion, voice loop markers, the sample bank restore path, terrain strides and signed height differences, and sprite hiding. No deferred readability issues or new leads. Fresh verification is byte-identical. Redirect limited to reconciling R1-RTS with the exception.

## Round 3 — redirect closeout

Recomputed the internal complement and matched [pass-003](../maps/pass-003.json) exactly. The sole prior gap [210215,210216) is now Manual generic Data by user exception, leaving zero gaps or overlaps across 524,304 bytes. Redirect proposed and accepted zero additional bytes. [Lead history](leads.json) has no ready leads.

The [round 2 rejection](redirect/r2/README.md) stands. DefeatActor returns at $B516 and the indexed arrays begin at $B518. Neither establishes the role of PRG 25:$B517. R1-RTS remains blocked as a structural question pending independent entry or layout evidence. Meaning and reachability remain unproven. No new investigation.

## Terminal handoff — round 3, complete under the single batch exception

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Structural evidence covers 524,303 bytes. The user explicitly authorized generic Manual Data for decimal [[210215,1]] only. Its $60 value could be a separate return or a spacer. This classification adds no proof of either interpretation. The [retained review](redirect/r2/README.md) and [commentary uncertainty](../commentary/uncertainties.md) remain applicable. No ready [leads](leads.json) or outstanding phase work.

The [saved state](state.json), [portable map](../maps/current.json) and pass-003 match SHA-256 0b318af7bcbdc298542b5e561d4681dd5139da13d900537e4ed58af7276e349a. Rechecked the header and all 64 bank totals. [Checkpoint](pass-003-verification.json) and [commentary verification](../commentary/verification.json) rebuilt the unchanged ROM byte for byte. [Strict audit](../commentary/audit.json) passed with 1,892 reviewed regions and 3,386 reviewed units. [Current reading copy](../commentary/reading-after.asm) and [handoff](../commentary/progress.md) include the revised boundary.

[Archive options](../archive-options.json) retain the exception, verified NES profile and eight additional documents including both prior commentary handoffs. Of 23 Markdown files, nine follow toolkit defaults and six duplicate instruction files are omitted. [NES-001](toolkit-issues.md) remains one missing board selection feature. The [artificial scenarios](scenarios.json) establish neither normal save operation nor unassisted completion. Disk 19 GiB free, scratch 8 KiB. Ready for archive preparation. No archive, cleanup, publication or toolkit edits performed.
