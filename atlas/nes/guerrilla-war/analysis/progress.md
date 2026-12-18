# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized workspace without a baseline or prior leads. Verification and output checkpoint pending.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 99.99% (262125 / 262160 bytes classified; 35 bytes unknown).

[Internal state](state.json) and [export](../maps/current.json) match [checkpoint](../maps/pass-001.json). [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both rebuilt byte-identically, SHA-256 07a16e83dc16934e0a678ae868fe8c863a56bfaaf1f17c28925cc1088a6fadbd. Map SHA-256 9e8ea805cb5bdfb68cb044fa91de93039dd34fa7a828e615c7d8147a746dd982. [Validation](r1/apply.log) passed. [Metrics](r1/metrics.py) count 20,499 code bytes (9,950 static, 9,979 controller-observed, 570 only observed after edits), 108,923 Data, 1,631 Text and 131,072 Image. No input leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| Physical bank | Classified per bank | Unknown per bank |
| --- | ---: | ---: |
| iNES header | 16 | 0 |
| PRG 0–9, 11–13 | 8192 | 0 |
| PRG 10 | 8190 | 2 |
| PRG 14 | 8191 | 1 |
| PRG 15 | 8160 | 32 |
| CHR 0–15 (8 KiB) | 8192 | 0 |

[Scenarios](scenarios.json), [gameplay](gameplay.md), [route states](r1/routes.log) and [replay](r1/play.py) document normal areas 1 and 9, pause/status, artificial stages 5, 7, 10, game over, victory and staff. No verified boss. Further movement needs the spawn row and object-state contract in F15A/F1DD, not repeated input. No register edits. Named snapshots are local and reproducible by route. Zero-capacity detail drops expected, every saved aggregate has zero overflow. No timeout or freeze in accepted windows. Early collection attempts stopped for a pagination loop and existing PPM destination, corrected in the saved replay. Replays need fresh scratch capture names. Frame-only probes never supplied observed classifications.

[CFG examiner](r1/build.py), [entry review](r1/entry-review.txt), [per-opcode origins](r1/cfg.json) and [pre-data gaps](r1/gaps.txt) retain evidence. CFG values list length, provenance category, root reason, one predecessor if recorded and actual trace windows/banks. Mapped MMC1 mode keeps 14/15 fixed, lower slots unspecified on fixed-only code and explicitly paired on switchable code. C019–C032 configures MMC1, C8F5 selects the lower pair, NMI saves and restores it around audio. Dynamic roots require actual ROM coverage and a matching CPU context, excluding RAM trampolines. Vector discovery returned 21 static candidates without diagnostics. Followed direct branches and calls, ordinary returns to mapped callers, and dispatch contracts below. No code accepted solely by decoding. Static confidence .98, observed 1.0. $819B in pair 10/11 branches into the preceding STA operand at $8198, a possible alternate ASL A view. Map uses the primary linear view. At $FABA the BPL after accumulator LSR must branch, so no false CPX immediate across the AND target.

Dispatchers C0BF, CBC9, DECD, F307 and banked 81BD (audio), 82A3 (landing), 8F0D/8F3E/9029 (credits), 9F93/A17A (options), AB5C (briefings) build indirect jumps, mostly via RAM. Handlers reuse cursor, X slot, status flag or phase fields and rejoin matching loops. Four bank-10 inline PPU consumers use stacked return addresses. 97C5 advances past a word, 983F through FF, 9917 and 99B8 through marker-delimited groups with a continuation flag. Forty records excluded. Bank-paired resource blocks were sampled throughout with [page scan](r1/scan.py), consumer checks, repeated layout inspection and control-transfer motif review. Stage maps and demo pairs, attribute and spawn arrays, indexed command streams, sound envelopes and sprite quadruples justify structural data. Shared record tails and uniform fills do not imply a single schema. CHR boundaries derive from iNES layout. Smaller tables were checked against adjacent control flow, references and repeated signed values or masks. No natural reachability inferred for static routines.

### Remaining physical offsets, inclusive

- 14D54, 15231, 1C778, 1F6DC, 1F8D8 each hold an isolated RTS, and 1EE17–1EE18 holds CLC/RTS. Test alternate or implicit callers and adjacent record length before choosing code or data.
- 1FAB1 and 1FACC hold E0 near the attribute unpacker. Check for an alternate flag-setting path or local filler pattern. FA82/FA86 vicinity calls FAA2 past the former. The LSR/BPL and BMI split bypasses the latter.
- 1FFB3–1FFC7 and 1FFCB–1FFCF include four NOP runs with RTS plus two aligned self-jumps. Compare four eight-byte slots at FFA0 through FFBF with active neighboring jump entries. Separate stub roles from the uncertain executable versus fill status of their tails. No broad rejection intended.

Hand off to full current-source commentary, then redirect. Readability and editorial review remain separate. Disk check at handoff showed 24 GiB free and 7.2 MiB scratch.

## Round 1 · commentary active

Input pass-001 verified byte-identical. Classification percentage reported to user. No prior commentary credit. Complete classified source review before redirect.

## Round 1 commentary • pass-001 • current-source readability complete

ROM classification: 99.99% (262125 / 262160 bytes classified; 35 bytes unknown).

[Handoff](commentary-round1.md) to redirect. No lead IDs consumed or issued. Maps untouched, all 657 source entries reviewed and all 35 unknown bytes explained as unresolved. [Final verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Final editorial acceptance pending. No toolkit issues found. At handoff 24 GiB free and 7.2 MiB in traces/scratch.

## Round 1 · redirect active

Input pass-001 and [review handoff](commentary-round1.md). All 657 regions reviewed, byte identity verified, ten residuals. No prior lead IDs.

## Round 1 redirect • r01-a • pass-001

ROM classification: 99.99% (262125 / 262160 bytes classified; 35 bytes unknown).

[Review, primary evidence, complement and stop reasons](redirect/r01-a/results.md). [Leads](leads.json) adds R1-credit, R1-bridges, R1-tails, R1-attributes and R1-contact. Five independent static proposals total 31 bytes, zero accepted in redirect. Contact is a weaker conditional inference. Review each in disassembly. No map, ROM, source or verification change. Four duplicate RTS bytes still ambiguous after reference, bank, stack, pattern and adjacent structure checks. No further promising test identified on current evidence. [Progression](scenarios.json) now includes a guarded area-10 boss, defeat and congratulations after RAM edits. No natural completion claim. No toolkit issues found. [Report](toolkit-issues.md). Disk 24 GiB free, 7.2 MiB scratch.

## Round 2 · disassembly active

Input pass-001, [round 1 redirect](redirect-round1.md), R1-credit, R1-bridges, R1-tails, R1-attributes and R1-contact await independent assessment. Preserve commentary for refresh.

## Round 2 disassembly • pass-002 • incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounded percentage only. [Checks](r2/review.py) and [validation log](r2/apply.log) restored pass-001 via r1.py, checked physical bytes against banked views, and added ten Static regions. [Metrics](r2/metrics.log) from [internal state](state.json) verify all 647 old regions unchanged and all 657 classified regions carry evidence. 20,508 code and 241,648 non-code bytes including header, text and images. [Export](../maps/current.json) equals [pass-002](../maps/pass-002.json), SHA-256 bbf9312e0ee3679d94793bdfafdcc97e0bb45caf3ae7cea0296ab0fc10afcf7f. [Checkpoint verification](pass-002-verification.json) validated and rebuilt [source](../generated/pass-002/game.asm) byte-identically, SHA-256 07a16e83dc16934e0a678ae868fe8c863a56bfaaf1f17c28925cc1088a6fadbd.

| Physical bank | Code | Data | Classified | Unknown |
| --- | ---: | ---: | ---: | ---: |
| Header | 0 | 16 | 16 | 0 |
| PRG 0–7, 9, 13 each | 0 | 8192 | 8192 | 0 |
| PRG 8 | 1775 | 6417 | 8192 | 0 |
| PRG 10 | 3371 | 4820 | 8191 | 1 |
| PRG 11 | 1238 | 6954 | 8192 | 0 |
| PRG 12 | 587 | 7605 | 8192 | 0 |
| PRG 14 | 6905 | 1286 | 8191 | 1 |
| PRG 15 | 6632 | 1558 | 8190 | 2 |
| CHR 0–15 each | 0 | 8192 | 8192 | 0 |

[Lead outcomes](leads.json), [primary review](redirect/r01-a/results.md), [references](redirect/r01-a/refs.txt). All five verified for structure only, 9 code and 22 data bytes. Fixed MMC1 pair 14/15, lower pair unspecified except credit [10,11,14,15]. Physical offsets inclusive in hex. Reopen only with contrary entry, overlap or bank evidence.

- **R1-credit** · 14D54, code. Two screen-window JSRs to FFA0 retain pair 10/11 and one return through FD05 to FD7A JMP 8D44. Carry branches before PHP, the preceding four-sprite count ends exactly here, and reset starts at 8D45. All seven normal directory bases plus even 254×8 stay below 10000 hex. Exceptional return structure only.
- **R1-bridges** · 1FFB8–BA and 1FFC0–C2, code. FFA0 calls, C0CF mode 12h word FFB8 and four calls to FFC0 independently anchor the eight-byte grid. Both interior JMP operands equal their exact slot starts, giving stationary loops.
- **R1-tails** · 1FFB3–B7, 1FFBB–BF, 1FFC3–C7, 1FFCB–CF, generic data. Every unconditional head bypasses the identical five-byte remainder, including the self-loops. The EA×4 and 60 sequence occurs only in these four slots. Raw word matches resolve to unrelated fields or instruction fragments, no CFG branch enters. A callable delay would require a second entry convention lacking support. No original filler convention claimed.
- **R1-attributes** · 1FAB1 and 1FACC, generic data. Two JSRs target FAA2 beyond RTS/E0. BMI targets FABD and two logical shifts force BPL back to FAB4 for every input. E0 as CPX would consume actual STY or AND opcodes, continuing into indexed indirect EOR and BRK or unofficial indirect SLO, incompatible with row and palette indexing. Repeated isolated separators within the same consumer.
- **R1-contact** · 1EE17–18, code, moderate confidence. DE7C tests the probe result via BCC. A detached CLC/RTS preserves X and supplies that precise negative result given an ordinary return frame, matching the tails of both EE46 and EEE9 rejection paths. EC17 and EC24 bind the 16 selectors and schedule at EE09 with 4/4/6 valid triples and terminators. Extending to EE07 yields first target 60 hex outside 32 slots. The independent ABI and both matching negative exits favor code over a stray data pair. EE06 already returns, no entry or fallthrough inferred.

[Scenario checklist](scenarios.json) reused. Controller areas 1 and 9, status, artificial 5/7/10, game over, guards, leader defeat, congratulations and staff cover the practical milestones. No new execution or edits required. The [last six windows](redirect/r01-a/hits.txt) stayed inside the prior CFG. [Coverage union](r2/metrics.py) counts 4,864 controller instruction starts spanning 9,979 bytes plus 629 artificial-only starts spanning 1,341 bytes including redirect, with original map provenance unchanged. No new entry evidence for the remaining gaps.

Remaining physical 15231 ($9221 pair 10/11), 1C778 ($C768 bank 14), 1F6DC and 1F8D8 ($F6CC and $F8C8 bank 15). Rechecked the four exits and [word and branch evidence](redirect/r01-a/check.txt). Each follows a balanced RTS before an independent routine. Neither a shared stride nor a distinct flag result ties these bytes to their neighbors. A spare return and a separator remain plausible. A computed entry or independently anchored template would discriminate. Forced PC and additional ordinary play would not. Hand off to full commentary refresh then redirect. Replace PossibleCreditReturn with CreditCarryReturn and revisit the former gaps. Readability and editorial review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 24 GiB free and 7.2 MiB scratch at handoff.

## Round 2 · commentary active

Input pass-002, five accepted leads. Rounded percentage and four unknown bytes reported to user. Refresh prior reviewed source and verify.

## Round 2 · commentary complete for pass-002

[Handoff](commentary-round2.md). [Prior commentary](round-1/commentary/) preserved. Both frozen inputs match the pass-002 checkpoint. Reviewed 661 entries and 995 units, including all ten changed regions and area 10 dependencies. [Verification](../commentary/verification.json) matched all 262,160 bytes and [reading copy](../commentary/reading-after.asm) refreshed. Four unknown bytes remain at physical 15231, 1C778, 1F6DC and 1F8D8 hex. Classification incomplete, editorial acceptance pending. No toolkit issues found. [Report](toolkit-issues.md). Free space 24 GiB, scratch 7.2 MiB.

## Round 2 · redirect active

Input pass-002 and [commentary handoff](commentary-round2.md). All 661 entries reviewed, byte identity verified, four residuals. No unconsumed ready leads.

## Round 2 redirect • pass-002 • incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounded only. [Exact complement, rejection review and control comparisons](redirect/r02-a/results.md). [Lead history](leads.json) adds r02-a with zero new or updated IDs. Zero proposed or accepted bytes. Physical 15231, 1C778, 1F6DC and 1F8D8 each remain ambiguous between a standalone return and inter-routine data. Comparable handlers and helpers commonly follow the previous RTS directly, and known bare returns have separate dispatch or transfer evidence. No further discriminating test identified. [Progression](scenarios.json) and [execution metrics](r2/metrics.log) reused. No toolkit issues found. [Report](toolkit-issues.md). Source, checkpoint and state unchanged. Coordinator rejection review pending.

## Round 2 · coordinator rejection review accepted, final editorial checks active

I compared [the rejection review](redirect/r02-a/results.md), [directory and call controls](redirect/r02-a/compare.txt), [reference fields](redirect/r01-a/refs.txt), [word and relative results](redirect/r01-a/check.txt) and the adjacent routines in the reviewed assembly. Scene 02 and mode 13h copy actual successor addresses without decrement. The transfer wait returns normally and the camera loop consumes no caller return address before its final RTS. Direct calls skip both disputed bytes in these last cases. The apparent words belong to text, state or sprite records. This limits the negative evidence to the inspected paths. It does not eliminate computed entry. Equally, the same classes of successors commonly follow a single return, ruling out a necessary spacer. The four second returns lack the credit jump, the contact exit's independent carry result and the regular fixed-slot boundary rule. Repetition alone predicts either optional separators or spare returns equally well. No independently justified new test emerged. Stop structural work incomplete at pass-002, four unknown bytes, zero ready leads. Retain current-source review for final acceptance.

## Final editorial acceptance · pass-002

[Findings](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) accepted 661 regions and 995 units. Corrected mode and transfer constants, fade entries, player freeze and movement notes. Fresh byte-identical rebuild matched 07a16e83dc16934e0a678ae868fe8c863a56bfaaf1f17c28925cc1088a6fadbd. [Reading copy](../commentary/reading-after.asm) refreshed. [Handoff](commentary-round2.md). Terminal classification remains incomplete with four bytes at physical 15231, 1C778, 1F6DC and 1F8D8 hex. No toolkit issues found. [Report](toolkit-issues.md). 24 GiB free, scratch 7.2 MiB.

## Terminal handoff · round 2 · incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounded. [Pass-002](../maps/pass-002.json) is final. Independent store and portable map validation passed. Both maps match the checkpoint and both frozen commentary inputs. The reviewed units partition the exact 20,508 code and 241,648 data bytes, excluding 0x15231, 0x1C778, 0x1F6DC and 0x1F8D8. [Review decision](redirect/r02-a/results.md) accepted above. Five [leads](leads.json) verified, none ready. [Current source](../commentary/source/game.asm) matches [audit](../commentary/audit.json) and [verification](../commentary/verification.json), and its expanded reading copy matches exactly. [Archive options](../archive-options.json) account for all 13 additional Markdown paths. Ten retain findings and handoffs, three are old copies of preparation instructions. The US title and year agree with the [USA cartridge record](https://nescartdb.com/profile/view/2892/guerrilla-war) and [release listing](https://gamefaqs.gamespot.com/nes/587321-guerrilla-war/data). No archive, publication or cleanup performed.

## Round 3 disassembly · pass-003 · user-authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This total includes four user-authorized manual assignments. Structural evidence still supports 262,156 bytes. The [preflight and API log](r3/manual.log) and [checks](r3/manual.py) confirmed the entire physical complement of pass-002 before mutation, exactly `[[86577,1],[116600,1],[128732,1],[129240,1]]` in decimal offset and length pairs including the header. The user waived structural proof only for those four single bytes. New IDs 658–661 in that order are unlabeled generic Data with Manual provenance and confidence 0.5 to express ambiguity. All 657 prior regions remain identical.

Physical 0x15231 maps to $9221 in [10,11,14,15]. Physical 0x1C778, 0x1F6DC and 0x1F8D8 map to $C768, $F6CC and $F8C8 in [*,*,14,15]. Each second $60 could be a standalone return or inter-routine data. Meaning remains unknown. The [prior review](redirect/r02-a/results.md) found neither a discriminating entry nor an independent spacing rule. The manual decision supplies no new structural or execution evidence. [Five leads](leads.json) remain verified, none ready. Reused [scenarios](scenarios.json) without further runs or patches.

[Bank counts](r3/manual.log) show 8,192 classified and zero unknown per PRG and CHR bank 0–15, plus 16 classified header bytes. Total code 20,508 and data 241,652. Internal validation passed before and after annotation. Saved state, current export and [pass-003](../maps/pass-003.json) match. Portable validation and the [fresh rebuild](pass-003-verification.json) passed with byte-identical SHA-256 07a16e83dc16934e0a678ae868fe8c863a56bfaaf1f17c28925cc1088a6fadbd. No toolkit issues found. [Report](toolkit-issues.md). Hand off for commentary refresh and editorial verification against pass-003.

## Pass-003 commentary and final editorial acceptance

[Handoff](commentary-round3.md). Preserved [round 2](round-2/commentary/). Both frozen inputs match pass-003. [Audit](../commentary/audit.json) passed 661 regions and 999 units covering 262,160 bytes. Fresh byte-identical rebuild and reading copy checked. No readability gaps. Four Manual Data assignments remain structurally ambiguous as [documented](../commentary/uncertainties.md). No new leads or toolkit issues found. [Report](toolkit-issues.md). 24 GiB free.

## Round 3 redirect · pass-003 · closed

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Handoff](redirect-round3.md) confirms the empty physical complement. Structural evidence covers 262,156 bytes and four [Manual Data exceptions](manual-fallback.md) retain unknown meaning. [Pass r03-a](leads.json) leaves all five leads verified and none ready. Reused the accepted r02-a review without new experiments. No toolkit issues found. [Report](toolkit-issues.md).

## Round 3 · terminal coordinator handoff · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Coverage is complete under the [user-authorized exception](manual-fallback.md). Structural evidence covers 262,156 bytes. The other four remain ambiguous. The [prior review](redirect/r02-a/results.md) and [transfer comparisons](redirect/r02-a/compare.txt) still support that distinction. No new entry or spacing evidence arose. Round 3 took pass-002 to [pass-003](../maps/pass-003.json), then [commentary](commentary-round3.md) and [redirect](redirect-round3.md) kept that checkpoint unchanged. No lead IDs consumed or produced in any phase. All five earlier leads remain verified.

Independent store and portable map validation passed. The saved state, export, checkpoint and frozen commentary inputs match. The [checkpoint rebuild](pass-003-verification.json) and [strict editorial audit](../commentary/audit.json) reproduced the unchanged ROM. All 661 regions and 999 units partition the entire physical image and point into their corresponding [source](../commentary/source/game.asm) blocks. The [reading copy](../commentary/reading-after.asm) matches the expanded source.

[Archive options](../archive-options.json) retain the exception, final handoffs and prior findings among 16 additional documents. Six historical preparation files are marked for omission. No unrecognized Markdown remains. US metadata was checked against the [gameplay record](gameplay.md) and the sources in the exception record. No toolkit issues found. [Report](toolkit-issues.md). Disk free 24 GiB, scratch 7.2 MiB. Ready for archive. No archive, publication or cleanup performed.
