# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round1 disassembly — active easy-gain batch
Validated cartridge layout and vectors; baseline generated/verified byte-identically. Bank-aware discovery from reset $FFED at file$1FFFD, NMI$E8E9 at$1E8F9, IRQ$F74E at$1F75E, merged with saved actual fetch contexts. Initial graph has1,224 unique starts/2,459bytes; two unresolved indirect dispatch sites physical127891 ($1F393),129098 ($1F84A). Static control-flow successors are hypotheses until reviewed/annotated, observed starts have separate saved fetch evidence. References and bank context retained in round1-disassembly/discovery-observed-*.json; actual contexts in contexts.json. No ready leads preexisted.

Physical CHR section is independently mapped PPU pattern-image storage ($20010–$4000F inclusive); not CPU code. PRG maximal uniform runs scanned within8KiB boundaries, with adjacent bytes and candidate overlap check planned in annotate.py; generic non-code classification does not claim exact semantic fill purpose or original object layout. Nonuniform mixed PRG remains subject to code/data investigation, not generic fallback by absence of execution.

Game identified locally as Desert Commander. Manual sources in gameplay.md yield free selection of all5 scenarios; no arbitrary RAM edits required for later-area visit. First Battle battlefield visibly confirmed battle-first2.png atframe1843, banks[12,13,14,15]. Force screen banks[10,11,14,15]. Current bounded mechanics route is A, B, Select, B, Start, with explicit full-array presses/releases and screenshots per action. Distinct scenario visits then planned from durable select-level.snapshot.json. Terminal/victory RAM contract unknown; follow pointer/control-flow consumers in redirect if not established by current bounded play.

### Terminal shortcut bounded result
All5 scenario maps and representative menus visited; no ending claimed. ending_shortcut.py restored natural select-level snapshot, entered force setup, used documented Controller2 editing (Down held150frames, Left10, A10, each followed10 neutral). ending-force-remove-hq.png and ending-before/after-ram.json retain result. Cursor/force bookkeeping changed ($A0:1→0, $A1:0→8, $AF:0→16 among timer/display changes); this does NOT establish which force count changed, a headquarters-removal capability, or the victory predicate. Earlier informal "decrement succeeded" inference withdrawn: total/count direction is unresolved. Clean force snapshot restored and both ports released. No RAM/register patches made. Missing prerequisite for useful victory shortcut: derive unit-record/force-count layout and victory test (headquarters destroyed versus all-force count), then patch only supported RAM fields from clean tactical snapshot and inspect actual terminal execution. Concrete redirect question, not arbitrary RAM brute force; unvisited ending remains explicit.

### Static connected dispatch slice
Physical127852 JSR CPU$F36B; following12bytes are six little-endian target-looking words, ending exactly at separately supported dispatcher127867. Dispatcher saves Y in$4F, doubles A, pops return address into$4D/$4E, reads low/high word atreturn+1+2A then JMP($004D). This supports non-code role for exact inline12-byte gap, independently of unresolved full selector domain. No pointer target alone is code evidence. dispatch1-caller.json contains sequential decoding across inline data solely for inspection; unofficial-looking inline decodes are NOT code claims. dispatch1-prefix.json also deliberately begins in preceding inline words and is not an accepted code boundary. Actual candidate instruction starts and annotations are authoritative. Further indirect site129098 loads A=$0D,Y=$0C then JMP($0010); physical129055 is another indirect barrier in merged graph. Redirect should recover bounded selector/pointer setup contracts, associated tables and connected handlers with proper effective banks.

## Round 1 disassembly complete — incomplete ROM

ROM classification: 72.10% (189005 / 262160 bytes classified; 73155 bytes unknown).

Exactly one substantive disassembly pass completed. Current store analysis/state.json and map maps/current.json match checkpoint maps/pass-001-handoff.json. Verification analysis/pass-001-handoff-verification.json: ok=true, byte_identical=true; generated/pass-001-handoff. Map SHA256 8883835c39b044f2df6b9b156732b3785b1cc9ad91b183ce0c1a61569329bbe4. Baseline and all intermediate checkpoints preserved. ROM SHA256 rechecked unchanged 1cd7a5fa9dde52db39e3851fcdafd8b1f98f42a46100af57fb290974a78f2617.

