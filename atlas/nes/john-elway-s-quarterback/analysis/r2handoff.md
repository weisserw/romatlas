## Pass 002 · incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Rounded up. 16,660 code and 48,891 data including header. All 463 regions carry evidence. CNROM PRG [0,1,2,3] fixed, CPU minus $7FF0 gives physical file offset. Ends exclusive.

|Bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|4545|3647|8192|0|
|PRG 1|4707|3485|8192|0|
|PRG 2|3759|4433|8192|0|
|PRG 3|3649|4542|8191|1|
|CHR 0..3 each|0|8192|8192|0|

* T03 verified. [Title run](r2title.py) and [accepted starts](../traces/r2title.json) confirm natural state 3 and all 15 instructions at $989B..98B7 including timer cutoff, masked load, both returns. File $18A3..18CB splits into four actor words, 28 observed code bytes and four colors. $98D8 transition and further timer increment at $9909 explain state 3 timing. Supersedes old sequence description. No retry needed.
* T04 verified structurally. File $1868..1882 splits 16/6/4. Even mask and paired loads give eight coordinate pairs. Saved positive phase before increment excludes 7 and addresses $9868..986D inclusive. $986E sets $37 to four before $9872 in the same manner as $9782 sets $64 before calling it. $992C tail transfer to $FCE2 uses this cursor for indexed OAM writes. Independent table end, setup and consumer support code over further offsets. High confidence Static. No observed alternate entry or need to force one.
* S01 blocked, sole hole file $726F..7270. Reviewed [earlier comparison](redirect/r1/handoff.md#S01), [branch results](redirect/r1/full-results) and decoded both fixed loops. Capacity returns separately and $F25C transfers to cleanup. $F203 selects reverse directly at $F260. Other JMP/RTS adjacencies have independent branch targets. That excludes a parallel branch contract here, but the single $60 could still be a detached return or residual byte. Unlike T04 no setup or downstream effect distinguishes these roles. No independent data pattern. Reopen only with new entry or placement evidence.

[Scenarios](scenarios.json) retain match, scoring, later quarters and end return. Neutral title trace adds 66 natural starts, 65 new overall, zero aggregate drops. Cumulative sampled execution covers 3,335 natural starts (7,276 bytes), 3,453 including artificial routes (7,527 bytes). Earlier routes already reached the terminal transition. Repeating field play offers no specific way to resolve S01.

[Map edits](r2map.py) from pass-001 validated and saved internally and exported. [Pass-002 map](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [verification](pass-002-verification.json) byte identical SHA-256 740857631e97010c4d4816164f8333b859dce7b99f3874c46d37196b0b44c44e. Commentary still at pass-001. Migrate title and updated provenance splits including audio before next review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
