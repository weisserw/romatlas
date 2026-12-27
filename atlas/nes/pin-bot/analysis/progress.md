# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized workspace, no prior checkpoint or leads. Baseline pending.

Inspection and baseline verified, SHA-256 as workspace.json. [Baseline](../maps/baseline.json) raw only. No incoming leads. Mapper 119 reset at FF8C maps [14,0,1,15] via FF94. Early [samples](d1/intro.json) aggregate intact, classification pending.

Natural route to play via [menu](d1/l8.png), Start, B charge and release, flippers ([live](d1/live.json)). Post-edit probe activated both ball slots [multi](d1/multi.json). No aggregate overflow. NES-01 logged. Static candidate review in d1/walk.py, annotations pending.

Intermediate [pass-001](pass-001-verification.json) validated, byte-identical. 160246 classified, 36378 unknown. Further review identified overlapping BIT skips and bank 6/7 sound tables. Exact baseline of this batch remains in [pass-001 map](../maps/pass-001.json).

## Round 1 disassembly · incomplete

ROM classification: 85.33% (167789 / 196624 bytes classified; 28835 bytes unknown).
Code 26478, including 12605 observed bytes. Data 141311. Evidence 796/796.

|Bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3712|0|3712|4480|
|PRG 1|2136|3712|5848|2344|
|PRG 2|1049|6035|7084|1108|
|PRG 3|1562|5616|7178|1014|
|PRG 4|275|7007|7282|910|
|PRG 5|431|197|628|7564|
|PRG 6|2441|1630|4071|4121|
|PRG 7|589|5950|6539|1653|
|PRG 8|396|7493|7889|303|
|PRG 9|72|8001|8073|119|
|PRG 10|262|7763|8025|167|
|PRG 11|0|7775|7775|417|
|PRG 12|1470|6206|7676|516|
|PRG 13|895|6763|7658|534|
|PRG 14|6622|453|7075|1117|
|PRG 15|4566|1158|5724|2468|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|

[Internal state](state.json), [export](../maps/current.json), [pass-002 verification](pass-002-verification.json), [assembly](../generated/pass-002/game.asm). map.validate ok, checkpoint ok and byte-identical to workspace SHA-256. [Residual intervals](d1/residual.json) use decimal file offsets and exclusive ends. No incoming leads. Commentary pending. [Toolkit report](toolkit-issues.md) has one confirmed protocol mismatch NES-01, nonblocking.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) document natural and edited paths. Sampled suffixes only. [Runner](d1/play.py) helpers use the configured server. Reuse definitions through mem(), then execute the recorded steps, not the exploratory script footer. The first title path through frame 1757 used ineffective singular button calls (equivalent to empty arrays). Additional ineffective tests from 1757 with Select 8, empty 5, Start 20, empty 80, Start 3 reached unchanged menu [l9](d1/l9.json), then reverted. Initial separate 100-frame traced timing probe exceeded 10 s, excluded. Clear trace on restore. All listed route budgets completed. Capacity zero intentionally drops detail, aggregate_dropped zero. Files contain [summary, contextual roots] with [physical offset, CPU PC, four effective banks]. Ignore PCs below 8000 hex for ROM. Chosen aggregate files in order l8, live, drain, multi, over, finale, scores under d1. Includes artificial branches, not full coverage. Respect initial snapshot banks [14,0,1,15] on each edit branch. Menu + live + drain reached real points, upper and lower table and flippers. Gains on final natural flipper stretch 3161 to 3297 distinct instructions including RAM. Edited bonus continuation 3080 to 3503, animation to scores branch 1071 distinct. Do not retry incomplete bonus by setting state 30 alone. State 32 plus fade, timer and final-ball edits succeeded.

[Traversal](d1/walk.py) and [map batch](d1/build.py), [overlap and sound addendum](d1/extra.py) document original construction, not idempotent resume commands. Load state on resume. Vector words at physical 2000A yielded FF09, FF8C, FF38. Static discover_context over each entry returned 27, 2, 6 candidates respectively, no diagnostics, early stops at calls and stores. FF94 installs Y and Y+1 with C7/C6, EBA6 also remembers $01, FE80 saves/restores caller pair for $0010 indirect dispatch. Thus use [14,even,even+1,15] for paired entry contracts and keep fixed paths independent of unspecified switched slots. Follow official direct flow, validated switchable JMP rows and coherent frame entries ($818A indexed by $04 in normal 0/1 pair), with no fixed-to-switched extrapolation without a contract. Stop at indirect jumps. A014's transition countdown counterpart to A047 shares the progression path and rejoins the frame loop. Bank 6 A000 points at data, excluded. AD7C after ORA, A0B4 after BNE and B284 after BCC do not fall through. Physical 400F would require discontiguous instruction storage, left unresolved. Scores sample alone proves overlapping BIT and LDA at A599/A59A. Canonical BIT pair covers operand entries. Context variants remain in local roots. Static code has structural confidence only.

