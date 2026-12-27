# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Redirect r2 · pass-003

[Rejection review](redirect/r2/review.md), [residuals](redirect/r2/ledger.json), [credits](gameplay.md). No ready classification leads. R1-hold unchanged. Nine indirect jumps and stack patterns checked. All 37 independently classified isolated returns have direct or vector entries. C067 grid linked to D0F1 masks. Edited first place unlocks credits and initials. [Aggregate](redirect/r2/sample.json) covers 23 traced frames only, 0 aggregate losses at capacity zero, 1,903,002 detail drops intentional. E1C7 and BA68 in play, A033 in pair 4. No residual ROM PC. 

## Round 3 — pass-004 manual fallback

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

This counts the explicit user exception. Evidence-backed classification remains 196616 / 196624 (99.99593%), comprising 33,750 code (12,626 Observed including edited routes) and 162,866 non-code. Manual generic Data adds 8 bytes with unknown meaning, making 162,874 mapped non-code bytes including placeholders. No new execution or structural proof.

The user authorized only the exact pass-003 complement within a ten-byte cap. Rechecked decimal file offset and length pairs [[16,1],[8589,1],[15851,1],[16399,1],[53023,1],[100732,1],[122895,2]]. Four isolated $60 bytes remain ambiguous. In [14,0,1,15], file $1E00F + $10 encode LDX #$00 and $400F + $1E010 encode BNE $E005. NES-02 blocks split Code views. [R2 findings](redirect/r2/review.md) stand. [Leads](leads.json) R1-flow, R1-local, R1-grids, R1-tail verified, R1-hold still blocked on evidence or representation, no ready leads. [Toolkit issues](toolkit-issues.md) NES-01 buttons array workaround and NES-02 unchanged.

All PRG banks 0–15 now 8192 mapped / 0 unknown each. Manual counts are 1 in banks 0, 6, 12, 14 and 15 and 3 in bank 1. File $400F is the last byte of bank 1 after accounting for the header. Other PRG banks, header (16/0) and CHR banks 0–7 (8192/0 each) unchanged. All earlier region records preserved. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-004.json) match. map.validate passed and [rebuild](pass-004-verification.json) is byte-identical. 22G free, 4K scratch. Next commentary should migrate pass-003 review to [pass-004 source](../generated/pass-004/game.asm) and preserve the caveats.

[Manual fallback record](manual-fallback.md) gives each physical role and ambiguity.

## Redirect r3

Pass-004 retains all 1,009 prior region records by ID. Only the next ID and seven [Manual records](manual-fallback.md) changed. Compared [old](round-2/commentary/source/game.asm) and [current](../commentary/source/game.asm) assembly. Only the introductory note and seven storage comments changed. The branch target ReturnFromMenu is at $E005. No new labels, consumers, control paths or editorial issues emerged.

Reuse the [r2 rejection review](redirect/r2/review.md). The [site checks](redirect/r2/results) and [comparison](redirect/r2/comparison) still distinguish the six vector-backed returns from the four ambiguous $60 sites. The repeated OR routine gives no entry contract for the preceding byte. Residue and data remain viable alongside RTS. The two split instructions still lack contiguous physical operand views under [14,0,1,15]. The exception changes neither premise. No new test or gameplay replay warranted. Zero proposed or accepted.
