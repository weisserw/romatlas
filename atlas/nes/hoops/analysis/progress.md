# Disassembly progress

At initialization the workspace had no baseline or classified regions. Later checkpoints supersede earlier counts.

## Round 1 — disassembly active

Input is the initialized state without baseline or ready leads. Coordinator checked disk (24 GiB free, no scratch yet).

## Pass 001 • handoff to commentary, incomplete

Verified baseline and [pass-001](pass-001-verification.json) byte-identical to unchanged input SHA256 2bfede2f7dbf4e357faca26a7db7bf2d82f98107a3780ceaa4b2a6ef40afc9b1. RPC map.validate succeeded, saved analysis/state.json, exported maps/current.json identical to maps/pass-001.json (SHA256 7964b48b90b385d3754f92f1ac18eeede60f74e7548e797e27fc9d23d96b7c2b). Source generated/pass-001/game.asm. Every region carries structural evidence. Editorial review remains pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

No incoming leads. [Investigation](investigation.md) gives exact methods and residual hypotheses. [Scenarios](scenarios.json) preserve normal Hoops doubles through possession and artificial regular play, 14-win Continue and 15th-win ending. 3407 sampled starts total, natural and assisted combined. Vector discovery, paired MMC1 slot traversal and state, sound and PPU dispatch contracts support static code. PRG record and sparse pools classified by patterns, references and control boundaries. Generic pools do not assert specific formats. CHR mapped as pattern storage. For redirect focus on repeated orphan RTS, 00 60 targets, $1982F and $1D63F boundaries and $1EBCF tail transfer. Commentary should review full current source including broad data regions. Free disk 24 GiB, scratch 36 KiB.

ROM classification: 99.99% (262143 / 262160 bytes classified; 17 bytes unknown).
Observed code bytes 7227 regions 604
Header 16 data. Each CHR bank 0–15 has 8192 image bytes and zero unknown. PRG 8 KiB counts follow.

|Bank|Code|Data|Classified|Unknown|
|--|--|--|--|--|
|0|0|8192|8192|0|
|1|7|8185|8192|0|
|2|0|8192|8192|0|
|3|7|8185|8192|0|
|4|0|8192|8192|0|
|5|7|8185|8192|0|
|6|317|7875|8192|0|
|7|1678|6512|8190|2|
|8|743|7449|8192|0|
|9|77|8115|8192|0|
|10|606|7586|8192|0|
|11|7|8185|8192|0|
|12|4905|3282|8187|5|
|13|2457|5732|8189|3|
|14|6620|1568|8188|4|
|15|3058|5131|8189|3|

Totals code 20489 data incl. image 241654
Unknown physical bytes in hex 0E4EF, 0E4F0, 19196, 197D0, 1981A, 1982F, 19830, 1A3F4, 1A4CE, 1A521, 1C0F1, 1C0F2, 1D63F, 1D6D2, 1EBCF, 1EBD0, 1EBD1

## Round 1 — commentary active

Input pass-001. Coordinator verified unique classified coverage and printed the percentage. No lead IDs consumed or produced by disassembly.

## Round 1 — redirect active

[Commentary handoff](handoffs/round1-commentary.md) on unchanged pass-001. All 616 entries covered, byte-identical verify and refreshed reading copy. No lead ID changes. Investigate 17 residual bytes and structural questions.

## Round 1 — redirect 001 complete

Pass-001 unchanged, 262143 / 262160 classified. [Handoff](handoffs/round1-redirect.md) and [review](redirect/r1-contracts/review.md). Combined stack, handler, stream and gap evidence. Added reserved-brk, retained-exits, guard-singleton, stop-tail, scroll-second ready (16 proposed, 0 accepted), scroll-first blocked. All 17 remain unknown pending independent review. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 — disassembly active

Input pass-001 and five ready IDs in [redirect handoff](handoffs/round1-redirect.md). Preserve the selector correction for commentary.

## Pass 002

Incomplete. [Verification](pass-002-verification.json) and [source](../generated/pass-002/game.asm). Restored pass-001 state, applied [independent checks and annotations](pass2.py), validated, saved and exported. Current map equals maps/pass-002.json SHA256 1ee1c436a3b4354b69d826bf30c9396c79f66225e19f152111b338ab55480bbd. Byte-identical rebuild with unchanged input hash. All 618 regions carry evidence. No toolkit issues found ([report](toolkit-issues.md)). Disk 24 GiB free, scratch 1.2 MiB.

Verified all five ready IDs in [leads](leads.json) as Static, 12 code and 4 data bytes. Reopen only on conflicting evidence. [Prior primary checks](redirect/r1-contracts/checks.txt) and [stream results](redirect/r1-contracts/streams.txt) reviewed alongside pass-001 annotated source. Reused [broad gameplay](scenarios.json) through assisted win 15 and ending, 3407 sampled starts unchanged. No new runtime edits or replay. Remaining question has no known link to a mode or progression gate.