[Gap review](d1/gaps.py) checked adjacent routines, same-pair indexed references, repeated grids, masks, arithmetic pages and apparent long decodes. Repeated C1 04/08, B0 plateaus and 20-step ramps account for misleading legal runs. Map evidence records bounds, generic fallback and stronger roles. Voice proof at 1413F uses all nonzero word addresses plus A010 physical delta. Advance by one or by three on 0E,count,value until 0E,00 inclusive. Sorted starts at 14223 through 179F0, each exact next boundary, last ends 17E6F. CHR classification follows header geometry and separate PPU storage, not CHR RAM observations. No trailing raw bytes counted.

Redirect priorities include bank 5 code-like runs and repeated suffixes (compare pairs 2/3 through 12/13 at relative 3F89, distinguish shared fragments from called entries), indirect music commands feeding B60F, fixed calls into pair 0/1 via $01 tracking, and the possible alternate speech packer at 14199. Need entry and end constraints on fragment copies and bank-specific callers before extending ordinary flow. Check short inline data and remaining numeric grids in the residual list. For progression isolate natural Solar trigger and obstacle handling through $06B7, $DB and state 50 onward. Current bonus event establishes no particular enemy. No terminal exhaustion claim.

## Round 1 — commentary active

Input pass-002, no lead IDs consumed or produced. Current-source review pending.

## Round 1 · commentary complete on pass-002

[Scope and source](../commentary/progress.md), [verified rebuild](../commentary/verification.json), [reading copy](../commentary/reading-after.asm), [redirect questions](../commentary/uncertainties.md). All classified source reviewed, no ranges deferred. ROM identity verified. Structural coverage unchanged at 167789/196624. No new gameplay or toolkit findings. Final editorial audit pending.

## Round 1 — redirect active

Input pass-002 and [commentary questions](../commentary/uncertainties.md). No incoming lead IDs.

## Round 1 — redirect complete on pass-002

[Leads](leads.json) R1-flow, R1-grids, R1-local and R1-tail ready for independent disassembly review. R1-hold blocked. [Ledger](redirect/r1/ledger.json) partitions all 28,835 unknown bytes in 140 original intervals with role proposals and base references. 28,827 proposed (7,272 code and 21,555 stored data including copied fragments), zero accepted in redirect. Map and verified source unchanged, 167,789 classified. [Notes](redirect/r1/notes.md) document indirect closure, paired call restoration, 26 sound words, templates, repeated suffixes, data checks and eight held bytes. Review copied storage vs intact routine boundaries separately. Scripts are pass-specific. Use ledger and notes after state changes instead of rerunning.

[Edited FF-stage route](gameplay.md) found variant 3 replacing one zone, and 12 contextual instruction starts at $18E2..18F7. No evidence of an additional terminal route. [Toolkit issues](toolkit-issues.md) one known input bug with workaround and one new missing feature NES-02 blocking noncontiguous code views. No other new issues. 22G free at handoff. Proceed to disassembly, no exhaustion claim.

## Round 2 — disassembly active

Input pass-002. Review R1-flow, R1-grids, R1-local, R1-tail and check representation limits in R1-hold.

## Round 2 disassembly · incomplete

ROM classification: 100.00% (196616 / 196624 bytes classified; 8 bytes unknown).
Code 33750, including 12626 observed bytes across natural and edited routes. Data 162866. Evidence 1009/1009.

|Bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|5319|2872|8191|1|
|PRG 1|3449|4740|8189|3|
|PRG 2|1049|7143|8192|0|
|PRG 3|1609|6583|8192|0|
|PRG 4|275|7917|8192|0|
|PRG 5|2124|6068|8192|0|
|PRG 6|2823|5368|8191|1|
|PRG 7|589|7603|8192|0|
|PRG 8|396|7796|8192|0|
|PRG 9|72|8120|8192|0|
|PRG 10|429|7763|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|1537|6654|8191|1|
|PRG 13|895|7297|8192|0|
|PRG 14|6932|1259|8191|1|
|PRG 15|6252|1939|8191|1|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|

[Review and corrections](d2/review.md), [lead outcomes](leads.json). Verified R1-flow, R1-local, R1-grids and R1-tail, +7272 code and +21555 data. R1-hold blocked at file 10, 218D, 3DEB, 400F, CF1F, 1897C, 1E00F, 1E010. Seek independent boundary evidence for isolated 60 bytes. NES-02 blocks split instruction views. [Toolkit](toolkit-issues.md) also records NES-01 with buttons array workaround. No new issues. Reused [gameplay](gameplay.md) and [scenarios](scenarios.json), edited timing alternatives repeated variant 3. No productive extension apparent.

