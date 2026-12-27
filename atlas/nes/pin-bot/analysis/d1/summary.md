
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
