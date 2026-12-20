# Investigation ledger

The entries below follow the investigation in order. Pass 003 supersedes earlier unknown counts.

## Pass 001 • disassembly incomplete

No incoming leads. [Routes and gains](scenarios.json), [gameplay](gameplay.md), [checkpoint verification](pass-001-verification.json). Natural startup through possession, then assisted 2v2, password, Around the World and epilogue. $EBC2 increments $6C,X, compares against rule-selected $EC8F and enters phase 3 on winning. $AA4E countdown precedes score comparison, $AA95 increments $B1 on winning and $AAA6 switches to $0C at 15. Edits used this phase contract. No register edits. 3407 union ROM instruction starts from bounded sampled contexts, no aggregate drops or budget stops. Context and hit lists retained in the scenario files. No reliance on raw fallback.

Structural method in dis1.py, flow1.py, tabs1.py and map1.py (historical pass scripts, do not rerun map builder against later state). Reset, NMI and IRQ vectors checked against $FFD0, $E13C and $E17D. Static analysis.discover_context budget 3000 returned 17 candidates, zero diagnostics and no exhaustion. Extended by local official-opcode traversal from validated fetches, jump APIs and handlers. MMC1 $E42C serializes PRG choice, fixed wrappers $E6C9 onward select pairs 8/9, 10/11 and 6/7. NMI selects 6/7 for sound. Main game state runs in 12/13, fixed views omit varying low slots on static paths. Mirrored 48-byte bank suffixes share reset contracts if mapped high. Only bank 15 reset observed. The $FFD7 RMW resets banking before JMP. No execution implied for duplicate JMPs.

Validated paired loads to $37/38 and JMP indirect with coherent routines bounded by table ends, repeated targets and handler branches. $E1D3 uses pushed address minus one, sound dispatch via $ED and $F2. At $A9A6 BNE after BEQ on same flags precludes fallthrough into constants. Additional static routines include bank 6 $83BE (random timer and phase increment), $9821 (signed direction and $0E convergence with scroll updates), fixed $DD50 (parallel slot initialization). Checked indexed bases, nearby transfers, repeated rows and pointer groupings, and screened gaps for sustained official decoding with coherent RAM references. Apparent long decodes in 1/2 and 5 mostly repeated stepped record fields. Sparse bit patterns and duplicated residues include identical last 6766 bytes in pairs 0 and 2 (16 KiB units). Generic data records cover heterogeneous pools without claiming exact stream schemas. CHR section is pattern storage. Revisit generic blocks if contrary evidence arises.

Redirect should compare repeated isolated $60 after tail transfers against neighboring routine epilogues and dispatch conventions, without inferring code solely from RTS. $0E4EF and $1C0F1 both begin 00 60 after a DEY or as a duplicated JMP target. Check BRK padding plus RTI continuation versus placeholder bytes and sound command selection, including whether $A4DE is a meaningful handler. $1982F 00 15 and $1D63F 1C lack direct indexed bases in current code, inspect biased references, indirect reads and continuity with adjacent handlers. $1EBCF JMP $C9CE follows JMP $EB37, test its X/slot contract against other reset paths. These isolated residue questions need independent structural investigation. Ordinary movement or additional story screens unlikely to discriminate. No terminal rejection.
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