[State](state.json) and [export](../maps/current.json) match [pass-003 map](../maps/pass-003.json). map.validate ok. [Assembly](../generated/pass-003/game.asm) [verified](pass-003-verification.json) byte-identical SHA-256 549575dae837426ba964c74f09fd11ee49fdaf82ae2669c157de5612bf76ff70. 22G free, no bulk scratch. Next commentary should migrate prior reading copy and review new ranges. No terminal exhaustion claim.

## Round 2 — commentary active

Input pass-003, migrate pass-002 review. No new leads.

## Round 2 — commentary complete on pass-003

[Prior review preserved](round-1/commentary/progress.md), [current inventory and examples](../commentary/progress.md), [verified rebuild](../commentary/verification.json), [reading copy](../commentary/reading-after.asm). All classified source reviewed, no deferred work. Classification unchanged at 196616/196624. [Redirect questions](../commentary/uncertainties.md) cover R1-hold and NES-02. No new gameplay or tooling findings. Final editorial audit pending.

## Round 2 — redirect active

Input pass-003, review R1-hold and changed evidence from commentary.

## Round 2 — redirect r2 incomplete

[Rejection review](redirect/r2/review.md), [exact ledger](redirect/r2/ledger.json), [leads](leads.json), [new credits route](gameplay.md), [aggregate notes](investigation.md). Input pass-003 unchanged, 0 proposed and accepted. 33,750 code and 162,866 data. Four ambiguous returns remain after cross-site, stack and index checks. Four structurally known split instruction bytes blocked by NES-02. No ready leads. [Toolkit](toolkit-issues.md) one confirmed bug NES-01 with workaround, one missing feature NES-02, no suspected bugs. No new issues. 22G free, 4K scratch. Coordinator review pending.

## Round 2 — coordinator rejection decision and final editorial review

Pass-003 unchanged. Accept [r2 review](redirect/r2/review.md) for terminal incomplete classification. I checked [byte neighborhoods and control transfers](redirect/r2/results), [test scope](redirect/r2/test.py), [comparison](redirect/r2/comparison), the assembly and mapping.rs 139–151, 206–231. The apparent duplicated DDDB return at A166 belongs to a branch before the matching OR routine. Only that routine matches independently. A jump before C17D, two complete sprites before DDDB, a completed carry exit before AF0F and a masked eight-entry row before A96C bound the gaps but supply no contract for another return or a specific trailer. All six comparable accepted returns without direct edges do have vector slots. This does not require a caller for static classification. Here the repeated opcode across unlike layouts cannot discriminate residue from a stub. Indexed ranges, stack probes and exact and biased hits supply no stronger constraint. The two split decodes have supported semantics, but the mapper requires successive physical operand offsets, incompatible with both slot transitions. No supported change of view preserves those instructions. Avoid unrelated data roles. R1-hold stays unresolved, reopen on new structural evidence or split-view support. No productive pending research or ready leads. The first-place credits route supersedes prior uncertainty. Complete final editorial checks including contact lookup, credits and guidance corrections before handoff.

## Round 2 — terminal handoff, ROM incomplete

ROM classification: 100.00% (196616 / 196624 bytes classified; 8 bytes unknown).

Rounded display only. [Pass-003](pass-003-verification.json) remains current. Independently counted 33,750 code (12,626 Observed including edited routes) and 162,866 data across 1,009 nonoverlapping annotated regions. All share the input identity. Store and stock map validation passed. Frozen commentary map, phase1 state, internal store and current map match pass-003. [Editorial findings](../commentary/editorial-audit.md), [audit](../commentary/audit.json), [verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) complete for this source. Byte-identical rebuild, 1,016 reviewed regions including gaps and 1,513 units.

[Leads](leads.json) R1-flow, R1-grids, R1-local and R1-tail verified. R1-hold remains resumable at [these offsets](redirect/r2/ledger.json). File 218D, 3DEB, CF1F, 1897C are isolated 60 bytes. File 1E00F with 10 and 400F with 1E010 are split instructions. [Toolkit report](toolkit-issues.md) NES-01 has a controller workaround. NES-02 prevents split Code views. [Rejection decision](redirect/r2/review.md) stands after editorial corrections. No ready leads or ongoing phase. Natural Solar progression remains uncertain. [Document selection](../archive-options.json) retains all additional findings and handoffs, excluding only superseded instruction templates from the previous commentary copy. No archive or publication performed.

## Round 3 — pass-004 manual fallback

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

