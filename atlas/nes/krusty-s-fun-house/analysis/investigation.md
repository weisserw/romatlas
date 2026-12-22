# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001 · incomplete

Inspect and byte-identical baseline completed once. No prior state or leads, no lead IDs attempted. [Internal map](state.json), [portable map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [verification](pass-001-verification.json). map.validate, save and export succeeded. Checkpoint validated, generated and rebuilt byte-identically, map SHA256 3f773b40116bc2af69ebdffca5140116dd9fa41bfd3bcb9118b0eb9c11543b0a. All 1,138 entries carry evidence, 232 labels, editorial review pending. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) lists branches, exact RAM writes, saved snapshots under p1/, inputs (empty releases), and last traced frames per step. Sources are clean before each independent branch, chained artificial snapshots retain edits. p1/play.py uses 31000*n+30000 tick cap per n-frame segment, 100000 ms, reasserting port 1 after import. Each capture stem references .png, .json (state, trace summary, contextual ROM roots as offset/PC/slots, RAM) and except reset .snap. Coverage sampled, detail deliberately dropped at capacity zero, aggregates intact. An initial 100-frame probe hit its 2M-tick cap and was excluded from evidence. Use scenarios over original pilot scripts for neutral frames. See [gameplay](gameplay.md). 6,119 sampled opcode positions across 13,400 distinct instruction bytes, including 4,935 positions unedited and 1,184 only with edits. 13,394 map bytes Observed due to alternate starts sharing BIT operands. No hardware or complete reachability claim.

[p1/candidates.py](p1/candidates.py) combines physical contextual fetches with reset $F995 and interrupts $E2CD/$E2A0 in PRG31. Static-only discovery in batches of 240 roots, 4000 budget, yielded 8283 starts. [Candidate ledger](p1/candidates.log) retains instruction lengths, slots, example source or null for static, selected references and diagnostics. Reviewed official opcode set, no conflicting data, 13 overlapping BIT skips retain outer view with alternate noted. Effective PRG30 $8000 and PRG31 $E000 after mode switch, PRG R6 at $C000 and R7 at $A000, see $FA13/$FA27. Four indirect barriers. [Classification script](p1/classify.py) records exact data bounds and checks. Corrected initial screen-text end after sampled ASL sequence at physical $13BF.

Bank 30 $983E and $9D77 read bank 1 $B2F5 counts, $B3A7 directories, 3-byte tuples and in-bank pointers. All 66 distinct room/screen grids satisfy parameter + width/height and end at pointer +5, screen IDs 6/7 share a record. Repeated tail groups, packed values and uniform suffixes to next header or bank edge support surrounding generic data. Checked grid-bank signatures against absolute RAM accesses, FA–FC calls and sampled paths. Bank 4 matches bank 11 C-window directory and tile sequences, bank 27 has centered waveform and $C22B vicinity R7 selection. Generic roles avoid asserting subformats. CHR split into 16 physical 8 KiB groups.

Door patches follow PRG12 physical $192A1–19321, PRG30 $3C08F/$3C156. Section five completion signal $318 bit 2 follows $1917B and $3C14F exit check. p1/ccredits shows the reopened gate, p1/fclear and fcredits show congratulations after another completion signal. These are artificial visits. Repeated natural door alignment did not add a section. Later room and pause yielded new mechanics. Further input repetition unlikely to settle dispatch boundaries.

[Residual half-open physical gaps](p1/unknown.txt). Commentary then redirect should inspect post-JSR continuations using R6/R7 save and restore summaries, PRG0 C002 startup and C1D4 dispatcher, PRG11 $C002 directory versus bank 4, PRG21 $A000 JMP slots and data crossing to 22. Recovery needs exact context after calls and inline-data barriers beyond conservative discovery. Reuse snapshots for transition-specific tracing if needed. These are open questions, no terminal rejection.
ROM classification: 89.92% (353583 / 393232 bytes classified; 39649 bytes unknown).

18047 code and 335536 data.

