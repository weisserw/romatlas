# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## D1 structural batch

[Vector discovery](d1/vectors.jsond), [bank and dispatch traversal](d1/find.py), [supplemental routine contracts](d1/extras.py), [reference scan](d1/gaps.py), [gap inspection](d1/check.py), [long-run check](d1/scan.py), [annotation recipe](d1/build.py). Scripts use immutable file offsets including the header. d.py reads the configured toolkit opcode/mode list. This batch loaded only the initialized empty map. Do not reapply the annotation recipe to populated state.

The working address shorthand here is a decimal 16 KiB pair number and CPU address. Pair 0 is fixed $8000–BFFF after the serial control write. For pair n in the upper window the effective slots are [0,1,2n,2n+1]. Fixed lower code views leave changing upper slots null, with exact observed slots retained by scenario. Each pair ends with the same 26-byte $FFC0 stub, zero interval and vectors. The reset serial loop changes the high slots from [14,15] to [0,1] mid-loop. Fetch at file $03FE3 is $FFD3, not $BFD3. Replicated stubs have a structural reset contract independent of actual selection.

The $8002 JMP veneers terminate exactly at $809B. $84D4 selects a bank by high nibble and jumps to $C000 plus three times low nibble. The contiguous JMP runs in pairs 1–6 lead to coherent handler bodies, though pair 5 begins with a data directory. $8350 consumes a stacked return address and dispatches via words that follow JSR, with no fallthrough. $8473 advances the stacked return by two. Check local handler starts, selector masks, branch targets and table breaks against each other. At $AF8B and 4:$F922, final slots after zero holes point to stack unwinds consistent with the enclosing caller. 1:$DC58 and 1:$DE20 dispatch through channel and command words with coherent handlers. The $CD30 loop in pair 1 borders indexed offsets at $CD32, which also prevents a false BRK path. At 1:$C3DA the six-byte RAM template is copied and its inline word replaced before JSR $03D0. Classification is ROM data with RAM execution separate.

BIT skip sites in build.py each have a second entry inside the operand. The map keeps a single nonoverlapping BIT spelling and the alternate CPU entry in evidence. Observed alternate starts remain in context records and are not used to infer execution of the BIT. Only actual opcode starts from sampled windows contribute to execution counts. Contextual roots and physical edges were preserved separately. Inline table tails, palette and ordinal arrays, repeated display records, script streams, sound sequences and uniform suffixes were inspected for competing instruction flow. Indexed references are summarized per range in the map. 0:$9091, $B788 and $B821 have biased indexed bases preceding the array. Large mixed blocks are classified as data without asserting every internal format. All 32 CHR pages begin with a blank tile and show planar patterns and broad recurring zero/solid content. No claim of exhaustive PPU use.

No incoming redirect leads, no lead IDs to resolve. The open items are narrow structural questions. No routine needs RAM injection via PC to demonstrate a tautological decode. The execution windows, independent handler analysis, data inspection and representative gameplay no longer suggest substantial easy gains. Further tests need independent corroboration of entry or layout.

### Remaining structural questions for redirect

- File $01D2A–1D2B, 0:$9D1A. JMP at $9D17 bypasses CMP #$F0, a plausible carry setup for the LDA / BCS join at $9D1C. No direct word reference found. Distinguish alternate carry contract from literal data or replaced code.
- File $03229–322B, 0:$B219. LDA #0 / RTS between a return and next helper. Check other constant-return handlers and selector formats. No direct pointer observed.
- File $1402B–1402D, 5:$C01B. JMP $0000 sits in otherwise regular JMP slots. Investigate null slot convention, RAM entry or reserved placeholder against the low-nibble dispatcher. The opcode alone cannot decide.
- File $14380, $14395 and $14503, 5:$C370, $C385 and $C4F3. Unreferenced RTS bytes directly after other RTS instructions. $C384 and $C4F2 have explicit dispatch/call support, respectively. $C4F4 starts the directory target. No direct word reference to the three isolated bytes. Compare handler epilogue layout or independent boundary evidence to discriminate return stubs from separators. Missing execution by itself does not reject code.

### Progression evidence

[Checklist](scenarios.json), [input driver](d1/play.py), [research](gameplay.md). Each row extends route_from after reset or restores its named branch. Buttons are complete port 1 sets. Empty means release. Absolute count gives frames, negative means enable aggregate tracing for the interval, positive skips tracing. Max 60M operations and 120000 ms per segment. Capacity zero discards all Instruction detail by design. Each row clears prior history, saves named snapshot, frame and RAM, and stores summary, bank-aware starts and physical edges. No aggregate drops or budget stops in retained scenarios. The discarded initial 240-frame full-trace attempt exceeded 30000 ms, so these independent runs sample smaller windows. Snapshots named in rows are local same-build exports. All follow-up edits start from a named snapshot with buttons reasserted.

