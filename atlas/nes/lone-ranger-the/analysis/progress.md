# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input is the initialized workspace with no baseline or prior lead IDs. Output checkpoint and verification pending.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 77.86% (306179 / 393232 bytes classified; 87053 bytes unknown).

The Lone Ranger. 1070 evidence-bearing regions, 39624 code and 266555 non-code bytes, including the 16-byte header and 16 CHR banks with 8192 Image bytes each and zero unknown. Execution samples cover 6139 distinct ROM instruction starts (13131 instruction bytes), 2651 natural and 3488 additional artificial starts. Remaining classified code is static. No prior lead IDs. No commentary completion claim.

[Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) validated and rebuilt byte-identically. Internal state equals [portable checkpoint](../maps/pass-001.json) and current.json. [Generated source](../generated/pass-001/game.asm) has empty diagnostics. [Toolkit report](toolkit-issues.md) • no toolkit issues found.

[Scenario checklist](scenarios.json) and [research](gameplay.md) include natural title, controller selection, intro and area 1 dialogue, then separate RAM-edited map, action and ending probes. [Path ledger](pass1-paths.json) contains the physical roots and static predecessor evidence. [Unknown intervals](pass1-gaps.json) are half-open physical offsets.

|PRG bank|Code|Data including text|Classified|Unknown|
|---:|---:|---:|---:|---:|
|0|0|1|1|8191|
|1|112|0|112|8080|
|2|511|1|512|7680|
|3|212|0|212|7980|
|4|5974|551|6525|1667|
|5|1716|0|1716|6476|
|6|3931|107|4038|4154|
|7|1516|0|1516|6676|
|8|1353|6651|8004|188|
|9|0|7286|7286|906|
|10|258|7918|8176|16|
|11|0|8192|8192|0|
|12|2189|11|2200|5992|
|13|0|8192|8192|0|
|14|3573|844|4417|3775|
|15|540|0|540|7652|
|16|2644|1|2645|5547|
|17|2137|40|2177|6015|
|18|0|8192|8192|0|
|19|30|7079|7109|1083|
|20|0|8192|8192|0|
|21|0|8192|8192|0|
|22|0|8192|8192|0|
|23|484|7544|8028|164|
|24|0|8192|8192|0|
|25|0|8192|8192|0|
|26|3215|4474|7689|503|
|27|0|8192|8192|0|
|28|0|8192|8192|0|
|29|0|8192|8192|0|
|30|5546|137|5683|2509|
|31|3683|2710|6393|1799|

Next examine bank 12 $B420 indirect actor dispatch through $B450, bank 19 $DBCE and subsequent world-event handlers, and the paired-bank entry paths in banks 0–3. Review unknown data around the bank 7 text and bank 9 demo controller streams. Scene shortcuts via $45 alone bypass setup. For towns test $4D=7 through $8164 with a valid $5D map choice. Boss triggers and credits progression need targeted selector work. See investigation.md.

## Round 1 — commentary in progress

Disassembly checkpoint pass-001 verified byte-identical. No redirect IDs consumed or produced. Commentary input maps/pass-001.json and analysis/state.json. Investigation and progression routes retained.

## Round 1 — commentary handoff • pass-001