|Physical storage|Code|Data incl. image/text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|1196|3995|3001|
|PRG 1|224|3371|4597|
|PRG 2|1183|5474|1535|
|PRG 3|1340|3673|3179|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|0|8192|0|
|PRG 7|0|8192|0|
|PRG 8|0|8192|0|
|PRG 9|0|8192|0|
|PRG 10|0|8192|0|
|PRG 11|1526|283|6383|
|PRG 12|1904|3312|2976|
|PRG 13|0|8192|0|
|PRG 14|0|8192|0|
|PRG 15|0|8192|0|
|PRG 16|0|8192|0|
|PRG 17|0|8192|0|
|PRG 18|0|8192|0|
|PRG 19|0|8192|0|
|PRG 20|0|8192|0|
|PRG 21|3073|0|5119|
|PRG 22|232|3092|4868|
|PRG 23|0|8192|0|
|PRG 24|0|8192|0|
|PRG 25|0|8192|0|
|PRG 26|0|8192|0|
|PRG 27|0|8192|0|
|PRG 28|0|8192|0|
|PRG 29|0|8192|0|
|PRG 30|2539|38|5615|
|PRG 31|4830|986|2376|
|CHR 0–15 each|0|8192|0|
 
## Round 2 disassembly · pass-002 · incomplete

ROM classification: 100.00% (393227 / 393232 bytes classified; 5 bytes unknown).

34,121 code and 359,106 data. All 1,372 regions carry evidence, 280 labels. Static additions only. [Scenarios](scenarios.json) reused through sections three and five, room 14, pause and congratulations. Same 6,119 sampled opcode positions covering 13,400 bytes including edits, 13,394 marked Observed. No separate boss identified or new state discriminating the five gaps. Repeating door inputs or injecting a return PC would not resolve their role. Commentary and editorial review pending on new source.

Both [leads](leads.json) verified against [r1](redirect/r1/handoff.md). [Independent review](p2/review.py) checks the frozen complement, instruction starts, slot identities and neighbors. [Application](p2/apply.py) verifies exact instruction tiling, preserves 13 alternate BIT entries in notes and records bounded role evidence. Prior regions preserved. r1-flow +16074. Checked extra roots and predecessor stream including C0 mode at F9C0/F9F8, R6/R7 returns FA13/FA27 and $0301/$0300 shadows. E.g. 868B selects PRG3 for A935 then restores R7, CD8C selects 12 for A3C8 and restores R7, 8213 selects 2 for A781, 9F21 pairs 21/22. FAC7 uses caller stack, FB37 preserves A, no inline argument consumption apparent. 823E has CMP flag contract, repeats A781 and 8571 and joins saved R6 tail. FACA mirrors FAC7 with second pointer, 9E2F duplicates JMP FACD trap stubs. No reachability inferred.

r1-tables +23570. check.py output matches [log](redirect/r1/check.log). Reviewed indexing, boundary bytes and same-bank references. 32 object kinds with parallel bank and split handler arrays, 101 frames, ten tile descriptors and 44 terminated audio lists. Kept mixed runs generic where only repeated layout was clear, including PRG3 A987 palette groups, long zero fields and sequential tiles. Fixed references spanning switched windows require selector checks, e.g. FA6C accesses PRG0 D3AF after FA55, not PRG22 tile data. Reopen accepted ranges only on contradicting flow or extent evidence.

[Residuals](p2/unknown.txt) physical half-open. PRG3 A54B after A54A RTS, 12 ADEE after JMP A69E, 30 8153 after JMP FAC1, 31 FADC after JMP FB37 are $60. Comparable JMP A69E then RTS at A543 and A9A1 has explicit branches into RTS. Here no direct entry or contiguous pointer word. Redundant return vs single literal or separator unresolved. PRG12 A3C7 $64 after RTS would consume the A3C8 LDA as unofficial NOP operand. That disfavors ordinary code but overlapping entry and a one-byte literal both lack support. Redirect could compare split vectors and producer fields against these precise boundaries, or assess whether local function-end patterns independently constrain return bytes. Avoid repeating word search alone.