$81F7 reads mode $03CA. Pair 6 $D302 resolves results, $D4F0 compares $05E0/$05E1 plus $059B/$059C, $D374 tests stage 15 and $D37C selects pair 4 scene. $DC2A clears $E0–E3 for transition. Pair 4 $C500 indexes $063C, selector 17 chooses $C6A7 then $F800 cast roll. Victory and cast are artificial. Direct mode 3 with an unprepared team stalled, and the first late attempt through mode 2 also stalled at $8804. $87F8 tests $05EF bit 1 before the sprite-zero wait. Clear this inherited flag before kickoff. From the late briefing this produced TOP vs USSR and Karl possession. No CPU register override needed. Normal play reached animated kickoff, player encounters and high ball, plus advice and password entry. Password acceptance, complete uninterrupted campaign, every match and all command outcomes remain untested.

Restoring the stage 15 meeting after team setup and choosing mode 3 with cleared $05EF and $E0–E3 produced [TOP vs BRZ kickoff](d1/brazillive.png). Only 21 new physical starts in the final window. Traces across 39 route rows yielded 5120 distinct ROM starts, 4267 in natural scenarios and 853 additional artificial-only. The exact scenarios and counts are in [scenarios.json](scenarios.json). No aggregate drops. The [cast roll](d1/staff.png) and [victory](d1/win.png) were reached independently of finishing a whole tournament.

### D1 pass-001 handoff — incomplete

[Verification](pass-001-verification.json) confirms a byte-identical [assembly rebuild](../generated/pass-001/game.asm) against input SHA-256 a8f1547feb640c1e4dfef299da8c70e441783f0d50a40ee7dedaf722d3f83e9a. map.validate, map.save and map.export succeeded. [Internal state](state.json), [current map](../maps/current.json) and [checkpoint](../maps/pass-001.json) match SHA-256 47e206c7d211987185e3db6bfab89bd860f4ab7717b45e7d4119870556314762. The [baseline](baseline-verification.json) was independently verified first.