Classified 8447 code bytes and 180558 non-code bytes in 370 evidence-bearing regions; annotation evidence coverage is 370/370 regions. Provenance totals: Observed 7207 bytes, Static 181798 bytes. Actual saved runtime root coverage: 3698 distinct physical opcode starts in 4779 contextual records; this is separate from classification. No RAM/register edits were performed; scenario restores retain natural provenance, and static handlers do not claim natural selection.

Substantial gains: validated vector/context graph, all128KiB CHR as image storage, exact maximal uniform PRG non-code runs (49,452bytes), header16bytes, vector6bytes, inline dispatch12bytes. Tactical movement/attack-selection slice added1682bytes; connected six-entry dispatch handler/record-clear contracts added52bytes. Handler slice128008 onward is already partly classified; no pointer-only code claim. Table extent/role is separately grounded by return-address consumer and exact next-function boundary.

Gameplay: allfive scenarios visibly visited (scenarios.json). FirstBattle HQ command panel, force statistics/music menu, movement destination selection and confirmation exercised. Later distinct scenarios and command panels sampled. move-range.png, move-target.ppm, move-executed.png show the movement route; attack-target.png captures subsequent next-unit/attack-menu attempt. No successful combat animation or victory/ending observed. Practical terminal shortcut force-customization attempt changed bookkeeping but did not establish HQ removal or victory predicate; clean snapshot restored. Investigation ledger explains the withdrawn decrement interpretation.

Bounded stopping rationale: title/menu/scenario/command/force/movement systems now have reproducible representative routes. Repeating these has low new prospect. Successful combat/terminal exposure needs a tactical unit-record/position/victory RAM contract; no known safe state patch or direct battle encounter recipe was established. Redirect should derive that contract from bank12/13 control/data flow, then use targeted RAM edits from clean snapshots. Other productive redirect tasks are return-address dispatch stream records and bank-context pointer dispatch at physical129055/129098; current graph records precise barriers. This is an easy-gain handoff, not terminal exhaustion or a complete rejection review. No universal missing-caller requirement imposed; nonuniform unknown PRG remains ambiguous after this bounded initial pass.

Exact unknown complement and per-bank counts: round1-disassembly/counts-final.json. Current source commentary has not run; semantic labels and readable behavior remain next phase. Toolkit: one confirmed documentation/API validation bug NES-001; no blocking bug, no toolkit edits. See toolkit-issues.md. Disk checked30GiB free; exploratory evidence roughly100MiB scale, no deletion/cleanup.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG00|0|0|0|8192|
|PRG01|0|2159|2159|6033|
|PRG02|0|0|0|8192|
|PRG03|82|6445|6527|1665|
|PRG04|0|0|0|8192|
|PRG05|0|5901|5901|2291|
|PRG06|240|1789|2029|6163|
|PRG07|0|3856|3856|4336|
|PRG08|0|5449|5449|2743|
|PRG09|0|6272|6272|1920|
|PRG10|32|0|32|8160|
|PRG11|333|5845|6178|2014|
|PRG12|2413|0|2413|5779|
|PRG13|1534|1259|2793|5399|
|PRG14|424|7045|7469|723|
|PRG15|3389|3450|6839|1353|
|CHR00|0|8192|8192|0|
|CHR01|0|8192|8192|0|
|CHR02|0|8192|8192|0|
|CHR03|0|8192|8192|0|
|CHR04|0|8192|8192|0|
|CHR05|0|8192|8192|0|
|CHR06|0|8192|8192|0|
|CHR07|0|8192|8192|0|
|CHR08|0|8192|8192|0|
|CHR09|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

## Round 2 disassembly complete

ROM classification: 100.00% (262148 / 262160 bytes classified; 12 bytes unknown).