map.validate, save and export succeeded. [Checkpoint](../maps/pass-002.json) SHA256 2c32b25b8048ff6538b45fa8219ec8228eba4ada4bc649fb83be25bdf91e319f, [source](../generated/pass-002/game.asm), [byte-identical verification](pass-002-verification.json). [Report](toolkit-issues.md) — no toolkit issues found.

|Storage|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3689|4503|8192|0|
|PRG 1|1093|7099|8192|0|
|PRG 2|2559|5633|8192|0|
|PRG 3|2267|5924|8191|1|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|1541|6651|8192|0|
|PRG 12|4753|3437|8190|2|
|PRG 13|0|8192|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|0|8192|8192|0|
|PRG 16|0|8192|8192|0|
|PRG 17|0|8192|8192|0|
|PRG 18|0|8192|8192|0|
|PRG 19|0|8192|8192|0|
|PRG 20|0|8192|8192|0|
|PRG 21|3335|4857|8192|0|
|PRG 22|981|7211|8192|0|
|PRG 23|0|8192|8192|0|
|PRG 24|0|8192|8192|0|
|PRG 25|0|8192|8192|0|
|PRG 26|0|8192|8192|0|
|PRG 27|0|8192|8192|0|
|PRG 28|0|8192|8192|0|
|PRG 29|0|8192|8192|0|
|PRG 30|6709|1482|8191|1|
|PRG 31|7194|997|8191|1|
|CHR 0–15 each|0|8192|8192|0|

## Round 3 disassembly · pass-003 · incomplete

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

34,121 code and 359,107 data. [r2-singleton](leads.json) verified +1 Static generic data at physical [0183D7,0183D8), PRG12 A3C7. [Producer review](redirect/r2/test.py) reproduced [results](redirect/r2/results) exactly. No identified vector, indexed consumer or repeated format for $64. Adjacent delay RTS and observed player LDA independently fix bounds. [Independent check](p3/check.py) of [round 2 source](../commentary/source/game.asm) 8892–8990, 13388–13403, 14804–14809 and 22327–22347 against ROM strengthens the distinction. MMC3 slots [30,12,22,31] on tracked path. 85B4 installs R6=$16 then calls CD7C. CD8C loads A=$0C, SetR7 preserves A and CD91 calls A3C8. A3C7 overlap would decode unofficial NOP $AD then ORA ($03,X), both forms absent across primary starts. For every pointer result A retains bit 3, impossible for PRG22. PHA at A3CB would thus save the wrong bank for PLA and JMP SetR6 at A463–A466, breaking return to CD94. Normal A3C8 saves $0301, also supporting A480 caller. No independent alternate precondition identified. Reopen on a distinct overlap contract. No reachability inferred.

Remaining singleton $60 offsets in hex are 00655B (3:A54B), 018DFE (12:ADEE), 03C163 (30:8153), 03FAEC (31:FADC). [Prior comparison](redirect/r2/handoff.md) remains applicable. Each return is a complete instruction compatible with a stub, yet none has a demonstrated entry or independently constrained body including it. Matching player exits at A546 and A9A4 have timer branches absent at ADEE. Reopen on distinct producer or layout evidence separating trailing return from separator. [Scenarios](scenarios.json) already include rooms in sections three and five, pause, item play and car ending, boss unavailable. No new progression lead or useful forced-PC test. Execution unchanged at 6,119 sampled positions covering 13,400 bytes including edits, 13,394 marked Observed.

Existing regions preserved. Validation, save, export and [checkpoint](../maps/pass-003.json) succeeded with [byte-identical rebuild](pass-003-verification.json). Map SHA256 632357247c021bb83ca38d236549e382e506e309e75cf116e202a61dc23bb41d. [Source](../generated/pass-003/game.asm) ready for commentary. [Report](toolkit-issues.md) — no toolkit issues found.