[Investigation](investigation.md#d1-structural-batch) documents reset aliases, inline dispatch, data review, ambiguous residuals and confidence limits. [Gameplay](gameplay.md) and [scenarios](scenarios.json) record normal and artificial routes including live USSR play, Brazil kickoff, victory and cast. Sampled ROM starts 5120 unique, 4267 natural plus 853 artificial-only. No incoming leads. Every mapped region has evidence. Full readability and editorial coverage are deferred to commentary. Review overlapping BIT entries using the alternate paths recorded in the evidence. Redirect should test alternate carry and constant-return contracts in pair 0, the null JMP interface slot and three isolated returns in pair 5. No independent entry or format proof yet for these residuals. Whole-ROM classification remains incomplete despite rounding. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262149 / 262160 bytes classified; 11 bytes unknown).

Internal map, 1139 regions with evidence. Code 37403, data including header and CHR 224746. Regions with Observed provenance cover 10473 physical bytes.

|Physical unit|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7647|543|8190|2|
|PRG 1|5884|2305|8189|3|
|PRG 2|4740|3452|8192|0|
|PRG 3|26|8166|8192|0|
|PRG 4|2542|5650|8192|0|
|PRG 5|26|8166|8192|0|
|PRG 6|1110|7082|8192|0|
|PRG 7|173|8019|8192|0|
|PRG 8|2553|5639|8192|0|
|PRG 9|400|7792|8192|0|
|PRG 10|3530|4656|8186|6|
|PRG 11|1957|6235|8192|0|
|PRG 12|6763|1429|8192|0|
|PRG 13|26|8166|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|26|8166|8192|0|
|CHR 0 (4 KiB)|0|4096|4096|0|
|CHR 1 (4 KiB)|0|4096|4096|0|
|CHR 2 (4 KiB)|0|4096|4096|0|
|CHR 3 (4 KiB)|0|4096|4096|0|
|CHR 4 (4 KiB)|0|4096|4096|0|
|CHR 5 (4 KiB)|0|4096|4096|0|
|CHR 6 (4 KiB)|0|4096|4096|0|
|CHR 7 (4 KiB)|0|4096|4096|0|
|CHR 8 (4 KiB)|0|4096|4096|0|
|CHR 9 (4 KiB)|0|4096|4096|0|
|CHR 10 (4 KiB)|0|4096|4096|0|
|CHR 11 (4 KiB)|0|4096|4096|0|
|CHR 12 (4 KiB)|0|4096|4096|0|
|CHR 13 (4 KiB)|0|4096|4096|0|
|CHR 14 (4 KiB)|0|4096|4096|0|
|CHR 15 (4 KiB)|0|4096|4096|0|
|CHR 16 (4 KiB)|0|4096|4096|0|
|CHR 17 (4 KiB)|0|4096|4096|0|
|CHR 18 (4 KiB)|0|4096|4096|0|
|CHR 19 (4 KiB)|0|4096|4096|0|
|CHR 20 (4 KiB)|0|4096|4096|0|
|CHR 21 (4 KiB)|0|4096|4096|0|
|CHR 22 (4 KiB)|0|4096|4096|0|
|CHR 23 (4 KiB)|0|4096|4096|0|
|CHR 24 (4 KiB)|0|4096|4096|0|
|CHR 25 (4 KiB)|0|4096|4096|0|
|CHR 26 (4 KiB)|0|4096|4096|0|
|CHR 27 (4 KiB)|0|4096|4096|0|
|CHR 28 (4 KiB)|0|4096|4096|0|
|CHR 29 (4 KiB)|0|4096|4096|0|
|CHR 30 (4 KiB)|0|4096|4096|0|
|CHR 31 (4 KiB)|0|4096|4096|0|

Unknown file offsets $01D2A, $01D2B, $03229, $0322A, $0322B, $1402B, $1402C, $1402D, $14380, $14395, $14503.

## R1 redirect — pass-001

[Reassessment and rejection review](redirect/r1/review.md), [exact gaps and tests](redirect/r1/results.txt), [leads](leads.json). Eight static bytes proposed for independent review. Unselected single returns remain ambiguous. Artificial timed ending added to [routes](scenarios.json). No classification change.

## D2 static review

Input pass-001 / C1. [Independent checks](d2/check.py) and [results](d2/results.txt) against the immutable image and pass-001. Reviewed [R1 evidence](redirect/r1/review.md) and C1 source. All three [leads](leads.json) verified as Static Code. Revisit if contradictory use surfaces.

* R1-01 #1140, $1402B–D, $C01B–D [0,1,10,11]. At $84D4 ASL of n ≤ 15 clears carry for ADC of n. Slots 8–15 begin after twelve directory words and end exactly at the lowest nonzero body $C030. Seven resolved packed calls and all eight absolute JMP encodings support a null veneer over three literal bytes. JMP $0000 ends the path. No RAM entry contract or $59 request inferred.
* R1-02 #1141, $03229–B, $B219–1B [0,1,null,null]. CompareWithTen returns at $B218. JMP from $B01E selects $B21C. Between them A=0 and one RTS match $B0C5 and the fixed message helpers. BranchScene doubles the result and adds the argument offset plus one, so this returns the first choice. Eleven other exact triples in mapped code and the complete local result convention support a helper over a stray literal. No selector claimed. The 22 words end at $B050.
* R1-03 #1142, $01D2A–B, $9D1A–1B [0,1,null,null]. With scan counters set, return stacked and full A supplied, CMP gives 16 inputs choosing slot zero and 240 choosing eleven. Actual LSR route gives 128 each. Comparison after LSR would force eleven on every input, explaining the precise JMP skip. LDA preserves carry for BCS. OpposingKeeper and $A9F6/$A9FE independently support this flag and team-slot idiom. Input origin and reachability unresolved.

The continuations already have mapped code or terminate at RTS or JMP. [R1 motion evidence](redirect/r1/results.txt) and C1 readers show selectors 2 and 3 both point to $C384 and F2 calls $C4F2. The readers use explicit addresses, so matching lengths alone do not establish a stride. $14380, $14395 and $14503 ($C370, $C385, $C4F3 in [0,1,10,11]) still admit return stubs and separators. Forcing a PC or replaying the same parameter types cannot distinguish these. Redirect should consider evidence for a common layout across the three sites if a distinct rule emerges.

### D2 pass-002 handoff — incomplete

[Review](investigation.md#d2-static-review) verifies R1-01 through R1-03 as static code (+8). [Map validation, save and export](d2/results.txt) succeeded. [State](state.json), [current](../maps/current.json) and [checkpoint](../maps/pass-002.json) match SHA-256 4ab20f41699d498d392f093cf12727fea146f05d7934c782864902eb9f87c7b1. [Verification](pass-002-verification.json) confirms [assembly](../generated/pass-002/game.asm) byte identical to input a8f1547feb640c1e4dfef299da8c70e441783f0d50a40ee7dedaf722d3f83e9a. C2 should review CompareSearchSide, ReturnChoiceZero and NullBankSlot plus full current source. Only unknowns are $14380, $14395 and $14503 in PRG 10, possible return stubs or separators.

Reused [routes](scenarios.json) from D1 and R1 including natural command play and artificial later matches, victory, cast and timed ending. No new run or execution claims. Sampled ROM starts 5444, including 4267 natural and 1177 artificial-only. No distinct milestone suggests evidence for the remaining returns. [Report](toolkit-issues.md) — no toolkit issues found. Disk free 19 GiB, scratch 188 KiB.

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

All 1142 regions carry evidence. Code 37411, data 224746. Observed provenance 10473 bytes. Physical counts below group identical CHR pages by count.

|Unit|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7649|543|8192|0|
|PRG 1|5887|2305|8192|0|
|PRG 2|4740|3452|8192|0|
|PRG 3|26|8166|8192|0|
|PRG 4|2542|5650|8192|0|
|PRG 5|26|8166|8192|0|
|PRG 6|1110|7082|8192|0|
|PRG 7|173|8019|8192|0|
|PRG 8|2553|5639|8192|0|
|PRG 9|400|7792|8192|0|
|PRG 10|3533|4656|8189|3|
|PRG 11|1957|6235|8192|0|
|PRG 12|6763|1429|8192|0|
|PRG 13|26|8166|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|26|8166|8192|0|
|CHR 0–31 each|0|4096|4096|0|

## D3 pass-003 handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This map count includes three manual fallback bytes. Evidence-backed coverage remains 262,157 bytes (37,411 code and 224,746 data including header and CHR). Mapped data totals 224,749 bytes. All 1,142 original regions are unchanged. The other three annotations document the exception.

The user explicitly authorized this batch to waive structural proof only for the exact remaining physical ranges `[[82816,1],[82837,1],[83203,1]]` (decimal offset and length including header). Rechecking the internal complement against [pass-002](../maps/pass-002.json) before editing confirmed exactly these three singletons, below the ten-byte limit. Each could be an empty RTS stub or a separator. [R2 review](redirect/r2/review.md) remains valid. Added unlabeled generic Data via map.annotate, Manual provenance, confidence 0, meaning unknown. No code, execution or padding inference follows.

|Region|File offset|Length|CPU alias in PRG [0,1,10,11]|Remaining ambiguity|
|---|---|---|---|---|
|1143|$14380|1|$C370|The proposed 20-byte stride fails at the third handler.|
|1144|$14395|1|$C385|Both upper selectors target $C384. A fourth handler is unproven.|
|1145|$14503|1|$C4F3|Both F2 arguments use $C4F2. The directory begins at $C4F4.|

[Lead history](leads.json) unchanged. R1-01 through R1-03 remain verified and R2 supplied no ready leads. No new research or gameplay. [Prior routes](scenarios.json) retain 5,444 sampled starts including 4,267 natural. Observed provenance remains 10,473 bytes.

Internal validation and export validation passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) match SHA-256 `c1b4ba5897daef99ed0840fb553d2c0027468d55d4867b0035ed2159783739c3`. [Rebuild](pass-003-verification.json) byte-identical to unchanged input. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk free 19 GiB, scratch 188 KiB. D3 complete under the user exception. Current-source commentary and editorial review for pass-003 remain separate.

[Retained fallback conclusions](fallback.md). Physical bank totals count fallback separately from supported data.

|Unit|Code|Supported data|Manual fallback|Mapped|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|PRG 0|7649|543|0|8192|0|
|PRG 1|5887|2305|0|8192|0|
|PRG 2|4740|3452|0|8192|0|
|PRG 3|26|8166|0|8192|0|
|PRG 4|2542|5650|0|8192|0|
|PRG 5|26|8166|0|8192|0|
|PRG 6|1110|7082|0|8192|0|
|PRG 7|173|8019|0|8192|0|
|PRG 8|2553|5639|0|8192|0|
|PRG 9|400|7792|0|8192|0|
|PRG 10|3533|4656|3|8192|0|
|PRG 11|1957|6235|0|8192|0|
|PRG 12|6763|1429|0|8192|0|
|PRG 13|26|8166|0|8192|0|
|PRG 14|0|8192|0|8192|0|
|PRG 15|26|8166|0|8192|0|
|CHR 0–31 each|0|4096|0|4096|0|