This counts the explicit user exception. Evidence-backed classification remains 196616 / 196624 (99.99593%), comprising 33,750 code (12,626 Observed including edited routes) and 162,866 non-code. Manual generic Data adds 8 bytes with unknown meaning, making 162,874 mapped non-code bytes including placeholders. No new execution or structural proof.

The user authorized only the exact pass-003 complement within a ten-byte cap. Rechecked decimal file offset and length pairs [[16,1],[8589,1],[15851,1],[16399,1],[53023,1],[100732,1],[122895,2]]. Four isolated $60 bytes remain ambiguous. In [14,0,1,15], file $1E00F + $10 encode LDX #$00 and $400F + $1E010 encode BNE $E005. NES-02 blocks split Code views. [R2 findings](redirect/r2/review.md) stand. [Leads](leads.json) R1-flow, R1-local, R1-grids, R1-tail verified, R1-hold still blocked on evidence or representation, no ready leads. [Toolkit issues](toolkit-issues.md) NES-01 buttons array workaround and NES-02 unchanged.

All PRG banks 0–15 now 8192 mapped / 0 unknown each. Manual counts are 1 in banks 0, 6, 12, 14 and 15 and 3 in bank 1. File $400F is the last byte of bank 1 after accounting for the header. Other PRG banks, header (16/0) and CHR banks 0–7 (8192/0 each) unchanged. All earlier region records preserved. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-004.json) match. map.validate passed and [rebuild](pass-004-verification.json) is byte-identical. 22G free, 4K scratch. Next commentary should migrate pass-003 review to [pass-004 source](../generated/pass-004/game.asm) and preserve the caveats.

[Manual fallback record](manual-fallback.md) gives each physical role and ambiguity.

## Round 3 — pass-004 commentary handoff

[Readability complete](../commentary/progress.md) across 1,016 regions and 1,513 units. [Previous commentary](round-2/commentary/progress.md) preserved. Retained contact, guidance and credits corrections. Seven Manual Data records now explain the split LDX and BNE under [14,0,1,15] and four ambiguous $60 boundaries. Eight placeholder bytes count toward mapping only. Evidence remains 196616 / 196624. [Uncertainties](../commentary/uncertainties.md) include natural Solar progression. No deferred source or new leads. [R1-hold](leads.json) remains blocked on independent evidence or NES-02 support. Fresh [verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Next redirect on [pass-004](../maps/pass-004.json), then coordinator editorial acceptance.

## Round 3 — pass-004 redirect closure

[Delta review](investigation.md#redirect-r3) found no new editorial issue or actionable [lead](leads.json). Zero proposed or accepted. Mapping covers 196624 / 196624 including eight [Manual bytes](manual-fallback.md). Evidence-backed coverage remains 196616 / 196624. [R2 review](redirect/r2/review.md) stands. R1-hold stays blocked pending independent evidence for four isolated $60 bytes or NES-02 support for two split instructions. Natural Solar progression remains uncertain. No new toolkit issues. 22G free, 4K scratch. Ready for coordinator audit.

## Round 3 — terminal handoff under the authorized exception

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

[Pass-004](pass-004-verification.json) is final under the exception. Independent comparison preserved all 1,009 pass-003 records. The evidence-backed total is 196,616 bytes, with 33,750 code and 162,866 non-code. Observed execution covers 12,626 code bytes including edited scenarios. The [eight Manual bytes and bank totals](manual-fallback.md) are separate. File $400F falls in bank 1 after subtracting the header. The corrected tally assigns three bytes to that bank and zero to bank 2. No physical annotation changed during this correction.

Store and stock map validation passed. The internal state, current map, checkpoint and both frozen commentary inputs share SHA-256 47d61d15df633dffa0f1869d08edc75842d0c0907814f47f164ebaa5b01cf210. The [strict audit](../commentary/audit.json) passed for 1,016 regions and 1,513 units. The [commented source](../commentary/source/game.asm) [rebuilt](../commentary/verification.json) byte-identically to the unchanged input, SHA-256 549575dae837426ba964c74f09fd11ee49fdaf82ae2669c157de5612bf76ff70. [Reading copy](../commentary/reading-after.asm) refreshed. [Editorial findings](../commentary/editorial-audit.md) leave no pending source work.

[R3 closure](investigation.md#redirect-r3) stands. [R1-hold](leads.json) remains unresolved structurally. No new leads. NES-01 has a controller workaround and NES-02 still limits split instruction views. [Known limits](../commentary/uncertainties.md) include natural Solar progression. [Archive options](../archive-options.json) retain the manual record and prior handoffs, omitting only six superseded instruction templates. The [game profile sources](gameplay.md) support the existing English manual spelling, US year and gameplay feature. 22G free, 4K scratch. No archive, publication or cleanup performed.