|Storage|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3689|4503|8192|0|
|PRG 1|1093|7099|8192|0|
|PRG 2|2559|5633|8192|0|
|PRG 3|2267|5924|8191|1|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|1541|6651|8192|0|
|PRG 12|4753|3438|8191|1|
|PRG 13|0|8192|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|0|8192|8192|0|
|PRG 16|0|8192|8192|0|
|PRG 17|0|8192|8192|0|
|PRG 18|0|8192|8192|0|
|PRG 19|0|8192|8192|0|
|PRG 20|0|8192|8192|0|
|PRG 21|3335|4857|8192|0|
|PRG 22|981|7211|8192|0|
|PRG 23|0|8192|8192|0|
|PRG 24|0|8192|8192|0|
|PRG 25|0|8192|8192|0|
|PRG 26|0|8192|8192|0|
|PRG 27|0|8192|8192|0|
|PRG 28|0|8192|8192|0|
|PRG 29|0|8192|8192|0|
|PRG 30|6709|1482|8191|1|
|PRG 31|7194|997|8191|1|
|CHR 0–15 each|0|8192|8192|0|

## Round 4 disassembly · pass-004 · user-authorized batch exception

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Map coverage under the explicit user exception includes 34,121 code and 359,111 data bytes. Independent structural evidence remains at 393,228 bytes (34,121 code and 359,107 data). All 1,373 previous regions are unchanged.

The exact physical complement of pass-003 was verified as decimal offset and length pairs `[[25947,1],[101886,1],[246115,1],[260844,1]]`, four bytes within the ten-byte limit. Only these four received generic Data via map.annotate with Manual provenance, confidence zero and unknown meaning (IDs 1374–1377). All are $60. The round 3 review leaves an RTS stub and a separator plausible in each case. PRG3 $A54B follows a shared return, PRG12 $ADEE lacks the timer branch of similar exits, PRG30 $8153 precedes the branch target and PRG31 $FADC follows a mask update tail jump. The user authorized this disposition despite unresolved code versus data. No reachability claim or new gameplay. Prior execution remains 13,400 sampled bytes including edits. All three previous leads remain verified.

[Prior review](redirect/r3/handoff.md) · [Checkpoint](../maps/pass-004.json) · [Verification](pass-004-verification.json) · [Source for commentary](../generated/pass-004/game.asm). Validation passed and rebuild was byte-identical. Saved state, current export and checkpoint share SHA256 12f218f3d6a450039eeecc51d4bf434d9cd0682bc9f754ccf9a0f78d8ea9bb8e. [Report](toolkit-issues.md) — no toolkit issues found.

|Storage|Code|Data including exceptions|Manual additions|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|3689|4503|0|0|
|PRG 1|1093|7099|0|0|
|PRG 2|2559|5633|0|0|
|PRG 3|2267|5925|1|0|
|PRG 4|0|8192|0|0|
|PRG 5|0|8192|0|0|
|PRG 6|0|8192|0|0|
|PRG 7|0|8192|0|0|
|PRG 8|0|8192|0|0|
|PRG 9|0|8192|0|0|
|PRG 10|0|8192|0|0|
|PRG 11|1541|6651|0|0|
|PRG 12|4753|3439|1|0|
|PRG 13|0|8192|0|0|
|PRG 14|0|8192|0|0|
|PRG 15|0|8192|0|0|
|PRG 16|0|8192|0|0|
|PRG 17|0|8192|0|0|
|PRG 18|0|8192|0|0|
|PRG 19|0|8192|0|0|
|PRG 20|0|8192|0|0|
|PRG 21|3335|4857|0|0|
|PRG 22|981|7211|0|0|
|PRG 23|0|8192|0|0|
|PRG 24|0|8192|0|0|
|PRG 25|0|8192|0|0|
|PRG 26|0|8192|0|0|
|PRG 27|0|8192|0|0|
|PRG 28|0|8192|0|0|
|PRG 29|0|8192|0|0|
|PRG 30|6709|1483|1|0|
|PRG 31|7194|998|1|0|
|CHR 0–15 each|0|8192|0|0|
