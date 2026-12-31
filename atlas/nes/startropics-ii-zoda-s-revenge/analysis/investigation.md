# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 • disassembly incomplete

ROM classification: 91.15% (477905 / 524304 bytes classified; 46399 bytes unknown).

Internal map union gives 22057 code and 455848 non-code bytes. All 974 regions carry structural evidence, 175 have labels. Commentary and readability review pending. 268 gaps in [physical complement](pass-001-unknown.json). Accepted trace coverage is 5,107 distinct opcode locations including 4,599 controller-only. Including operands, 10717 observed code bytes of which 9714 had controller-only evidence. The rest of the code is static. No prior leads to verify.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both verified byte-identical. Internal validate, save, export and stock map validation succeeded. [Map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm) match input SHA-256 2f13832fb970600412863df1fa414e85a70c0cedf40986a4e788e9160e39e705. [Toolkit issues](toolkit-issues.md) records one board-selection limitation, NES-001, affecting saves and battle entry. No mapping blocker.

[Routes and gains](scenarios.json) include initialization, registration, review, chapter 2 dialogue and exploration, artificial chapter 9 island and beach-to-title transition, and failed combat tests. See [investigation](investigation.md) for evidence, uncertainty and next tasks.

|Physical bank (8 KiB)|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|111|8081|8192|0|
|PRG 1|111|8081|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|111|8081|8192|0|
|PRG 5|111|8081|8192|0|
|PRG 6|111|8081|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|111|8081|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|111|8081|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|111|8081|8192|0|
|PRG 16|111|8081|8192|0|
|PRG 17|111|8081|8192|0|
|PRG 18|0|8192|8192|0|
|PRG 19|111|8081|8192|0|
|PRG 20|111|8081|8192|0|
|PRG 21|111|8081|8192|0|
|PRG 22|111|8081|8192|0|
|PRG 23|1222|978|2200|5992|
|PRG 24|361|2|363|7829|
|PRG 25|963|1709|2672|5520|
|PRG 26|1418|2924|4342|3850|
|PRG 27|1348|74|1422|6770|
|PRG 28|1656|83|1739|6453|
|PRG 29|3551|686|4237|3955|
|PRG 30|5322|314|5636|2556|
|PRG 31|4662|56|4718|3474|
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
|CHR 16|0|8192|8192|0|
|CHR 17|0|8192|8192|0|
|CHR 18|0|8192|8192|0|
|CHR 19|0|8192|8192|0|
|CHR 20|0|8192|8192|0|
|CHR 21|0|8192|8192|0|
|CHR 22|0|8192|8192|0|
|CHR 23|0|8192|8192|0|
|CHR 24|0|8192|8192|0|
|CHR 25|0|8192|8192|0|
|CHR 26|0|8192|8192|0|
|CHR 27|0|8192|8192|0|
|CHR 28|0|8192|8192|0|
|CHR 29|0|8192|8192|0|
|CHR 30|0|8192|8192|0|
|CHR 31|0|8192|8192|0|

### Pass 001 evidence and bounds