Accepted73143bytes (24528Code/48615Data) in393new Static regions, preserving all370prior regions exactly; total763regions,32975Code/229173non-code. Active manifest independently reviewed, all14588graphinstruction records redecoded with exact contexts. Local corrections:64byte menu attribute routine51924..51988 and158byte heading renderer101300..101458 were incorrectly proposed as Data; classified Code using sibling and consumer/control contracts. Single00 physical32783 rejected as Data and retained unknown. Prior11residuals retained:9720+1,84172+1,84229+1,100081+3,104226+1,131078+4. Review/corrections/annotation records in round2-disassembly/.

R1-X01..X06 verified with localized corrections; preserved prior natural five-scenario exploration and artificial combat/victory evidence, no unchanged gameplay reruns. Naturalcaller/reachability not asserted by static gain. Existing scenario checklist remains current. No obvious useful runtime continuation for isolated residuals; uncertainty and exact missing structural constraints at round2-disassembly/structural-review.md. This is an incomplete easy-gain handoff, not terminal exhaustion. Full current-source commentary required for new classifications.

map.validate passed. Fresh checkpoint maps/pass-002-disassembly.json and generated/pass-002-disassembly/; verification analysis/pass-002-disassembly-verification.json. Configured binary used throughout; input unchanged. Counts/per-bank/unknown ledger round2-disassembly/counts-final.json. Toolkit NES-001 remains in toolkit-issues.md; no new toolkit issues found. No toolkit edits, archive, cleanup/deletion, publication or goal status. Disk approximately30GiB free.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG00|1019|7173|8192|0|
|PRG01|2876|5315|8191|1|
|PRG02|4508|3684|8192|0|
|PRG03|490|7701|8191|1|
|PRG04|0|8192|8192|0|
|PRG05|0|8192|8192|0|
|PRG06|1958|6234|8192|0|
|PRG07|0|8192|8192|0|
|PRG08|0|8192|8192|0|
|PRG09|0|8192|8192|0|
|PRG10|3051|5139|8190|2|
|PRG11|911|7281|8192|0|
|PRG12|7790|398|8188|4|
|PRG13|5152|3040|8192|0|
|PRG14|884|7308|8192|0|
|PRG15|4336|3852|8188|4|
|CHR00|0|8192|8192|0|
|CHR01|0|8192|8192|0|
|CHR02|0|8192|8192|0|
|CHR03|0|8192|8192|0|
|CHR04|0|8192|8192|0|
|CHR05|0|8192|8192|0|
|CHR06|0|8192|8192|0|
|CHR07|0|8192|8192|0|
|CHR08|0|8192|8192|0|
|CHR09|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

## Round 3 disassembly complete

ROM classification: 100.00% (262149 / 262160 bytes classified; 11 bytes unknown).

R2-R01 independently verified and accepted: physical32783 one byte Static Data, ConfigurationBankGateByte. Exact consumer AD FF BF F0 14 at physical25627 CPU$A40B in PRG[2,3,14,15]; BEQ next$A410+$14=$A424. Corrects prior prose F0 12, preserving immutable history. Direct ROM consumer proves one-byte gate role; original purpose/natural reachability unresolved. All763 prior regions preserved exactly; total764regions,32975Code/229174non-code. Exact residuals:9720+1,84172+1,84229+1,100081+3,104226+1,131078+4. See round3-disassembly/structural-review.md and counts-final.json.

Existing natural five-battle and artificial combat/victory evidence reused; no unchanged runtime repetition. No further connected unclassified extent supported. Incomplete easy-gain handoff, not terminal exhaustion. Next separate current-source commentary must reconcile newly accepted byte and stale Unknown explanation; maintained source remains unchanged SHA97eb3fb6bb429662fa35bbbc552fe210a01b564d59c6b853fb7907bc7cacc0c3. Final editorial pending.