- reserved-brk • 0E4EF and 1C0F1 each begin BRK with one skipped data byte. 18 sound words select preceding DEY with interpreter return preserved, two fixed stubs jump straight to second break. Vector E17D RTI resumes at A4E1 and C0E3 respectively with normal RTS stack. No spare sound command in saved stream traversal.
- retained-exits • 19196, 197D0, 1981A, 1A3F4, 1A4CE, 1A521, 1D6D2. Independent whole-code gap census gives five JMP/60 and two RTS/60 singletons in eight one-byte gaps. Rule confirmations put the extra return at matching BPL-skipped boundaries despite different previous exits. Menu and both shot exits have nearby branch-selected counterparts. Station and projection are individually weaker but match the same balanced subroutine ends with independent next routines and referenced analogues at 1CC0F and 1D1B1. Varied alignment, repeated exact placement, no index feed and the separate 55-byte NoticeRecords pool favor retained epilogues over isolated padding. No fallthrough inferred.
- guard-singleton • 1D63F generic data. 1C consumes directly called A5 A3 as unofficial NOP and loses the speed source. No independent overlapping contract or credible indexed read.
- stop-tail • 1EBCF–1EBD1 JMP C9CE matches four fixed tails and paired steering alternatives under active X with return stacked. No weighted entry.
- scroll-second • 19830 data. ORA consumes A5 of the coherent signed walker. Both leading BRK and constants interpretations skip this as code. scroll-first 1982F remains blocked. RTS precludes fallthrough, no word or in-range indexed origin, no repeated 00 60 signature. BRK resumes at the walker but a pair of feasible signed scroll values also fits. Forcing PC would not distinguish. Redirect should assess independent evidence for the pair or entry under [policy](../evidence-policy.md).

Commentary handoff • review full pass-002, refresh reserved destinations, epilogues and residual comments. Correct ActionDispatchWords. INY then CPY #7 bounds doubled indices to 4..14, six selectable words and one more duplicate EvaluatePass outside this selector.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).
Observed code bytes 7227 regions 618
Header 16 data. Each CHR bank 0–15 has 8192 image bytes and zero unknown. PRG 8 KiB counts follow.

|Bank|Code|Data|Classified|Unknown|
|--|--|--|--|--|
|0|0|8192|8192|0|
|1|7|8185|8192|0|
|2|0|8192|8192|0|
|3|7|8185|8192|0|
|4|0|8192|8192|0|
|5|7|8185|8192|0|
|6|317|7875|8192|0|
|7|1679|6513|8192|0|
|8|743|7449|8192|0|
|9|77|8115|8192|0|
|10|606|7586|8192|0|
|11|7|8185|8192|0|
|12|4908|3283|8191|1|
|13|2460|5732|8192|0|
|14|6622|1570|8192|0|
|15|3061|5131|8192|0|

Totals code 20501 data incl. image 241658
Unknown physical bytes in hex 1982F

## Round 2 — commentary active

Verified pass-002 map and unique physical coverage. Percentage reported with one byte outstanding.

## Round 2 — redirect active

[Commentary](handoffs/round2-commentary.md) retained pass-002, reviewed 619 entries and 929 units, byte-identical verification and reading copy checked. No lead ID changes. Revisit scroll-first under evidence policy.

## Round 2 — redirect to disassembly

Verified pass-002 unchanged. [Review](redirect/r2-scroll/review.md) extends the short-gap comparison to fields embedded in longer tables and tests dispatch, scene bounds and palette correspondence. One updated ready lead scroll-first proposes one Static data byte, zero accepted here. [Handoff](handoffs/round2-redirect.md). No toolkit issues found ([report](toolkit-issues.md)). Scratch 1.2 MiB, free 24 GiB.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).
Rounded percentage. Physical 1982F remains unclassified.

## Round 3 — disassembly active

Input pass-002 and reopened scroll-first. Compare the repeated court transition data against the interrupt alternative.

## Pass 003 • structural review

[scroll-first](leads.json) verified. [Independent checks](pass3.py) against pass-002, [palette bytes](redirect/r2-scroll/palette.txt) and [dispatch](redirect/r2-scroll/test.txt). Added only 1982F, CPU $981F [12,13,14,15], Static generic data. Looking inside the callee's four-byte object resolves the prior gap comparison. RestoreShotView calls $876A, whose two $9E-indexed reads separate $8792 palette choices from $8794 pattern choices. Only these routines end in RTS followed by 00 15. Shot choices 17 16 at $9695 preserve the distinct initial four colors by style via the same $C069 wrapper and [8,9,14,15] loader. Direct association and matching record position favor constants. A BRK would resume via $E17D RTI at the aligned $9821 walker for any signature, but no literal, direct, relative or supported computed entry distinguishes this as a break. Unlike the two spare breaks, neither transfer nor repeated signature supports it. A scroll constant interpretation also yields data. No read, actual entry or specific table claim here. Revisit if contrary entry evidence appears.

