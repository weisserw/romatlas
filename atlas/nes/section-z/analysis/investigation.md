# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 · Section Z, mapper 2 · incomplete

No incoming lead IDs in [leads](leads.json). New local evidence follows. [Verified state](pass-001-verification.json), [source](../generated/pass-001/game.asm), [map](../maps/pass-001.json), [scenarios](scenarios.json) and [bank/trace accounting](pass1/stats.md). Baseline independently verified before annotating. Current disk headroom 21 GiB. No toolkit edits.

### Verified structural work

* P1-Vectors. $1FFFA here would be wrong by the header size. At file $2000A the final six bytes resolve NMI $C45F, reset $C403, IRQ $C518 in fixed 8 KiB slots 14 and 15. Reset initializes stack, waits on PPU status, copies a 6-byte call template from $C447 to $0110 and latches bank 6. NMI saves registers, updates display and temporarily selects audio bank 1. IRQ aliases the RTI. Static analysis.discover_context at [0,1,14,15], budget 30000, use_observed=false yielded 20 candidates without diagnostics before conservative banking/call boundaries. Direct inspection of the reset, NMI and $C7CB frame loop plus contextual execution supplied further roots. RAM PC $0110/$0115 remained separate. A second bounded iterator probe at $D655 used [12,13,14,15]. analysis.references for $D5F4 confirms indirect indexing. analysis.pointers at $D0CF and $D695 produced hypotheses, checked under the contracts below.
* P1-Dispatch. [Static script](pass1/static.py) uses a length/mnemonic cache from physical analysis.decode samples. In this script and [inspection](pass1/inspection.txt), B:AAAA denotes 16 KiB latch and CPU address. B=7 denotes fixed slots. Physical offset $10 + B × $4000 + (AAAA & $3FFF). Lower effective slots 2B,2B+1, upper 14,15. Fixed-only static views leave lower slots unknown. Calls from fixed code into the switchable window require independent context. The $D3BB gameplay calls run in bank 6 as confirmed by first/section traces. $F0BA pushes a new latch onto the software bank stack through $FDD1. $D0D9, $D278 and $D3EF select bank 2 around title/ending/transition calls. $C4B6 and $C4E9 select bank 1. The runs of three-byte JMP entries at $F000, $D000 and bank 2 $8000/$A000 have consistent service destinations and callers.
* $F000->$F0CC, $EAFD and bank 1 $8531 pop the return address, fetch an indexed word after JSR and tail-dispatch. The graph terminates instruction traversal there. For 159 inline intervals, handler starts, following independent instructions, adjacent parameter patterns and shared state handlers delimit the words. $D655 walks $20-byte objects at $0420 using ($BE)=$D692 and object byte 1 as selector. $D695 ends at first fixed handler $D6F5. Entries $25..$2A select bank 2 presentation handlers at $8003/$8006 and $A003..$A00C. Other switchable entries use bank 6 object code, including $2B..$2F loading object state byte $0C and dispatching again. Bank 6 $942D sets the same iterator to $9448 with $10-byte objects. The ordinary graph and these contracts yielded 12,905 instruction starts with zero remaining overlap or illegal decode diagnostics. Not every selector is attested. At 6:$B071/$B085/$B099 prior LDA reads nonzero values from the adjacent indexed lists and BNE joins $B05D, preventing spurious code fallthrough.
* P1-Disk. Fixed $E149 onward contains a separate disk-service code family. Examples include the timed $E149/$E153 loops, mask shadow operations $E161 onward, paired $0100/$0101 interrupt contracts ($E18B, $E1B2, $E1C7), disk polling/writes $4030/$4025 and reverse identifier comparison $E6FC. $E237/$E2B7/$E301/$E32A share stack argument setup at $E3EA/$E3E7 and bounded retry paths. $EE24 is an alternate reset-like routine with PPU waits and disk control initialization. Calls from this family into $F000+ do not establish edges into the cartridge game occupying those addresses. The $E844 return adjustment consumes two embedded bytes (including $C93C etc.), $E3E7 consumes four for the $FF case in $E1F8 at $EF59. $E7BB is also the live RAM-template PPU transfer helper. No disk hardware operation on this mapper inferred.
* P1-Data. [Inspection](pass1/inspection.txt) lists gaps after instruction/inline discovery, physical aliases, endpoint bytes, possible absolute references and apparent raw JMP/JSR matches. These are pre-annotation gaps. [Builder](pass1/build.py) and [accepted proposals](pass1/proposals.json) record individual rationale and exact bounds. Checked $C825 copy descriptors through $C931, group headers at $8000 copied by $D347, section and column indexing at $D5E4, bank 1 command resources after driver code, bank 2 PPU message streams and mask runs, bank 6 sprite/movement records interspersed among handlers, fixed $C100 vector patterns and screen streams at $C970. Incidental $20/$4C matches in pattern planes, audio commands, tile sequences and signed pairs lacked instruction context. The short generic ranges occupy bounded spaces between routines with repeated record forms, adjacent indexed reads or constants. Uniform runs are classified without attributing linker intent. No precise interpretation claimed for generic interiors. The $F543 isolated stack-manipulation fragment has a TSX prologue, paired $0103/$0104 indexed accesses, a five-count push loop, matching add-with-carry adjustment and RTS. Its operational correctness and caller remain unresolved.
* P1-Play. Reached Section 00 naturally, selected all three areas via state edits, sampled Sections 19, 39, 52 and 59, final encounter with active fire, ending movie, credits, title reset and Game Over/Retry. Exact runs, patches and limitations in [scenarios](scenarios.json). [Gameplay notes](gameplay.md) describe external hypotheses. $38 dispatch, $39..$3C substates, $5E/$5F area/section, $0372/$0373 graphics request, $03D5 player Y and $03FE protection countdown enabled shortcuts. No register editing required. Trace capacity zero deliberately drops individual events. All summaries show zero aggregate drops. Startup stopped at 862736 ticks on timeout. Its capture stores the later state at dump time, with tracing disabled after that stop. Raw contextual aggregates and end states per window are in pass1/*.json.gz. The byte gains in [stats](pass1/stats.md) are observed unions, independent of static closure. Later areas added few new fetches until the final encounter. Additional ordinary input permutations lack a clear path to the residuals below.

### Redirect questions, no blanket rejection

* P1-RTS · unresolved. File $19F09 (6:$9EF9) is an extra $60 after $9EF8, with following $9EFE BEQ targeting $9EF8. File $1C018 ($C008) is $60 between bank identity values $00..07 and checksum setup. No accepted incoming edges. Check computed and split targets or evidence for an intentional stub versus a stray byte. Absence of a caller alone cannot decide. Mapper address indexing does not demonstrate actual latch table extension through $C008.
* P1-Tail · unresolved. File $1EFFB..$1EFFE ($EFEB..$EFEE) encodes two immediate loads after repeated calls to $EFE8 whose JSR $FF5C points into current fill. No established continuation contract for the four bytes. File $1F00F ($EFFF) is $85 between a 16-zero span and the game jump table. The zeros alone have static Data evidence. Examine the nearby $EF4C pointer to $EFFF consumed by $E7BB and the other pointers into replaced storage. Determine whether first-byte format or alignment can be justified despite missing successors. Avoid assuming a working complete historical image. Replaying normal play is unlikely to resolve these questions.

### Pass 001 bank counts
ROM classification: 99.99% (131081 / 131088 bytes classified; 7 bytes unknown).

26918 code, 104163 non-code, 6270 observed code bytes in aggregate windows. All 1027 regions have structural evidence. 54 explicit labels. Commentary pending.

| Physical PRG bank | Code | Non-code | Unknown | Observed code |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 2350 | 5842 | 0 | 1659 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 1663 | 6529 | 0 | 327 |
| 5 | 912 | 7280 | 0 | 119 |
| 6 | 0 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 0 | 0 |
| 11 | 0 | 8192 | 0 | 0 |
| 12 | 6822 | 1369 | 1 | 733 |
| 13 | 4177 | 4015 | 0 | 444 |
| 14 | 4529 | 3662 | 1 | 1366 |
| 15 | 6465 | 1722 | 5 | 1622 |

Remaining file offsets $19F09, $1C018, $1EFFB, $1EFFC, $1EFFD, $1EFFE, $1F00F.


## R1 redirect · pass-001

[Contracts and rejection review](redirect/r1-contracts/evidence.md) · [handoff](redirect/r1-contracts/handoff.md) · [leads](leads.json). Three proposals pending independent review. The exact complement is unchanged. Separate blocked records cover each return byte and the interrupted load pair. No rerun of prior gameplay.

## Pass 002

[Original proposals and residual review](redirect/r1-contracts/evidence.md) · [independent decode and candidate edits](pass2/update.txt) · [script](pass2/update.py). Static corrections all in fixed physical bank 15, [null,null,14,15]. No disk operation or natural entry inferred.

* C1-Stack verified $1F553–1F577, Data to Code. Compared the $F543 prologue, paired stack accesses and carry chain with $E844. The branch $F556 returns to $F552, pushing five times before adding five to the outer address. No Y increment and X zero at both stores mean repeated values and absolute low stack slots. An ordinary return is doubtful. The preceding RTS and following observed actor code delimit the fragment. No record explains these interlocking operations.
* P1-Tail.Display verified $1F00F Static Data. $EF4C stacks $EF4E. $E844 reads the next word through the outer return and adjusts it by two. At $E815 the negative $85 at $EFFF returns immediately to $EF51. The ten-byte comparison from $EFF5 ends just before this, though a separate file scan may overlap. The next call uses $F01C inside known game code. Retain that code and $F000. The external listing below shows a different positive record at $EFFF. This annotation concerns only the present negative head and does not identify original bytes or intent.
* R1-Font verified $1E010–1E158 Image. Independently grouped the 328 bytes after the leading zero into 41 masks. Ten digits, 26 capitals, a blank and three marks precede a ring whose first and last rows match. $E148 closes it. The $E149 PHA starts a delay that sets carry itself. No specific upload base assumed.
* P1-Tail.Loads reopened and verified $1EFFB–1EFFE Static Code. Prior local evidence could not distinguish inline data. New independent [FDS technical reference](https://www.scribd.com/document/100117455/FDS-Technical-Reference) boot listing at $EF07 through $EFF4 places three calls at the same addresses ($EF07/$EF9A/$EFC6), the same JSR $FF5C at $EFE8 and X=$80 then A=$9F loads exactly where the local prefix survives. The documented continuation supplies Y=$BF and calls $E9D3. Local $E9D3 saves X as the bottom index, decrements the indexed timer and uses A or Y for a descending counter scan. This discriminates the immediate setup from inline arguments in this particular service. The local zero run replaces the documented LDY starting at $EFEF, and $FF5C is fill. Neither continuation nor return is assumed. No more disk bytes inferred from that listing.
* P1-RTS.Fire remains blocked $19F09 bank 12 [12,13,14,15]. [Natural and patched](pass2/fire.txt) A+B inputs and [pickup](pass2/take.txt) distinguish the special selection success and low-energy failure paths. Both fetch $9EF8, neither $9EF9. That corroborates the earlier branch analysis without resolving the second return versus stray data. Reopen with a distinct supported target or byte consumer. P1-RTS.Latch remains blocked $1C018 fixed 14. The eight-value sequence ends at 7. The next routine starts at $C009 and checks $C100 onward. Even a stale checksum would not place a disabling return at $C008. Reuse the [split review](redirect/r1-contracts/evidence.md#rejection-review-and-residuals) pending a discriminator. No further supported path into either isolated byte. See [checklist](scenarios.json) for all three areas, boss and terminal visits. Other inventory and generator permutations lack a relevant control or data path.

### Round 2 disassembly · pass-002 · incomplete

[Handoff](pass2/handoff.md) · [investigation](investigation.md#pass-002) · [checkpoint](pass-002-verification.json) · [trace union](pass2/stats.md) · [scenarios](scenarios.json). Verified C1-Stack, P1-Tail.Display, R1-Font and reopened P1-Tail.Loads. Both P1-RTS leads blocked. Validated before and after reload. State, exported and checkpoint maps identical SHA-256 0235fc3d2670373a3e80d8be45db5a41b6dad16a8648127001eb69e6dbc04d54. Byte-identical assembly. Three added windows contributed 159, 6 and 165 newly observed code bytes from special selection, artificial low energy and pickup respectively. 3,258 total unique ROM starts, zero aggregate drops. [Toolkit issues](toolkit-issues.md) unchanged. One confirmed input bug NES-01 worked around with buttons arrays, no suspected bugs, missing features or toolkit blockers. 21 GiB free, scratch 6.4 MiB.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

26959 code, 104127 non-code, 6600 observed code bytes in aggregate windows. All 1047 regions have structural evidence. 57 explicit labels. Commentary pending.

| Physical PRG bank | Code | Non-code | Unknown | Observed code |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 2350 | 5842 | 0 | 1660 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 1663 | 6529 | 0 | 327 |
| 5 | 912 | 7280 | 0 | 119 |
| 6 | 0 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 0 | 0 |
| 11 | 0 | 8192 | 0 | 0 |
| 12 | 6822 | 1369 | 1 | 782 |
| 13 | 4177 | 4015 | 0 | 568 |
| 14 | 4529 | 3662 | 1 | 1431 |
| 15 | 6506 | 1686 | 0 | 1713 |

Remaining file offsets $19F09, $1C018.


## r2-boundaries · pass-002

[Plan](redirect/r2-boundaries/plan.md) · [rejection review and exact ledger](redirect/r2-boundaries/handoff.md) · [read-only results](redirect/r2-boundaries/review.txt). No implicit cross-bank resume at $9EF9. The checker fails on this image but excludes $C008 and has no bypassed entry established. Both singleton $60 bytes remain ambiguous. Satellite state 1 supplies Y=4 to the cue test. No further structural proposal.

## Pass-003 · round 3 disassembly complete under user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The pass-002 store, current export and checkpoint matched. The entire physical complement including the header was exactly `[[106249,1],[114712,1]]`, two bytes within the ten-byte limit. The user authorized generic Data of unknown meaning for this batch only, without further investigation. Both annotations use map.annotate, Manual provenance, confidence 0, no label or execution view. The [prior review](redirect/r2-boundaries/handoff.md) still applies.

- P1-RTS.Fire, file $19F09 (106249), length 1, PRG 12 at $9EF9 with [12,13,14,15], ID 1049. Exits select the previous return. This $60 could be a second RTS or a constant.
- P1-RTS.Latch, file $1C018 (114712), length 1, fixed PRG 14 at $C008, ID 1050. The latch indices end at 7 and the checker starts at $C009. This $60 could be a guard RTS or a constant.

Both [leads](leads.json) remain unresolved as structural questions. Evidence covers 131,086 bytes (26,959 code and 104,127 non-code). Two fallback bytes bring mapped non-code to 104,129. All 1,047 previous regions are unchanged. Observed code remains 6,600 bytes including artificial [scenarios](scenarios.json). No new execution or research.

Store validation passed before and after annotation and after reload. [State](state.json), [export](../maps/current.json) and [validated checkpoint](../maps/pass-003.json) match exactly. [Generated source](../generated/pass-003/game.asm) rebuilt [byte-identically](pass-003-verification.json). Input SHA-256 unchanged. [NES-01](toolkit-issues.md) remains worked around. No new issues or blockers. [Commentary handoff](pass3/handoff.md). Free 21 GiB, scratch 6.4 MiB.

| Physical PRG | Code | Proven non-code | Manual fallback | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| 0 | 0 | 8192 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 | 8192 | 0 |
| 2 | 2350 | 5842 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 | 8192 | 0 |
| 4 | 1663 | 6529 | 0 | 8192 | 0 |
| 5 | 912 | 7280 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 | 8192 | 0 |
| 8 | 0 | 8192 | 0 | 8192 | 0 |
| 9 | 0 | 8192 | 0 | 8192 | 0 |
| 10 | 0 | 8192 | 0 | 8192 | 0 |
| 11 | 0 | 8192 | 0 | 8192 | 0 |
| 12 | 6822 | 1369 | 1 | 8192 | 0 |
| 13 | 4177 | 4015 | 0 | 8192 | 0 |
| 14 | 4529 | 3662 | 1 | 8192 | 0 |
| 15 | 6506 | 1686 | 0 | 8192 | 0 |