- Header and CHR extents from inspect match exact file size. Sampled across all 32 physical CHR groups for recurring bitplane rows, blank tiles and paired masks. Image denotes physical PPU pattern storage, no assertion every tile is displayed.
- Static-only discover_context from FFA0 with [0,1,30,31], FFAD and FFB5 with [30,null,null,31] after initialization, budget 500, returned 106 candidates without truncation. Stubs save registers then jump to 8002/852D or reset through E01A. The map uses separately checked roots and local flow in class1.py, not wholesale discovery acceptance. Controller and edited contexts in *.roots preserve all observed slot tuples, map views use a representative effective tuple per instruction preferring controller-only. Inspection found no illegal opcodes or overlapping starts in accepted paths.
- PRG 0–22 are payload-heavy banks. Checked bank heads and tails, chapter and nested scene consumers E1EC/E298/96AE, repeated offset arrays, sparse legal-instruction clusters and backward loops (profile1.py for density). Strong clusters consistently isolated a 111-byte routine with identical branch and return layout in 14 banks. Independently E3E0–E3FA takes masked pairs from E659–E678, sets bank at C000 then dispatches via a synthesized BFFF return and 90ED. All 16 pairs resolve to those 14 starts. Register 7 changes A000 inside, preserving the C000 entry window. Other apparent loops in bank 5 occur inside repeated encoded patterns. No accepted roots conflicting with payload data. Generic Data confidence concerns code vs non-code only, especially around bank 21 and short gaps, not a full table schema. Reopen on contradictory control evidence. Alternating F0 FE D0 FE aligned suffixes across banks delimit padding.
- PRG 23–29 all start with ten JMP slots at A002..A01D (some self-traps), selected by fixed-bank callers including E2 and NMI 80D1 ff. Follow direct in-window branches and supported fixed-window transfers. Do not infer return past JSR. Exclude constant branch fallthrough into data, especially physical 3E7B9 and 3347B. map1.py records the original first-pass build only, not a resume script.
- Replay via rpc1.py play(route,name,base,patch) under python3 run.py serve. Use a fresh output name for exports. Each base is an unmodified named file snapshot for that branch, minus means fresh emulator.start. Reassert port 1, port 2 untouched. Each frames token is count:buttons, comma-separated, omitted buttons means release. Plus means Instruction tracing enabled, capacity zero, otherwise disabled. Per token emulator.step frame count with 100000000 operation ceiling and 60000 ms timeout. Clear before each branch. Named *.snap files are snapshot.export/import, *.roots are paged analysis.contexts, PNG is the terminal frame. All recorded routes completed frame budgets, no aggregate drops seen, detail drops expected at capacity zero. An initial continuous 150-frame trace timed out, superseded by bounded sampled intervals. new_opcode_bytes in scenarios.json includes operands, incremental in listed order. Exclude all four frozen combat branches from classification. No ROM edits.
- Chapter change via $0342 before Start validated by book and island. $E388 checks $00 high bit, $E298 follows bank 0 C00C then chapter $01 and scene $02 doubled, $E2E1 distinguishes travel 1, cutscene 2 and combat 3. Nine-byte battle records at C55B and C645 vs seven-byte chapter 9 D607 at scene 20. $20=1 gates NMI at 80C6 while starting a battle, a changed condition after early 80D1 dispatch failed. It lets the loader run but the core still freezes, see NES-001. Combat is not confirmed and the final beach sequence does not demonstrate staff credits. No benefit from repeating failed starts under the same configuration. Normal travel gains fell from 684 to 123 to 49 bytes around the NPC and alternative chapter/end paths increasingly reused common code.

### Next investigation

Prioritize ordinary JSR continuation by certifying callee return and mapper effects, particularly E618/E621/E633. Separate inline-table consumers including 90ED, bank 23 A025 and bank 28 AB1A, which pop the caller's return and jump via DD, from ordinary calls. Recover bounded selector domains and handler starts rather than following table bytes. Investigate battle initialization and indexed records in banks 24–27 statically despite cartridge-RAM difficulty. These require distinguishing ordinary returns, bank transitions and inline domains beyond the simple local traversal. Unknown complement remains in banks 23–31 only.

## Redirect 1 complete

[Method, dispatch chains, stopping reasons and recipes](redirect/r1/README.md), [exact residual ledger](redirect/r1/ledger.json), [proposed ranges with references](redirect/r1/ranges.json) and [lead histories](leads.json). The mapper test opened two battle routes, room transition E417 explained the unsuccessful direct room numbers and the corrected recipe reached enemies, attacks and a boss-like encounter. Direct graph review covered inline barriers, actor code and assets, masks and audio. File $33527 remains ambiguous between isolated RTS and a spacer. No classification edits.

## Pass 002 • disassembly incomplete

ROM classification: 100.00% (524303 / 524304 bytes classified; 1 bytes unknown).

Rounding hides [one unknown byte](pass-002-unknown.json) at file $33527, PRG 25 $B517. 56752 code, 467551 non-code. All 1891 regions have evidence, 260 labeled. Map Observed covers 8,617 opcode starts including 4,599 controller-only, 18312 bytes with operands including 9714 controller-only. These totals retain earlier static annotations even where later samples corroborate them. Full current commentary and editorial gates pending.

[Lead histories](leads.json) and [candidate evidence](redirect/r1/README.md). R1-FETCH verified 7,476 artificial bytes. R1-FLOW verified 27,219 bytes, including 119 upgraded to Observed through [pause2](pause2.log). R1-TABLE verified 1,014 non-code bytes and R1-DATA verified 10,689. No retry warranted absent a conflict. [Decoder and control checks](check2.py), [annotations](map2.py) and [scenarios](scenarios.json). Resume state now pass-002. The annotation script was a one-time pass from pass-001.

[Verification](pass-002-verification.json) passed after internal validation, save, export and stock validation. [Map](../maps/pass-002.json) SHA-256 a2a6b6c61da093bfb9d6514ebd0fd1e3ca6a84f25a2ea3ec48e0517623f2677f. [Assembly](../generated/pass-002/game.asm) rebuilt byte-identically, ROM SHA-256 2f13832fb970600412863df1fa414e85a70c0cedf40986a4e788e9160e39e705. [Toolkit report](toolkit-issues.md) has one missing feature NES-001, board selection. Artificial battle workaround sufficient here. No new issues or toolkit blockers.