Validated, saved and exported. All 618 prior regions unchanged, 619/619 carry evidence. State, current and [pass-003 map](../maps/pass-003.json) SHA256 52602aef126bbd2596b6d3702b5a3674a1af93a053246922d3ae4f330e80ee0e. [Byte-identical verification](pass-003-verification.json) and [source](../generated/pass-003/game.asm). Reused [gameplay](scenarios.json) including assisted Continue, station play and ending. No new inputs or edits to runtime state. Forcing entry cannot discriminate these roles. 3407 sampled starts unchanged. Full commentary and final review pending. Disk 24 GiB free, scratch 1.2 MiB. No toolkit issues found ([report](toolkit-issues.md)).

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Observed code bytes 7227 regions 619
Header 16 data. Each CHR bank 0–15 has 8192 image bytes and zero unknown. PRG 8 KiB counts follow.

|Bank|Code|Data|Classified|Unknown|
|--|--|--|--|--|
|0|0|8192|8192|0|
|1|7|8185|8192|0|
|2|0|8192|8192|0|
|3|7|8185|8192|0|
|4|0|8192|8192|0|
|5|7|8185|8192|0|
|6|317|7875|8192|0|
|7|1679|6513|8192|0|
|8|743|7449|8192|0|
|9|77|8115|8192|0|
|10|606|7586|8192|0|
|11|7|8185|8192|0|
|12|4908|3284|8192|0|
|13|2460|5732|8192|0|
|14|6622|1570|8192|0|
|15|3061|5131|8192|0|

Totals code 20501 data incl. image 241659

## Round 3 — commentary active

[Pass-003 handoff](handoffs/round3-disassembly.md). Verified complete physical span and printed coverage. Current-source and final acceptance gates remain.

## Round 3 — redirect active

[Current-source commentary](handoffs/round3-commentary.md) completed on pass-003, reviewed 619 regions and 930 units. Verified source hash and refreshed reading copy. No changes to lead IDs.

## Round 3 — redirect complete

Unchanged pass-003. [Cross-check](redirect/r3-consistency/review.md) compares recorded physical starts across contexts against complete coverage and revisits source transfers, generic pools and corrected bounds. No contradictory entries or new actionable leads. Six verified, none updated or added. Zero bytes proposed or accepted here. [Final acceptance handoff](handoffs/round3-redirect.md). No toolkit issues found ([report](toolkit-issues.md)). Free 24 GiB, scratch 1.2 MiB.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

## Round 3 — final editorial acceptance active

Input pass-003 unchanged after redirect. Verify names, explanations and review against the current source and run the final commentary audit.

## Terminal handoff — Hoops, US NES, round 3

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [pass-003 checkpoint](../maps/pass-003.json) matches [current map](../maps/current.json), [state](state.json) and both frozen commentary inputs. The configured binary returned ok on store validate and map validate. The [checkpoint rebuild](pass-003-verification.json) and [final commentary rebuild](../commentary/verification.json) both matched the unchanged input SHA256 2bfede2f7dbf4e357faca26a7db7bf2d82f98107a3780ceaa4b2a6ef40afc9b1.

All 619 regions carry evidence and cover the image exactly once. Of 20,501 code bytes, 7,227 carry Observed provenance across natural and assisted [scenarios](scenarios.json). The remaining 13,274 are Static. Data comprises 110,587 bytes including the header plus 131,072 CHR bytes. See Pass 003 above for bank counts. All six [lead IDs](leads.json) verified, none outstanding. [Final redirect](redirect/r3-consistency/review.md) found no contradictory sampled fetches. No additional lead changes during acceptance.

The [editorial audit](../commentary/audit.json) passed for 619 regions and 930 units with no deferred range. See [findings](../commentary/editorial-audit.md), [assembly](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [open meanings](../commentary/uncertainties.md). The repeated pair at physical $1982F–$19830 has no confirmed reader. Spare paths have no established natural use. Assisted tests reached Continue and the ending. No exhaustive play or hardware compatibility claim. [No toolkit issues found](toolkit-issues.md).

[Document options](../archive-options.json) retain the handoffs, redirect plans and reviews and earlier commentary findings. Only duplicate workflow instructions from prior commentary snapshots are marked for omission. The archive selection check covered all 33 Markdown files, including 10 recognized paths, 17 additional selections and six omissions. [US edition evidence](gameplay.md) supports the game metadata. Free space 24 GiB and scratch 1.2 MiB. Local handoff ready. No archive run, cleanup or publication.
