# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

### Round 1 structural review and replay

Physical offsets include the 16-byte header. The three words at 4000A lead to $F1AF, $F151, and RAM $00E3. Reset disables video and waits for vblank, initializes stack, clears RAM and enables rendering. NMI saves all registers, enters the guarded DMA/controller path and dispatches scenes once per frame. IRQ fetches in RAM were excluded. [Static-only discovery](discovery1.json) returned 28 candidates and zero diagnostics, with direct PPU references and conservative barriers at calls. [flow1.py](flow1.py) supplements discovery from the accepted contextual instruction events in traces/*.json, rejecting mismatched offsets. [prepare1.py](prepare1.py) groups contiguous physical instruction spans with common CPU aliases, preserving known bank slots. Full effective mappings remain in the traces. Analysis scripts describe the pass on its original evidence, not idempotent replay commands against an annotated map.

The MMC3 pair helpers at $F9DA..$FA17 select even IDs $20..$3E, masked to 0..30. $FA18 saves the $A000 tag on a software stack and writes slots 7 and 6 with consecutive pages in inverted PRG mode. $FA3B restores. $FA6D changes only $A000. Code contracts use fixed $E000 bank 31 and $8000 bank 30 in inverted mode, and paired even/odd slots at $A000/$C000 for paired routines. Cross-window hypotheses are limited to corresponding paired entry contracts. Single-slot mappings in samples remain distinct. Fixed shims show select/call/restore or tail transfers. No cross-context runtime edges were inferred from snapshot loads. 

The $F425 routine pulls both bytes of the JSR return, doubles A and uses Y to read a vector at return+1+2*A, then JMP ($000A). Treat those calls as barriers. 59 adjacent vector spans were bounded by the next handler's entry or by the repeated dispatcher signatures (notably AD C1 03 / JSR at 08B46 onwards). Dispatch targets lead to coherent blocks and shared return paths. Excluded false fallthrough after forced branches, e.g. $18956 to preserve indexed constants, $1945E to preserve actor pointers and $096C2 to protect two sound IDs. No overlap, unsupported decode or table conflict in final traversal. 18192 instruction starts accepted in total. Exact predecessors, including calls, branch targets and shims, are recorded in pass1-paths.json.

For generic data checked local consumers, boundaries, bank IDs, recurring command and tile patterns, opcode-density islands, control targets and branch conflicts. $10656 follows the dialogue writer. The text alphabet D0..E9 decodes the opening seen on screen, interspersed with control bytes and indexes in banks 8–9. OAM builder at $A02E in bank 10 indexes the pointer-rich area after the RTS sequence at $14120. Banks 18–25 have long repeated cells, screen commands, strided addresses and attribute runs, with code starting at $27BB7 and $2FD88 split out. Sound bank 26 dispatches high nibbles of indirect stream bytes, followed by ascending pointers and command records repeated across 27–29. Generic data does not assert exact individual stream boundaries. CHR is separate PPU pattern storage. Header and vectors independently bounded.

Natural replay reached the same area 1 dialogue as the fast route. $B229 in bank 14 selects the intro for $59=1 while $28 bit 7 is clear. The RAM-edited scene index 7 or a later area bypasses this. $CE96 in bank 17 initializes map and actor state. Bank 30 $821E uses six-byte records at bank 17 $D7E8 indexed by $6E to seed $5B,$5C,$73..76 then sets $45=$5B+1. Sampled selectors gave several distinct mechanics. Selector experiments alone do not prove the table extent. Finale $20=6 dispatches $A036 bank 14. Follow $A9D0 there for its trigger. [Terminal capture](../traces/final.ppm) confirms THE END, without proof of a natural boss victory. Timed-out exploratory startup was superseded by reset and frame-bounded routes. Trace windows clear history before stepping, retain aggregates only, and all reported zero aggregate drops. Counts in scenarios.json are per sample, not additive. No repeat of timed-out all-frame tracing is needed.

No redirect lead IDs were provided. The next questions need indirect object index bounds, cross-bank call contracts or full transition prerequisites rather than more repetitions of the same gameplay windows. This is an easy-gain handoff, not terminal exhaustion.

### Redirect r01a on pass-001

[Evidence and remaining distinctions](redirect/r01a/handoff.md). [Ledger](redirect/r01a/ledger.json) captures all 210 input gaps and their map neighbors. Ready R1-01..08, blocked R1-09. No map or commentary edits.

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

## Round 2 redirect r02a • pass-002 handoff

[Review and recipes](redirect/r02a/handoff.md) and [seven-interval ledger](redirect/r02a/ledger.json). R1-09 reopened after a comparison of independently delimited post-transfer bytes and analysis of both copied paths to KIL. Propose six Static Code and six Static Data bytes. R2-01 separately reviews the AF95 byte in Data region 1917. No accepted changes, 12 bytes unknown. [Cave replay](redirect/r02a/run.log) completed the interrupted camera route. No toolkit issues found. Return both ready leads to disassembly.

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