|Physical bank (8 KiB)|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|111|8081|8192|0|
|PRG 1|111|8081|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|111|8081|8192|0|
|PRG 5|111|8081|8192|0|
|PRG 6|111|8081|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|111|8081|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|111|8081|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|111|8081|8192|0|
|PRG 16|111|8081|8192|0|
|PRG 17|111|8081|8192|0|
|PRG 18|0|8192|8192|0|
|PRG 19|111|8081|8192|0|
|PRG 20|111|8081|8192|0|
|PRG 21|111|8081|8192|0|
|PRG 22|111|8081|8192|0|
|PRG 23|6616|1576|8192|0|
|PRG 24|5027|3165|8192|0|
|PRG 25|5820|2371|8191|1|
|PRG 26|4520|3672|8192|0|
|PRG 27|6794|1398|8192|0|
|PRG 28|5798|2394|8192|0|
|PRG 29|6992|1200|8192|0|
|PRG 30|7503|689|8192|0|
|PRG 31|6128|2064|8192|0|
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
|CHR 16|0|8192|8192|0|
|CHR 17|0|8192|8192|0|
|CHR 18|0|8192|8192|0|
|CHR 19|0|8192|8192|0|
|CHR 20|0|8192|8192|0|
|CHR 21|0|8192|8192|0|
|CHR 22|0|8192|8192|0|
|CHR 23|0|8192|8192|0|
|CHR 24|0|8192|8192|0|
|CHR 25|0|8192|8192|0|
|CHR 26|0|8192|8192|0|
|CHR 27|0|8192|8192|0|
|CHR 28|0|8192|8192|0|
|CHR 29|0|8192|8192|0|
|CHR 30|0|8192|8192|0|
|CHR 31|0|8192|8192|0|

### Pass 002 review

[Independent verifier](check2.py) decoded all 25,653 code starts in PRG 23–31 via analysis.decode against the candidate windows. All 16,071 new starts connected to prior code, sampled instructions or independent contracts. Verified ROM physical addresses and bank tuples for every accepted fetch, including 3,456 new starts from redirect. No RAM identity transposed. Dispatch targets and operand references checked against [ranges](redirect/r1/ranges.json). Table runs terminate at code starts. Mask and word consumers plus the independent routine contracts in [redirect](redirect/r1/README.md) support these barriers. No assertion all selectors occur.

Reviewed the eleven branch cuts. 25:B469, 31:E7A7 and 26:B211 preserve flags from known immediate values. 23:AFF9 follows OR of 1 with $3E and stores. Five checksum exits preserve flags after loading $80. DEX at 26:A76A preserves the carry clear after BCS falls through. 28:BE35 follows the BF9F high plane whose sixteen entries are $22. E621/E633 bank checks and the two direct mapper updates in 24 preserve the relevant local slots. 27:ACF3 stages the RAM JMP, 24:A9BD and 27:B705/B718 supply offsets. Checked coordinate variants against Y-indexed stores and shared exits, 24:BE80 against paired scans and common return ladder, flag/shift helpers against adjacent equivalents, 29:B09E against carry propagation, and the fixed jump service suffix. Other data checked for references, patterns and endpoints, including unreferenced 26:ADA9 between an RTS and a fresh $70B0 test. The apparent final JSR there would enter a zero run at B0BD. No evidence for that interpretation.

R1-RTS remains blocked. At [bank 25](../generated/pass-002/game.asm), B4F6/B4FB branch to B516, B4FE to B513 whose STY ends there. B517 has neither fallthrough nor independent control evidence. Nine indexed distance bases starting B518 agree at 24-byte spacing. These exclude extending those arrays on present evidence but cannot distinguish a spare return from a spacer. Investigate only a distinct entry or layout constraint in redirect. The battle continuation gave 54 additional starts in existing hypotheses, no entry here. Representative travel, rescue, two battle chapters and a terminal title transition already covered. Staff roll and explicit boss defeat remain unverified with no separate transition recipe. More combat repetition unlikely to distinguish this byte. Free disk 20 GiB, scratch 8 KiB.

### Redirect 2

[Compact rejection review](redirect/r2/README.md) combines artificial B516 execution with split and synthetic stack dispatch review, alternative slots, paired exits and data alignment. No supported structural proposal for file $33527. E5 defeat and staff roll through terminal hold added to [scenarios](scenarios.json). Incomplete.

### Pass 003

The [redirect review](redirect/r2/README.md) still leaves R1-RTS structurally unresolved. The user authorized a manual classification exception only for the verified one-byte complement at file $33527 (PRG 25, $B517 in [30,25,unknown,31]). Region 1892 records generic Data with unknown meaning. No new execution or layout evidence. PRG 25 now has 5,820 code, 2,372 non-code and zero unknown bytes. Other banks retain pass-002 counts. [Verification](pass-003-verification.json) confirms byte identity.