map.validate passed; fresh checkpoint maps/pass-003-disassembly.json and generated/pass-003-disassembly verified ok=true,byte_identical=true in analysis/pass-003-disassembly-verification.json. Input unchanged. Toolkit report analysis/toolkit-issues.md retains NES-001; no new toolkit issues found. No toolkit changes, cleanup/deletion, archive, publication or goal status. Disk29GiB free; no disposable scratch/captures created.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG00|1019|7173|8192|0|
|PRG01|2876|5315|8191|1|
|PRG02|4508|3684|8192|0|
|PRG03|490|7702|8192|0|
|PRG04|0|8192|8192|0|
|PRG05|0|8192|8192|0|
|PRG06|1958|6234|8192|0|
|PRG07|0|8192|8192|0|
|PRG08|0|8192|8192|0|
|PRG09|0|8192|8192|0|
|PRG10|3051|5139|8190|2|
|PRG11|911|7281|8192|0|
|PRG12|7790|398|8188|4|
|PRG13|5152|3040|8192|0|
|PRG14|884|7308|8192|0|
|PRG15|4336|3852|8188|4|
|CHR00|0|8192|8192|0|
|CHR01|0|8192|8192|0|
|CHR02|0|8192|8192|0|
|CHR03|0|8192|8192|0|
|CHR04|0|8192|8192|0|
|CHR05|0|8192|8192|0|
|CHR06|0|8192|8192|0|
|CHR07|0|8192|8192|0|
|CHR08|0|8192|8192|0|
|CHR09|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

## Round 4 disassembly complete

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

Accepted R3-R01 physical131078+4 generic Static Data. Independent reset JMP endpoint, hardware NMI word boundary and aligned triple E8E9 repetition support the exact interval; legal SBC decoding supplies no competing supported code contract. No extended-vector table, generator, observed read or natural use claim. See round4-disassembly/structural-review.md and counts-final.json. All764 prior regions preserved; 765 regions total,32975Code/229178non-code. Remaining9720+1,84172+1,84229+1,100081+3,104226+1 remain locally ambiguous. No other interval forced.

Existing all-five-battle natural and artificial combat/victory evidence reused; no useful changed runtime question. Easy-gain handoff incomplete, not terminal exhaustion. Separate commentary next must reconcile newly classified four bytes and stale Unknown explanation near source26200; maintained source SHA3850efa9c8b189e05df8cdda0635fb1d408690193e2025c094a0c36b65f494cc preserved. Final editorial pending. Fresh map.validate and checkpoint pass-004-disassembly verify ok=true/byte_identical=true; map SHA6f0dd4d3cbd72fd47a08f9c83c30c8027144eb0ac4a69943f161a9c2462f5fec. Input unchanged. Toolkit report analysis/toolkit-issues.md retains NES-001; no new toolkit issues found. No toolkit edits, cleanup/deletion, publication, archive or goal status. Disk29GiB free; no disposable scratch directory/captures created.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG00|1019|7173|8192|0|
|PRG01|2876|5315|8191|1|
|PRG02|4508|3684|8192|0|
|PRG03|490|7702|8192|0|
|PRG04|0|8192|8192|0|
|PRG05|0|8192|8192|0|
|PRG06|1958|6234|8192|0|
|PRG07|0|8192|8192|0|
|PRG08|0|8192|8192|0|
|PRG09|0|8192|8192|0|
|PRG10|3051|5139|8190|2|
|PRG11|911|7281|8192|0|
|PRG12|7790|398|8188|4|
|PRG13|5152|3040|8192|0|
|PRG14|884|7308|8192|0|
|PRG15|4336|3856|8192|0|
|CHR00|0|8192|8192|0|
|CHR01|0|8192|8192|0|
|CHR02|0|8192|8192|0|
|CHR03|0|8192|8192|0|
|CHR04|0|8192|8192|0|
|CHR05|0|8192|8192|0|
|CHR06|0|8192|8192|0|
|CHR07|0|8192|8192|0|
|CHR08|0|8192|8192|0|
|CHR09|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|


User-directed fallback disassembly: exact seven-byte complement classified Manual generic Data of unknown meaning; prior structural ambiguity retained. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). See user-fallback-disassembly/handoff.md and counts-final.json for exact ranges, authority, per-bank counts, prior evidence and fresh byte-identical pass-006-user-fallback verification. No new runtime or redirect investigation; other gates remain separate.