[Current-source review](../commentary/progress.md) covers all 306,179 classified bytes and explains all 210 unknown intervals. No deferred classified ranges. [Fresh rebuild](../commentary/round1-verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. [Redirect questions](../commentary/uncertainties.md) point to banks 12, 19, 17 and 9. No pre-existing lead IDs. Whole-ROM classification remains 77.86% with 87,053 unknown bytes and final editorial review pending.

## Round 1 — redirect in progress

Input pass-001 and verified round 1 commentary. No prior lead IDs. Investigate the exact complement and progression questions.

## Round 1 redirect • r01a • pass-001

[Handoff](redirect/r01a/handoff.md) and [exact ledger](redirect/r01a/ledger.json). Same verified map, 306,179 classified and 87,053 unknown across 210 gaps. [R1-01 through R1-08](leads.json) ready for disassembly, 87,041 proposed and zero accepted this phase. R1-09 retains twelve ambiguous bytes. New RAM-edited [scenario evidence](scenarios.json) confirms Area 8 town, staff roll, area interlude, gunfighter and train encounters. No toolkit issues found. No terminal claim.

## Round 2 — disassembly in progress

Input pass-001, r01a proposals R1-01 through R1-08 and held R1-09. Independent review and verification pending.

## Round 2 disassembly • pass-002 • incomplete

ROM classification: 100.00% (393220 / 393232 bytes classified; 12 bytes unknown).

Added 87,041 bytes from [R1-01 through R1-08](leads.json). All 2045 classified regions have evidence. Code 87,036 bytes, data 306,184 including the header and CHR. The header covers 16 data bytes. Each of CHR banks 0–15 has 8,192 image bytes and zero unknown.

[State](state.json), [current map](../maps/current.json) and [checkpoint map](../maps/pass-002.json) agree including all earlier regions. Internal and portable validation succeeded, [generated source](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). [Toolkit report](toolkit-issues.md) • no toolkit issues found. Commentary and editorial review remain separate.

[Scenario checklist](scenarios.json) covers 7,866 distinct ROM instruction starts (16,982 instruction bytes), 2,651 natural and 5,215 additional artificial. The [new annotation fetch ledger](pass2-fetch.json) freezes the accepted samples after the three completed town exits. Additional fetches in previously static code count in coverage without retroactively changing provenance. New town exits used a restored snapshot and a genuine transition after RAM edits, including a flying enemy in cave 19. A separate cave 17 camera replay stopped externally (exit 143) after the frame 688 capture, before the planned camera edit. No additional encounter was established. Prior routes cover ordinary play, train, towns, interlude, first-person and platform mechanics, staff roll and THE END. No natural final victory or named boss identification. Repeating these routes is unlikely to distinguish the isolated residual bytes.

|PRG bank|Code|Data|Classified|Unknown|
|---:|---:|---:|---:|---:|
|0|5914|2277|8191|1|
|1|5303|2889|8192|0|
|2|7195|997|8192|0|
|3|3036|5156|8192|0|
|4|5989|2203|8192|0|
|5|1809|6383|8192|0|
|6|6815|1377|8192|0|
|7|1516|6676|8192|0|
|8|1353|6839|8192|0|
|9|402|7784|8186|6|
|10|258|7934|8192|0|
|11|0|8192|8192|0|
|12|4731|3461|8192|0|
|13|0|8192|8192|0|
|14|6317|1874|8191|1|
|15|6642|1550|8192|0|
|16|7017|1173|8190|2|
|17|5821|2370|8191|1|
|18|0|8192|8192|0|
|19|789|7403|8192|0|
|20|0|8192|8192|0|
|21|0|8192|8192|0|
|22|0|8192|8192|0|
|23|484|7708|8192|0|
|24|0|8192|8192|0|
|25|0|8192|8192|0|
|26|3514|4678|8192|0|
|27|0|8192|8192|0|
|28|0|8192|8192|0|
|29|0|8192|8192|0|
|30|7181|1010|8191|1|
|31|4950|3242|8192|0|

|Lead|Status|Accepted bytes|Evidence and retry decision|
|---|---|---:|---|
|R1-01|verified|31930|Both $A0BC dispatches and $C22B skip type zero. Minimum list origins and convergent handler/return boundaries agree. Paired C952 and CA60 resolve. Actor fetches corroborate the static graph.|
|R1-02|verified|18973|CEA6 dereferences D10A twice and CD04/CD9B consume FF-ended triples. A7A6 task words lead to state lists, with the shared A8BD return kept separate. Tile runs and masks partition the rest.|
|R1-03|verified|1104|Demo stride-two stops at DD34, DD7E, DDC0, DE10. The DE17 bank 17 replica starts at a whole routine. DCF3 is read on wrap. The preceding copied fragment remains held.|
|R1-04|verified|5992|B450 has 26 first-level words. B484 points to B511 and stops at the B486 flag check. A4D9 uses A541/A545/A555 for a ten-byte queue packet.|
|R1-05|verified|11426|B5F6, overlapping D9B6/BC/C2 lists and the DCE1 plus DD47 state pair agree with the slot contract. Masked Y feeds D736. DFCC mirror matches bank 23.|
|R1-06|verified|11559|CE30 wraps 1 through 8. A321 and C926 dispatch to coherent handlers. $821E reads six fields at D7E8, while D634 uses D685 camera pairs. No last valid scene inferred.|
|R1-07|verified|1247|DBC4 plus area addresses eight cells. DD51 selects DD8F then DDB5 state lists, aligned through DE37. DE50 provides delay cells and DEBF advances the area.|
|R1-08|verified|4810|Checked sound nibble handlers and masked channel jump at AACE. Fifteen E93B words reach RTI at zero net local stack depth. FC7C mirrors FC6A on the other velocity pair.|
|R1-09|blocked|0|Isolated $60 bytes after JMP have no incoming edge. Repeated endings elsewhere have independent branch support. DE11..16 is a copied branch tail whose local destinations overlap demo data. Revisit only with a discriminating structural comparison, index or edge.|

[Independent checks](review2.py) verified the prior map complement, dispatch origins, direct predecessors, forced-branch barriers by local decode, saved fetch identities, physical aliases, replica equality and whole instruction spans against the [r01a review](redirect/r01a/handoff.md). [IRQ check](irq2.py) treats called subroutines as stack-balanced. [Preparation](prepare2.py) and [annotation](apply2.py) preserve static attribution for indexed constants, vectors and the local helper contracts. The two split instructions start at file 1E00E ($BFFE JSR $C289 in 14/15) and 2200F ($BFFF LDA $0712 in 16/17). Their operand bytes cross $C000. Regions preserve the full instructions, bank totals apportion physical bytes.

[Remaining intervals](pass2-gaps.json), physical hex with exclusive ends, are 007F0–007F1, 13E21–13E27, 1C07D–1C07E, 20C03–20C04, 21231–21232, 23B18–23B19 and 3D00B–3D00C. For redirect, distinguish copied bytes from an executable branch contract in bank 9, and investigate whether the six post-JMP returns have a shared structural convention beyond opcode repetition. Do not assume the matching endings have the same incoming branches. This is an easy-gain handoff.

## Round 2 — commentary in progress

Input pass-002 verified, R1-01 through R1-08 accepted. Preserve pass-001 editorial history. R1-09 unresolved.

## Round 2 — commentary handoff • pass-002

[Current-source review](../commentary/progress.md) covers 393,220 classified bytes after R1-01 through R1-08. No deferred classified ranges. All seven intervals in [R1-09](../commentary/uncertainties.md) have boundary notes and retain 12 unknown bytes. [Fresh rebuild](../commentary/round2-verification.json) byte-identical. [Reading copy](../commentary/reading-after.asm) refreshed. [Previous commentary](round-1/commentary/progress.md) preserved intact. No classification edits, new lead IDs or editorial acceptance claim.

## Round 2 — redirect in progress

Input pass-002 and verified current commentary. Reassess R1-09 against primary evidence.

## Round 2 redirect r02a • pass-002 handoff

[Review and recipes](redirect/r02a/handoff.md) and [seven-interval ledger](redirect/r02a/ledger.json). R1-09 reopened after a comparison of independently delimited post-transfer bytes and analysis of both copied paths to KIL. Propose six Static Code and six Static Data bytes. R2-01 separately reviews the AF95 byte in Data region 1917. No accepted changes, 12 bytes unknown. [Cave replay](redirect/r02a/run.log) completed the interrupted camera route. No toolkit issues found. Return both ready leads to disassembly.

## Round 3 — disassembly in progress

Input pass-002. Reopened R1-09 and new R2-01 require independent review against r02a.

## Round 3 disassembly • pass-003 • structural classification complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

87,043 Code and 306,189 non-code bytes. [Independent review](review3.py) and [results](review3.txt) use pass-002. [Annotations](apply3.py) are Static throughout. [State](state.json), [current](../maps/current.json) and [checkpoint](../maps/pass-003.json) agree. [Count check](report3.py) requires nonoverlapping evidence across the full file and preserves every prior region except split 1917. Internal validation, portable validation and [byte-identical rebuild](pass-003-verification.json) passed. [Toolkit report](toolkit-issues.md) • no toolkit issues found.

**R1-09 verified** • Pass-002 ruled out known entries, leaving structural role open. [Redirect comparison](redirect/r02a/handoff.md) reopened the claim. I counted the distance to the next specific-bank reference or saved fetch after all mapped terminating transfers lacking such an immediate anchor. This ignores intervening byte value, class and path, and bins distances through 32 and beyond. Eight of 362 absolute JMP sites had distance one. All eight encode RTS, including vector-backed 2367C. Only one other JMP site started with 60, independently supported at 1FEE7. None of 376 corresponding RTS, RTI or indirect jump sites had distance one. The remote post-RTS 60 at 19568 belongs to a coherent dispatch word B560. This checks a competing data role. The comparison is descriptive, since prior mapping and fetches influence anchor availability.

At files 007F0, 1C07D, 20C03 and 3D00B the next instruction is separately branched to, fetched or called. At 21231 and 23B18 the indexed bases start one later with two-bit selection. DB08 resembles the frame at DB09 but the animation cycles DB09–0C and file 23D3E calls the same DD45 helper followed by RTS. Each preceding jump leads to a stack-balanced return path (ordinary JSR contracts assumed). The local anchors, recurrent position across unrelated tasks and address parities, and known return equivalents support redundant RTS over an alignment byte or table prefix. The jumps bypass these endings. A separate entry would require a stacked return address. No entry, natural use, historical optimization or deadness claimed.

File 13E21–13E26 is generic Data. Stride-two demo durations first terminate at 13E20. The shared 495-byte suffix begins where the bank 17 branch condition loses its producer in bank 9. BEQ taken or LDA #$10 then BPL both reach local DDE8 KIL in the demo stream. Independent BPL fallthrough would require entry with N set, inconsistent with the load. The complete DE17 transition remains Code. No semantic fill or copy direction assumed.

**R2-01 verified** • Same comparison independently selects file 20FA5, previously counted as Data. AFC2 is also called at 22387 and returns at AFDF. File 20F99 loads AF96,Y with item values 0,1,2 selecting 28,30,38. Unsigned indexing cannot reach AF95 from this base. Retain 20FA6–20FD1 as Data, with internal grouping open. One reclassification, zero coverage gain. Revisit either lead only for contradictory code or consumer evidence.

[Progression checklist](scenarios.json) and [routes](gameplay.md) reviewed. Reused natural introduction and dialogue, edited later town, train, caves, encounter, finale, staff and terminal screen. All 2,377 ROM contexts in the [completed camera sample](redirect/r02a/contact1329.json) already start in pass-002 code, with zero aggregate drops. No new gameplay run or natural boss claim. Further replay cannot resolve source intent here. Commentary should update the seven returns, data boundary AF96 and copied fragment, then review the current source anew. No editorial acceptance implied.

|Physical bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|5915|2277|8192|0|
|PRG 1|5303|2889|8192|0|
|PRG 2|7195|997|8192|0|
|PRG 3|3036|5156|8192|0|
|PRG 4|5989|2203|8192|0|
|PRG 5|1809|6383|8192|0|
|PRG 6|6815|1377|8192|0|
|PRG 7|1516|6676|8192|0|
|PRG 8|1353|6839|8192|0|
|PRG 9|402|7790|8192|0|
|PRG 10|258|7934|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|4731|3461|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|6318|1874|8192|0|
|PRG 15|6642|1550|8192|0|
|PRG 16|7020|1172|8192|0|
|PRG 17|5822|2370|8192|0|
|PRG 18|0|8192|8192|0|
|PRG 19|789|7403|8192|0|
|PRG 20|0|8192|8192|0|
|PRG 21|0|8192|8192|0|
|PRG 22|0|8192|8192|0|
|PRG 23|484|7708|8192|0|
|PRG 24|0|8192|8192|0|
|PRG 25|0|8192|8192|0|
|PRG 26|3514|4678|8192|0|
|PRG 27|0|8192|8192|0|
|PRG 28|0|8192|8192|0|
|PRG 29|0|8192|8192|0|
|PRG 30|7182|1010|8192|0|
|PRG 31|4950|3242|8192|0|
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

## Round 3 — commentary and final editorial acceptance in progress

Input pass-003 verified, R1-09 and R2-01 accepted. All bytes structurally classified. Editorial acceptance and final redirect pending.

## Round 3 — commentary handoff · pass-003

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Readability review](../commentary/progress.md) and [final editorial acceptance](../commentary/editorial-audit.md) complete. Input and output remain [pass-003](../maps/pass-003.json). [Previous commentary](round-2/commentary/progress.md) preserved before changing baseline. R1-09 and R2-01 incorporated. Reviewed 2,053 entries and 3,433 unit segments, with 2,829 named units. Seven bypassed returns, the truncated branch tail and item parameter split are reflected in source. Updated dependent aliases, state handlers, data layouts and RAM roles. No deferred ranges or new structural leads. [Meaning limits](../commentary/uncertainties.md) remain. [Audit](../commentary/audit.json), fresh [byte-identical verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm) and [independent checks](checkcomment3.py) passed. No toolkit issues found. Final redirect remains with the coordinator.

