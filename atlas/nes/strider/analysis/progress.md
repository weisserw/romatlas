# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly in progress

Initialized workspace, no input checkpoint or leads. Baseline pending. Separate phase worker assigned.

Baseline verified byte-identical via run.py inspect and baseline. Map SHA 1c9a4b214649b656db99d4c4bb40a0cc9edb27ff25cb6ff69699979c14a3c23f. Empty classification restored. MMC1 32 PRG slots of 8192 bytes, no CHR ROM. Initial long startup trace timed out after 52 frames. Switching to deterministic short samples and static traversal.

Natural route from emulator.reset with tracing off, no buttons 504 frames, Start 6, release 175, A 4, release 315, trace 2 release (ship.json), 6×(Start 6, release 24), 10×(A 3, release 12), 45×(A 4, release 14), A 5, release 230, trace 2 release (arrival.json), A 5 Start 5 release 135, A 4 release 220 trace Right+B 2 (kaz.json, clean snapshot kaz at 2754), Right 55, Right+A+B 20, Right 80 trace Right+B 2 (play.json), release 95 Right 42 Right+A+B 22 trace Right+B 3 (combat.json). All sample files under p1/. Kazakh HUD, airborne player, enemy. Earlier pre-reset trace not used for annotations. Bank 1 $830E uses $04B8 for $8110 stage setup, writes $CB. Testing stage and ending shortcuts. See toolkit-issues.md NES-01.

Kaz snapshot $04B8=06 or 0A reached playable distinct maps. Ending branch $04B8=0C $04DF=80, stage 13, bypassed blocked ticker and scroll via patches (scenarios.json). Verified staff text over damaged graphics. Stage 6 boss dispatcher exercised through $F559, initial setup only. Natural Kazakh pause then enemy encounter. More than 23k instruction candidates checked against static dispatch contracts and short trace samples. Large repeated tile, level, audio and script banks reviewed. No input leads.

## Round 1 disassembly • pass-001 incomplete

ROM classification: 99.98% (262119 / 262160 bytes classified; 41 bytes unknown).

|8 KiB PRG|Code|Data incl. text|Classified|Unknown|Sampled opcode starts|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|0|2388|5804|8192|0|928|
|1|7|8185|8192|0|3|
|2|7655|514|8169|23|1396|
|3|6312|1875|8187|5|519|
|4|0|8192|8192|0|0|
|5|7|8185|8192|0|0|
|6|0|8192|8192|0|0|
|7|7016|1176|8192|0|0|
|8|0|8192|8192|0|0|
|9|7|8185|8192|0|0|
|10|0|8192|8192|0|0|
|11|7|8185|8192|0|0|
|12|0|8192|8192|0|0|
|13|7|8185|8192|0|0|
|14|1763|6428|8191|1|73|
|15|7|8185|8192|0|0|
|16|0|8192|8192|0|0|
|17|7|8185|8192|0|0|
|18|0|8192|8192|0|0|
|19|7|8185|8192|0|0|
|20|0|8192|8192|0|0|
|21|7|8185|8192|0|0|
|22|0|8192|8192|0|0|
|23|7|8185|8192|0|0|
|24|0|8192|8192|0|0|
|25|7|8185|8192|0|0|
|26|0|8192|8192|0|0|
|27|7|8185|8192|0|0|
|28|7750|442|8192|0|153|
|29|8042|150|8192|0|223|
|30|7508|683|8191|1|1676|
|31|5552|2629|8181|11|803|
|Total|54070|208049|262119|41|5774|

All 325 regions have evidence, 65 labels, no commentary audit yet. 4656 natural sampled physical instruction starts plus 1118 additional artificial-only starts. 12047 code bytes covered by sampled instructions including operands.

[Detailed evidence, contracts and residual review](p1/notes.md) · [Routes, patches and trace gains](scenarios.json) · [Verified checkpoint](pass-001-verification.json) · [Toolkit issues](toolkit-issues.md)

No incoming leads. Verified static dispatch and inline barriers plus natural Kazakh, password, encounter and pause routes. Artificial late stages and credits visited, boss initiation only, rendering artifacts on patched routes. Residuals concern short stubs and data boundaries, exact complement in notes. map.validate, save and export succeeded. Checkpoint pass-001 byte-identical. Two nonblocking NES protocol/documentation issues (buttons and discovery budget), no toolkit edits. Next phase full current-source commentary then redirect.

## Round 1 · Commentary in progress

Input pass-001. Coordinator reported 99.98% to user. No lead IDs consumed or produced. Current-source readability and verification pending.

## Round 1 · Commentary verified on pass-001

ROM classification unchanged at 99.98% (262119 / 262160 bytes classified, 41 unknown). Unchanged pass-001 map and internal state, SHA-256 51346c30b08a1d53c41cc2b03829761504c795a83ca3a5d1565199399e43afb3. [Source progress and handoff](../commentary/progress.md), [reading](../commentary/reading-after.asm), [verification](../commentary/verification.json) byte-identical. Source SHA-256 eba54ce784cd974db17bff3f0d97e44584da00a621904a7d258c7c00418ac44d. All 343 entries covered including 18 unknown notes, 1,748 units. [Audio handler format](../commentary/source/game.asm#L1890), [counted credits](../commentary/source/game.asm#L11636), [terrain and movement](../commentary/source/game.asm#L24381), [stack and task continuation](../commentary/source/game.asm#L27263), [spawn record](../commentary/source/game.asm#L35487). No gameplay, new execution or classification claimed. No leads consumed or assigned IDs. [Bounded redirect questions](../commentary/uncertainties.md) include selector writes and entry-versus-data ambiguity. Final editorial audit pending. [Toolkit report](toolkit-issues.md) retains two nonblocking protocol/documentation bugs, no new issue. Ready for redirect.

Round 1 commentary passed on unchanged pass-001. [Handoff](../commentary/progress.md), [verification](../commentary/verification.json) and [questions](../commentary/uncertainties.md). Coordinator inspected reading-after.asm at 2195–2255, 33397–33538 and 35483–35532. Music prefix recursion, duration and hold, frame flags, explicit list stack bypass, blank cells, capacity, row wrap and packed spawn coordinates have readable names and local stage explanations. No address suffix gaps seen. No lead IDs exchanged.

## Round 1 · Redirect in progress

Input pass-001 and source eba54ce7. Review 41 bytes across 18 gaps, commentary questions and remaining progression opportunities.

Round 1 redirect started on pass-001. See [plan](redirect/r1-stubs/plan.md). Empty incoming leads, 20 GB free, no scratch.

## Round 1 redirect handoff • pass-001

[Evidence](redirect/r1-stubs/review.md) and [ledger](redirect/r1-stubs/ledger.txt) for 41 unchanged unknown bytes. S1, S2, S3 propose 28 Static bytes by service stride and neighboring helper contracts for independent disassembly review. Other 13 still ambiguous. Stage 6 actor shortcut [script](redirect/r1-stubs/boss.py) and [state](redirect/r1-stubs/boss.log) added 286 artificial-only starts, total 6060 including previous 4656 natural starts. No accepted map changes, 262119/262160 classified (99.98%), verification and bank counts above unchanged. Existing [two nonblocking protocol bugs](toolkit-issues.md), no new issue. No scratch, 20 GB free.

## Round 2 · Disassembly in progress

Input pass-001. Independently review S1, S2 and S3. Preserve prior commentary for carry-forward.

## Round 2 disassembly · pass-002 incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

|8 KiB PRG|Code|Data incl. text|Classified|Unknown|Sampled opcode starts|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|0|2388|5804|8192|0|929|
|1|7|8185|8192|0|3|
|2|7668|522|8190|2|1462|
|3|6314|1875|8189|3|524|
|4|0|8192|8192|0|0|
|5|7|8185|8192|0|0|
|6|0|8192|8192|0|0|
|7|7016|1176|8192|0|0|
|8|0|8192|8192|0|0|
|9|7|8185|8192|0|0|
|10|0|8192|8192|0|0|
|11|7|8185|8192|0|0|
|12|0|8192|8192|0|0|
|13|7|8185|8192|0|0|
|14|1763|6428|8191|1|73|
|15|7|8185|8192|0|0|
|16|0|8192|8192|0|0|
|17|7|8185|8192|0|0|
|18|0|8192|8192|0|0|
|19|7|8185|8192|0|0|
|20|0|8192|8192|0|0|
|21|7|8185|8192|0|0|
|22|0|8192|8192|0|0|
|23|7|8185|8192|0|0|
|24|0|8192|8192|0|0|
|25|7|8185|8192|0|0|
|26|0|8192|8192|0|0|
|27|7|8185|8192|0|0|
|28|7750|442|8192|0|153|
|29|8042|150|8192|0|223|
|30|7509|683|8192|0|1677|
|31|5563|2629|8192|0|1016|
|Total|54097|208057|262154|6|6060|

The rounded percentage leaves six unknown bytes at [4020,4022), [6130,6131), [6167,6169), [1C76C,1C76D) in file hex. [Independent review](p2/notes.md), [tests](p2/check.txt) and [lead history](leads.json). Verified S1 19, S2 7 and S3 2, plus seven additional RTS sites by comparing all ten one-byte inter-procedure gaps against called returns. Static additions only. All 349 regions have evidence, 65 labels. Reused [scenarios](scenarios.json) including the patched stage 6 encounter and partial credits. 4656 natural and 1404 artificial-only sampled opcode starts cover 12671 instruction bytes. No new execution claimed.

[RPC validation, save and export](p2/run.log) succeeded. [Verified pass-002](pass-002-verification.json) rebuilt byte-identically. Map SHA-256 85528070d9b3477d5d8ab2f1deb8d57733e55c8845573cde594814fe93010fa7. [Toolkit report](toolkit-issues.md) retains two nonblocking protocol/documentation bugs for controller inputs and discovery budgets. No new issue. Next refresh full-source commentary and review the data-adjacent boundaries in redirect.

## Round 2 · Commentary in progress

Pass-002 after S1–S3 accepted. Rounded 100.00% reported with six unknown. Carry forward prior review by dependency.

[Round 2 handoff](../commentary/progress.md) passed, 353 reviewed entries. Both frozen inputs match pass-002 and source hash matches [verification](../commentary/verification.json). Coordinator inspected the reading copy at 2676–2734, 7729–7767, 30605–30650 and 34439–34554. Empty slot boundaries, frame index rotation, camera fractional carry and overlap rejection are explained in place through their consumers. No lead IDs exchanged.

## Round 2 · Redirect in progress

Pass-002 source 70f87279, six bytes over four gaps. Test the comparison with data-adjacent hooks and review residual rejection premises.

## Round 2 redirect • r2-edge

[Pass-002 analysis and residual review](redirect/r2-edge/review.md), [lead S4](leads.json). Compared entire service entry grids with the off-grid C4D8/9 and CBF6 counterexamples. Propose [4020,4022) as Static generic data. No map edits, all six bytes still unknown. Data-adjacent return controls failed to distinguish [6130,6131), [6167,6169) and [1C76C,1C76D). Reused broad gameplay evidence. Readability and verification unchanged. Two existing [protocol bugs](toolkit-issues.md) remain nonblocking. No new issue. Independent disassembly review next.

## Round 3 · Disassembly in progress

Input pass-002, S4 slot-tail evidence from r2-edge.

## Round 3 disassembly · pass-003 incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

|8 KiB PRG|Code|Data incl. text|Classified|Unknown|Sampled opcode starts|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|0|2388|5804|8192|0|929|
|1|7|8185|8192|0|3|
|2|7668|524|8192|0|1462|
|3|6314|1875|8189|3|524|
|4|0|8192|8192|0|0|
|5|7|8185|8192|0|0|
|6|0|8192|8192|0|0|
|7|7016|1176|8192|0|0|
|8|0|8192|8192|0|0|
|9|7|8185|8192|0|0|
|10|0|8192|8192|0|0|
|11|7|8185|8192|0|0|
|12|0|8192|8192|0|0|
|13|7|8185|8192|0|0|
|14|1763|6428|8191|1|73|
|15|7|8185|8192|0|0|
|16|0|8192|8192|0|0|
|17|7|8185|8192|0|0|
|18|0|8192|8192|0|0|
|19|7|8185|8192|0|0|
|20|0|8192|8192|0|0|
|21|7|8185|8192|0|0|
|22|0|8192|8192|0|0|
|23|7|8185|8192|0|0|
|24|0|8192|8192|0|0|
|25|7|8185|8192|0|0|
|26|0|8192|8192|0|0|
|27|7|8185|8192|0|0|
|28|7750|442|8192|0|153|
|29|8042|150|8192|0|223|
|30|7509|683|8192|0|1677|
|31|5563|2629|8192|0|1016|
|Total|54097|208059|262156|4|6060|

[S4 verified](p3/notes.md) as Static generic Data at file [4020,4022). [Independent check](p3/check.txt) distinguishes the audio page branch from player slot five. [Lead history](leads.json). Three gaps remain at [6130,6131), [6167,6169) and [1C76C,1C76D) in file hex. Independent returns and data still compete. All 350 regions have evidence, 65 labels. [Prior scenarios](scenarios.json) cover title, password, transfer, attack, pause and encounter plus artificial facility, desert, boss movement and partial corrupted credits. Reused 4656 natural and 1404 artificial-only sampled starts covering 12671 instruction bytes. No new execution.

[Validation, save and export](p3/run.log) succeeded. [Verified checkpoint](pass-003-verification.json) byte-identical, [map](../maps/pass-003.json) SHA-256 5460dea8ceb5617df29de4e71c1fc9257c467b8cac8ff5f480b7528e6b3bea71. [Toolkit report](toolkit-issues.md) retains two nonblocking controller and discovery protocol bugs. No new issue. Refresh full current-source commentary including slot five, then redirect.

## Round 3 · Commentary in progress

Input pass-003 after S4 accepted. Reported rounded 100.00% with four unknown.

Round 3 [commentary](../commentary/progress.md) verified on matching frozen inputs, e119ccb1. No lead IDs exchanged. Coordinator reviewed service tail, trigger coordinates, camera carry and sprite limits in reading-after.asm around lines 2708, 7531, 30539 and 33667. Stage notes and names distinguish page context, packed fields and bounds.

## Round 3 · Redirect in progress

Pass-003, four unknown bytes. Review residuals on updated evidence.

## Round 3 redirect · pass-003 incomplete

[Rejection review](redirect/r3-consumers/review.md), [exact ledger and tests](redirect/r3-consumers/results.txt), [empty lead batch](leads.json). Trigger lists share a terminator. The hypothetical fifth frame group loses directional symmetry. Both title streams stop independently of the gap. No role established for [6130,6131), [6167,6169) and [1C76C,1C76D) file hex. Zero proposed or accepted, 262156/262160 classified. [Verified checkpoint](pass-003-verification.json), [bank counts](p3/counts.md), gameplay and readability unchanged. [Two existing protocol bugs](toolkit-issues.md) nonblocking. No new issue or execution. Coordinator review pending.

## Terminal handoff · pass-003 · classification incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

This percentage rounds up. The [final counts](p3/counts.md) include 54,097 code and 208,059 non-code bytes. All 350 classified regions carry evidence. [Lead history](leads.json) closes S1 through S4 as verified across passes 002 and 003. No ready leads remain. The [gameplay checklist](scenarios.json) includes 4,656 natural and 1,404 additional artificial instruction starts. Patched boss combat retained the prior background and the artificial credits rendered with corruption. No natural completion claim.

### Coordinator rejection decision

I reproduced the [consumer results](redirect/r3-consumers/results.txt) and inspected the [tests](redirect/r3-consumers/check.py), [direct edges](p3/check.txt), [data boundary controls](redirect/r2-edge/edge.txt), [literal ledger](redirect/r1-stubs/ledger.txt) and source. I independently checked words and return-minus-one encodings in each applicable lower page and the fixed page. No matching word occurs there. This constrains direct use only. I accept the [rejection review](redirect/r3-consumers/review.md) on these premises.

* File $6130, CPU $A120 in [2,3,30,31]. The shared terminator at $A119 and even FF suffix allow spare pairs. The distinct final byte cannot complete a pair before SelectAuxFrame. Neither its storage role nor a separate empty hook follows.
* File $6167–6168, CPU $A157–A158 in the same view. The banked frame pointers make the four known groups directionally consistent. The hypothetical next group has 22, 22, 13 and 1 cells and crosses into a call. This undermines that layout only. A shorter pair of valid frame IDs, independent returns and mixed roles still compete. No slot width like S4 supports generic data here.
* File $1C76C, CPU $875C in [14,15,30,31]. The incoming branch uses the audio page. The writer loops, and DrawTitle selects $87E8 and $875D. The streams end at $88DA and $87CC. This excludes a required writer exit and selected header byte, leaving both a separator and a spare return credible.

Unlike the pre-fallback procedure gaps, these positions were selected after data classification and each lacks a second procedure boundary. The direct entries at the data-adjacent controls show empty hooks are possible, without predicting their placement here. Forcing a prepared stack cannot distinguish the alternatives. No productive revised test remains on this evidence. Reopen on a discriminating entry, storage or record contract.

### Verification and preservation

[Checkpoint](pass-003-verification.json) and [commentary](../commentary/verification.json) rebuilt byte-identically. Internal store and portable map validation passed. [Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for 353 entries and 1,769 units. The [reading copy](../commentary/reading-after.asm) is refreshed. [Two confirmed nonblocking protocol bugs](toolkit-issues.md) affect controller arrays and discovery limits. No toolkit changes. [Archive options](../archive-options.json) preserve the round handoffs, plans, counts and decisions. Only duplicated historical instructions are omitted among extra documents. No archive, cleanup or publication performed. Disk free 20 GB, no scratch directory.

## Round 4 disassembly · pass-004

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a one-time generic Data fallback for the exact pass-003 remainder within a ten-byte limit. The internal state matched both prior exports. Its physical complement including the header was exactly [[24880,1],[24935,2],[116588,1]] in decimal offset and length. The 350 existing regions remain unchanged. Evidence-backed coverage remains 262,156 bytes (54,097 code and 208,059 non-code including text). Four additional bytes count only under the exception. Total mapped non-code is 208,063. IDs 351–353 use Manual provenance and zero confidence. Meaning and code versus data remain unresolved.

* File [$6130,$6131), bank 3, $A120 in [2,3,30,31]. The trigger suffix leaves an unpaired byte before SelectAuxFrame. Spare storage and an independent return remain possible.
* File [$6167,$6169), bank 3, $A157–A158 in the same view. A full fifth frame group crosses a call. A short pair of IDs, returns or a mixture remain possible.
* File [$1C76C,$1C76D), bank 14, $875C in [14,15,30,31]. Neither title stream needs the byte after the looping writer. Separator and independent return remain possible.

S1–S4 remain verified. No new research or execution. Prior samples remain 4,656 natural and 1,404 artificial-only starts covering 12,671 instruction bytes. Both prior toolkit issues remain nonblocking. State validation, save, export and checkpoint validation passed. The pass-004 rebuild is byte-identical. Map SHA-256 0cb1de187b281171edc75038153c81086565ea435743ff164957374f6a9ad948. Handoff for commentary review on pass-004 should retain the three uncertainties and distinguish manual coverage from proof.

[Application](p4/apply.py) · [Validation](p4/run.log) · [Checkpoint](pass-004-verification.json) · [Toolkit findings](toolkit-issues.md) · [Prior review](redirect/r3-consumers/review.md)

|Physical PRG bank|Code|Evidence-backed non-code|Manual Data|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|0|2388|5804|0|8192|0|
|1|7|8185|0|8192|0|
|2|7668|524|0|8192|0|
|3|6314|1875|3|8192|0|
|4|0|8192|0|8192|0|
|5|7|8185|0|8192|0|
|6|0|8192|0|8192|0|
|7|7016|1176|0|8192|0|
|8|0|8192|0|8192|0|
|9|7|8185|0|8192|0|
|10|0|8192|0|8192|0|
|11|7|8185|0|8192|0|
|12|0|8192|0|8192|0|
|13|7|8185|0|8192|0|
|14|1763|6428|1|8192|0|
|15|7|8185|0|8192|0|
|16|0|8192|0|8192|0|
|17|7|8185|0|8192|0|
|18|0|8192|0|8192|0|
|19|7|8185|0|8192|0|
|20|0|8192|0|8192|0|
|21|7|8185|0|8192|0|
|22|0|8192|0|8192|0|
|23|7|8185|0|8192|0|
|24|0|8192|0|8192|0|
|25|7|8185|0|8192|0|
|26|0|8192|0|8192|0|
|27|7|8185|0|8192|0|
|28|7750|442|0|8192|0|
|29|8042|150|0|8192|0|
|30|7509|683|0|8192|0|
|31|5563|2629|0|8192|0|
|Total|54097|208059|4|262160|0|

## Round 4 commentary accepted · pass-004 to pass-004

[Commentary handoff](../commentary/progress.md) and [verification](../commentary/verification.json) cover the changed inventory and preserved source. No leads consumed or produced. On the refreshed listing I checked the selector rotations, title header, bounded row merge, full attribute staging and neutral pose carry paths. StageFirstAttribute stores the resolved attribute at X. ResumeTask advances the phase byte before returning, consistent with the two ending holds. No remaining readability gaps found. Proceed to bounded redirect closure on unchanged evidence.

## Round 4 redirect closure · pass-004 to pass-004

[Coverage check and handoff](redirect/r4-closure/review.md) confirmed 262,160 mapped bytes, zero unknown. Four Manual Data bytes remain structurally ambiguous under the user exception. Prior rejection review still applies. No research reopened, no proposals or accepted changes. S1–S4 remain verified and none ready. Editorial audit and final verification pending.

## Round 4 terminal handoff · pass-004

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The map is complete under the explicit batch exception. Independent structural evidence still covers 262,156 bytes. The [four Manual Data bytes](p4/notes.md) at decimal offset and length pairs [[24880,1],[24935,2],[116588,1]] remain ambiguous. Their zero confidence and the prior alternatives are retained in the [editorial conclusions](../commentary/editorial-audit.md) and [options](../archive-options.json). No new execution or reachability claim. The [redirect handoff](redirect/r4-closure/review.md) closes the round with no new leads consumed or produced. S1–S4 remain verified. The [two known protocol bugs](toolkit-issues.md) remain nonblocking.

The internal store and portable map passed validation. [Pass-004](pass-004-verification.json) and the [commented source](../commentary/verification.json) both rebuilt byte-identically. The [strict audit](../commentary/audit.json) passed for 353 regions and 1,769 units and refreshed the [reading copy](../commentary/reading-after.asm). No pending editorial work. Checked the toolkit document-selection rules against all 40 Markdown files. The 21 additional selections retain results and handoffs. Nine explicit omissions cover only historical instruction copies. Game metadata retained. No archive, publication, toolkit changes or cleanup. Disk free 20 GB, no scratch directory.