## Round 3 — redirect in progress

Input pass-003 with accepted editorial audit. Check exact empty complement and final lead dispositions.

## Round 3 redirect r03a · pass-003 final handoff

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Empty complement](redirect/r03a/ledger.json) verified from state, current and pass-003. 87,043 code and 306,189 non-code bytes. [Final investigation](redirect/r03a/handoff.md) found no conflicting mapped destination or stored instruction context. All ten [leads](leads.json) verified, zero ready, proposed or accepted changes. [Editorial acceptance](../commentary/editorial-audit.md) and [byte-identical rebuild](../commentary/verification.json) remain current. [Progression](scenarios.json) includes edited encounters, staff and terminal screen. Natural completion and named boss identity remain unresolved. No new run. [Toolkit report](toolkit-issues.md) · no toolkit issues found.

## Coordinator terminal handoff · pass-003

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Three sequential rounds concluded at [r03a](redirect/r03a/handoff.md). All ten [leads](leads.json) are verified. The configured binary validated the internal store and current map. Independent interval checks found 2,053 contiguous evidence-bearing regions. Code includes 14,977 bytes with Observed provenance and 72,066 Static. The other 306,189 bytes comprise 174,422 Data, 131,072 Image and 695 Text. [Checkpoint verification](pass-003-verification.json), [editorial audit](../commentary/audit.json), [reading copy](../commentary/reading-after.asm) and [source verification](../commentary/verification.json) agree with the current inputs. Natural completion, boss identity, entry to the bypassed returns and some data subdivisions remain [uncertain](../commentary/uncertainties.md). [Toolkit report](toolkit-issues.md) · no toolkit issues found.

[Document selection](../archive-options.json) retains all three redirect handoffs, investigation plans and prior review conclusions. It omits six duplicate phase instruction files from the prior commentary copies. The [release check](gameplay.md) supports the game description. No archive, publication or cleanup was performed.
