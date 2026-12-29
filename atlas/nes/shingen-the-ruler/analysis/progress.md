# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input initialized workspace, no checkpoint or incoming leads. Baseline pending.

### Round 1 intermediate findings
[Baseline](baseline-verification.json) verified byte-identical. English Shingen the Ruler. [Route](round1/route.json) records boot, new campaign, January 1545, Kai commands and Suruga expedition. Buttons before use-buttons-array were idle due to inapplicable per-button syntax. Boot and attack traces aggregate without losses. Candidate CFG in r1static.py uses $CDBF and $C3E6 bank call contracts, $8972 ownership loop in PRG 28. Gaps under review, no lead IDs. Final counts and verified map pending.

## Disassembly handoff · pass-001

### Pass 001 · Shingen the Ruler · incomplete
ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

59,662 code and 202,491 data (including title Text and header), all 522 regions carry evidence. These are structural annotations. Full commentary is pending. [Bank counts](round1/counts.md), [scenario checklist](scenarios.json), [exact replay](round1/replay.json), [trace gains](round1/trace-summary.json), [internal map](state.json), [checkpoint map](../maps/pass-001.json), [verified rebuild](pass-001-verification.json). Internal map.validate passed and the exported current.json matched the internal state. Checkpoint validated, generated and rebuilt byte-identically with map SHA-256 697ccc34f1365e15b73d32ffb268803a8810c2992691d224a281ef214832a923.

- Session began with empty initialized map. No incoming lead IDs. [Vector discovery](round1/vectors.json) returned 113 candidates, no diagnostics. $FFFA–FFFF target $FEF8, $FFD9, $FEA0 in bank 31. Reset code replicates at each 16 KiB tail with an INC serial reset before jumping to $FE00. Only final page seen at power-on. $C8F9 writes MMC1 serial values, $C00A selects PRG and records $0206. $C3E6 preserves the active page, selects $3D, calls through $3E/$3F then restores. $CDBF sets those arguments from A/Y/X. In the steady mapping, page p means slots [2p,2p+1,30,31]. Fixed routines with variable caller page leave the low pair unspecified. $FD00 family explicitly selects audio page 12 and restores. Do not propagate switched bank state past arbitrary calls.
- [Static review](r1static.py) and [bank calls and regions](r1map.py) supplement the toolkit with an aligned traversal following direct edges, audited bank descriptors and compatible exits. $97EE and $981E in PRG 28 supply manual and automated command handlers. $89xx uses cross-bank word calls. The PRG 10 $859D list has just two supported page-14 jump slots before display stream pointers. Interpreting the rest as handlers caused opcode conflicts. Same issue with page-5 $AC60 in $893D, so no traversal based on that slot. In PRG 26 the ACxx–AFxx slices use repeated battle flag masks, state updates and loop exits. Local helper entries also include register/stack and write contracts, such as $FEBC checking TSX against the saved depth and $BFA1 on PRG 9 clearing Y bytes of the sprite buffer by fours. No execution claims for orphan entries. $9C4A in PRG 26 self-targets exactly as a three-byte spin after a tail jump. Review as a trap, natural use unknown.
- [Gap checks](r1refs.py) and [island checks](r1islands.py) inspected references, long official opcode runs, nearby instructions, repeated planes and record fields. Apparent code in large non-code spans resolved to tile rows, indexed control streams, character codes, stepped words or tables. Generic regions may contain multiple formats. Indexed origin $A000 in PRG 11 holds initial campaign values. PRG 24 colors at $96F4–9713 are entirely copied by $95EA's 32-byte loop. PRG 21 $BC13 also encodes page 12 $9703 via $CDBF. That final palette slice could have dual use (SEC/SLO on mirrored RAM before $9714), not claimed observed. [Partitioned annotation](r1save.py) used map.annotate with an empty base per batch of 12 after a single large invocation was terminated. Reassigned unique IDs across accepted batches before combined map.load and validation. The one-shot import scripts target the initial empty workspace only.
- Execution evidence consists of 1,573 distinct physical opcode starts (910 in natural windows, 1,163 in artificial windows with overlap). Splitting by structural boundaries keeps mixed regions Static with exact trace subsets listed. Zero detail capacity intentionally dropped individual events. No aggregate drops. A preliminary 100-frame traced probe hit 30 seconds at frame 67 and was excluded. Short windows with fresh aggregates replaced it. Initial singular controller parameters were idle until the use-buttons-array marker. [Normalized steps](round1/replay.json) reflect actual input. Natural progression reached orders and Suruga mobilization. Artificial allocation produced field play. [Final ownership check](r1ending.py) preserved the live bank-call stack and led to the [capital procession](round1/summit.png), [unification](round1/credits.png) and [epilogue](round1/endingtext.png). No claim of unassisted conquest. Other territories require a supported winner and campaign record transition, PRG RAM not directly editable. Repeating opening play offers little evidence for the residuals.
- Remaining physical intervals, half-open. PRG 26 [0x352A6,0x352A7) at $9296 is an isolated RTS after a backward jump. PRG 28 [0x38265,0x38268) at $8255 is LDA $6006 skipped by BEQ and preceded by JMP, the following $8483 call overwrites A immediately. PRG 30 [0x3C3E2,0x3C3E4) at $C3D2 is 42 41 between RTS and input helper, no obvious direct consumer, a tiny data pair or orphan fragment. [0x3C51E,0x3C51F) at $C50E is EA between RTS and a helper, NOP entry or alignment unclear. Redirect can examine split low/high address loaders, alternative local entry contracts, instruction tails or homologous blocks. No direct stable target emerged for these boundaries. No broader format claim is needed for generic data if supported. 
- [Toolkit report](toolkit-issues.md) NES-001 confirmed input documentation mismatch, one bug, no blockers. Use buttons arrays.

| PRG 8 KiB | Code | Data | Classified | Unknown | Traced PC |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 1220 | 6972 | 8192 | 0 | 0 |
| 2 | 925 | 7267 | 8192 | 0 | 0 |
| 3 | 7 | 8185 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 8192 | 0 | 0 |
| 5 | 999 | 7193 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 782 | 7410 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 1875 | 6317 | 8192 | 0 | 0 |
| 10 | 6149 | 2043 | 8192 | 0 | 73 |
| 11 | 485 | 7707 | 8192 | 0 | 7 |
| 12 | 0 | 8192 | 8192 | 0 | 0 |
| 13 | 513 | 7679 | 8192 | 0 | 0 |
| 14 | 749 | 7443 | 8192 | 0 | 0 |
| 15 | 7 | 8185 | 8192 | 0 | 0 |
| 16 | 0 | 8192 | 8192 | 0 | 0 |
| 17 | 144 | 8048 | 8192 | 0 | 0 |
| 18 | 0 | 8192 | 8192 | 0 | 0 |
| 19 | 767 | 7425 | 8192 | 0 | 0 |
| 20 | 0 | 8192 | 8192 | 0 | 0 |
| 21 | 4515 | 3677 | 8192 | 0 | 0 |
| 22 | 0 | 8192 | 8192 | 0 | 0 |
| 23 | 470 | 7722 | 8192 | 0 | 0 |
| 24 | 2548 | 5644 | 8192 | 0 | 360 |
| 25 | 2624 | 5568 | 8192 | 0 | 0 |
| 26 | 8191 | 0 | 8191 | 1 | 143 |
| 27 | 5235 | 2957 | 8192 | 0 | 0 |
| 28 | 7576 | 613 | 8189 | 3 | 100 |
| 29 | 8028 | 164 | 8192 | 0 | 23 |
| 30 | 3742 | 4447 | 8189 | 3 | 576 |
| 31 | 2111 | 6081 | 8192 | 0 | 291 |

## Round 1 · commentary active

Input [pass-001](round1/handoff.md), verified, no lead IDs consumed or produced. Four residual intervals.

### Round 1 · commentary handoff

[Current-source review](round1/commentary.md) complete on pass-001, map and internal state unchanged. All 526 entries and 1,381 unit slices reviewed, four unresolved intervals explained. [Fresh comparison](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No lead IDs consumed or issued. [Redirect questions](../commentary/uncertainties.md) ready. Classification incomplete with seven unknown bytes. Final editorial audit pending.

## Round 1 · redirect active

Input pass-001 and [commentary handoff](round1/commentary.md). Four gaps, succession call and support selectors under investigation.

### Redirect r1 · pass-001 incomplete

[Evidence and exact ledger](redirect/r1/handoff.md), [leads](leads.json), [trace summary](redirect/r1/summary.txt). Input 697ccc34… unchanged. R1-D2 proposes two new generic data bytes. R1-HEIR proposes dual-role correction on 17 palette bytes with executed context. No accepted changes, seven unknown. R1-MOVE, R1-BOX, R1-SLOT and R1-SUPPORT blocked after comparisons. Artificial field result reached siege and a January age edit confirmed succession. Four windows add 1,281 physical starts, total 2,854. [Toolkit](toolkit-issues.md) NES-001 confirmed documentation mismatch, no blocker. Return ready leads to disassembly.

## Round 2 · disassembly active

Resume pass-001, incoming R1-D2 and R1-HEIR from [redirect](redirect/r1/handoff.md).

## Round 2 disassembly · pass-002 · incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

[Validation and independent checks](round2/pass.py) against pass-001. Run python3 analysis/round2/pass.py for read-only map checks and regeneration of [bank counts](round2/counts.md). All 524 regions carry structural evidence, 59,679 bytes code and 202,476 data including header. Internal validation passed. State, current and [checkpoint](../maps/pass-002.json) match SHA256 3520e077e1d9259328c0894d59fc8c002dbed69af2ca56ba102a44d1d36a9ed7. [Checkpoint rebuild](pass-002-verification.json) byte-identical including four exact SLO directives in [generated source](../generated/pass-002/game.asm).

- R1-D2 verified Static generic Data [0x3C3E2,0x3C3E4) PRG 30 $C3D2–D3 [*,*,30,31]. Confirmed adjacent packet JSR/RTS and 26 aligned calls at the independent right boundary. Both alternate starts halt, the second consumes the helper entry opcode. No direct address word. [Indexed and split reference review](redirect/r1/windows.txt) found no reader, gate into a trap or specific format. Unlike self-jumping traps these bytes offer neither an explicit entry nor a loop. Retain generic pending a conflicting entry.
- R1-HEIR verified Observed artificial code [0x31713,0x31724) PRG 24 $9703–13 [24,25,30,31]. Independent match of $BC0D immediates and $BC13 call via $CDBF in [20,21,30,31], nine starts, $9714 conversion entry and $BC16 return site against [accepted contexts](redirect/r1/succession-end.json). Four SLO operations at $0F0F mirror $070F. [Event record](redirect/r1/handoff.md) supports the change from $03 to $30 and owner replacement. Natural reach and intent unresolved. Confirmed full palette copy from $96F4 at $95EA, X=31 through zero to $0630. Prefix [0x31704,0x31713) remains HiddenScreenPalette. Commentary should retain the entire 32-color use, name SuccessionPaletteEntry, update caller and conversion comments, and remove superseded uncertainty at both changed regions. Conversion, callers and consumers already classified.
- Reviewed [progression](scenarios.json) and [routes](redirect/r1/handoff.md). Prior siege deferral superseded by castle deployment, January succession and forced conquest through epilogue covered. No distinct boss identified. Reused those artificial trials and natural opening through Suruga without repeating them. Combined 2,854 distinct physical starts across eleven windows, no aggregate losses. Context hits include control flow and instructions. All starts now match aligned code. No further ordinary route with clear bearing on the three gaps.
- Preserve blocked R1-MOVE [0x352A6,0x352A7) PRG 26 $9296 [26,27,30,31], R1-SLOT [0x38265,0x38268) PRG 28 $8255–57 [28,29,30,31], R1-BOX [0x3C51E,0x3C51F) PRG 30 $C50E [*,*,30,31]. Unlike D2 each admits a coherent decode within its bounds. The RTS after JMP lacks a demonstrated stacked exit, skipped slot load loses A and flags to $8483, and NOP could be a spacer or alternate entry. Redirect can assess independent evidence for discarded instructions versus inline data, particularly analogous redundant loads beyond accesses to $6006. R1-SUPPORT remains blocked without an independent selector or contract. See [lead history](leads.json). [Toolkit](toolkit-issues.md) one confirmed NES-001 input documentation mismatch, full buttons arrays work. No new issues or blockers. Current-source review pending.

| PRG 8 KiB | Code | Data | Classified | Unknown | Traced PC |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 1220 | 6972 | 8192 | 0 | 0 |
| 2 | 925 | 7267 | 8192 | 0 | 78 |
| 3 | 7 | 8185 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 8192 | 0 | 0 |
| 5 | 999 | 7193 | 8192 | 0 | 115 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 782 | 7410 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 1875 | 6317 | 8192 | 0 | 0 |
| 10 | 6149 | 2043 | 8192 | 0 | 271 |
| 11 | 485 | 7707 | 8192 | 0 | 7 |
| 12 | 0 | 8192 | 8192 | 0 | 0 |
| 13 | 513 | 7679 | 8192 | 0 | 0 |
| 14 | 749 | 7443 | 8192 | 0 | 0 |
| 15 | 7 | 8185 | 8192 | 0 | 0 |
| 16 | 0 | 8192 | 8192 | 0 | 0 |
| 17 | 144 | 8048 | 8192 | 0 | 0 |
| 18 | 0 | 8192 | 8192 | 0 | 0 |
| 19 | 767 | 7425 | 8192 | 0 | 0 |
| 20 | 0 | 8192 | 8192 | 0 | 0 |
| 21 | 4515 | 3677 | 8192 | 0 | 186 |
| 22 | 0 | 8192 | 8192 | 0 | 0 |
| 23 | 470 | 7722 | 8192 | 0 | 0 |
| 24 | 2565 | 5627 | 8192 | 0 | 459 |
| 25 | 2624 | 5568 | 8192 | 0 | 0 |
| 26 | 8191 | 0 | 8191 | 1 | 416 |
| 27 | 5235 | 2957 | 8192 | 0 | 9 |
| 28 | 7576 | 613 | 8189 | 3 | 113 |
| 29 | 8028 | 164 | 8192 | 0 | 23 |
| 30 | 3742 | 4449 | 8191 | 1 | 850 |
| 31 | 2111 | 6081 | 8192 | 0 | 327 |

## Round 2 · commentary active

Input [pass-002](round2/handoff.md). Retain round 1 review and update R1-D2, R1-HEIR and dependent descriptions.

## Round 2 · redirect active

Input pass-002 and [commentary review](round2/commentary.md). Revisit unresolved structure against independent comparisons.

### Redirect R2 · pass-002

[Review and evidence](redirect/r2/handoff.md) for 3520e077e1d9259328c0894d59fc8c002dbed69af2ca56ba102a44d1d36a9ed7. Expanded redundant-load comparison through the callee and destination. R1-SLOT ready for independent review of three bytes. MOVE and BOX one byte each still ambiguous. No accepted changes, five unknown. [Leads](leads.json). [Toolkit](toolkit-issues.md) one confirmed NES-001, no new findings or blockers.

### Round 2 commentary verification and round 3 disassembly input

[Round 2 commentary](round2/commentary.md) verified byte-identically on pass-002, 527 entries, 1,382 units, no new leads. [Redirect](redirect/r2/handoff.md) reopened R1-SLOT. Round 3 disassembly active on pass-002 for that lead.

## Round 3 disassembly · pass-003 · incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

[Checkpoint](../maps/pass-003.json), [internal state](state.json) and current.json match SHA256 3f52755a292caa3068a1aa93aa47069d2ef813cb5d298f46a7c18b3aa0c1f054. Internal and exported validation passed. [Byte-identical rebuild](pass-003-verification.json) emits LDA at [line 19720](../generated/pass-003/game.asm#L19720). [Independent checks](round3/pass.py) and [bank counts](round3/counts.md) give 59,682 code, 202,476 data including header, all 525 regions annotated. Prior 524 unchanged.

- [R1-SLOT](leads.json) verified Static Code 525 [0x38265,0x38268) PRG 28 $8255–57 [28,29,30,31]. Three conquest tests skip only JMP, this one skips JMP plus three bytes. Three branches select $8258. The 29-byte command loop through retry matches $82DB exactly. All other 30 occurrences of the $6006 word on this 16 KiB page are aligned absolute operands including INC after retry, all twelve other AD 06 60 sequences across the ROM aligned loads. At $81F7 even the intervening store to HighlightSlot is overwritten synchronously by the same panel call. PRG 26 [26,27,30,31] $8BA5 independently loses a RAM load to $8C17. These comparisons resolve the earlier objection about A and flags. [Reference checks](redirect/r1/windows.txt) and [counterexamples](redirect/r2/handoff.md) provide no parallel tag record or internal entry. ASL $60 or RTS leaves an unexplained prefix and loses the local slot relation. Commentary should show LDA ActiveSlot and explain the skip, possible fallthrough into PromptOrder and immediate overwrite. No known entry, execution or dead-code claim. Reopen for a conflicting consumer. Panel, dispatch and retry already classified.
- [Scenarios](scenarios.json) reused. Natural campaign through Suruga, artificial field, castle, succession and conquest through epilogue cover representative systems. Castle trial supersedes early deferral. No distinct boss established. Rechecked 2,854 unique physical starts across eleven prior windows, no aggregate losses. No new route suggests an entry to these skipped bytes. Forcing PC cannot resolve structure.
- [R2 review](redirect/r2/handoff.md) stands for blocked R1-MOVE [0x352A6,0x352A7) PRG 26 $9296 [26,27,30,31] and R1-BOX [0x3C51E,0x3C51F) PRG 30 $C50E [*,*,30,31]. RTS after JMP lacks the independent targets seen in analogues. NOP and spacer both fit the box boundary. Neither has SLOT's operand and setup comparison. Redirect can assess a specific alternative return contract or independent packing evidence if available. R1-SUPPORT has no new handler evidence. [Toolkit](toolkit-issues.md) one confirmed NES-001 documentation mismatch, use full buttons arrays. No suspected bugs, missing features, new findings or blockers. Disk 20G available, scratch 208K. Current-source commentary pending.

| PRG 8 KiB | Code | Data | Classified | Unknown | Traced PC |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 1220 | 6972 | 8192 | 0 | 0 |
| 2 | 925 | 7267 | 8192 | 0 | 78 |
| 3 | 7 | 8185 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 8192 | 0 | 0 |
| 5 | 999 | 7193 | 8192 | 0 | 115 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 782 | 7410 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 1875 | 6317 | 8192 | 0 | 0 |
| 10 | 6149 | 2043 | 8192 | 0 | 271 |
| 11 | 485 | 7707 | 8192 | 0 | 7 |
| 12 | 0 | 8192 | 8192 | 0 | 0 |
| 13 | 513 | 7679 | 8192 | 0 | 0 |
| 14 | 749 | 7443 | 8192 | 0 | 0 |
| 15 | 7 | 8185 | 8192 | 0 | 0 |
| 16 | 0 | 8192 | 8192 | 0 | 0 |
| 17 | 144 | 8048 | 8192 | 0 | 0 |
| 18 | 0 | 8192 | 8192 | 0 | 0 |
| 19 | 767 | 7425 | 8192 | 0 | 0 |
| 20 | 0 | 8192 | 8192 | 0 | 0 |
| 21 | 4515 | 3677 | 8192 | 0 | 186 |
| 22 | 0 | 8192 | 8192 | 0 | 0 |
| 23 | 470 | 7722 | 8192 | 0 | 0 |
| 24 | 2565 | 5627 | 8192 | 0 | 459 |
| 25 | 2624 | 5568 | 8192 | 0 | 0 |
| 26 | 8191 | 0 | 8191 | 1 | 416 |
| 27 | 5235 | 2957 | 8192 | 0 | 9 |
| 28 | 7579 | 613 | 8192 | 0 | 113 |
| 29 | 8028 | 164 | 8192 | 0 | 23 |
| 30 | 3742 | 4449 | 8191 | 1 | 850 |
| 31 | 2111 | 6081 | 8192 | 0 | 327 |

## Round 3 · commentary active

Input [pass-003](round3/handoff.md), R1-SLOT accepted Static.

## Round 3 · commentary complete

[Handoff](round3/commentary.md) covers all 527 entries and 1,383 reviewed units. LoadSlotBeforePrompt and both retry loops updated. Fresh byte-identical verification and reading copy complete. Editorial audit pending. R1-MOVE and R1-BOX remain unknown.

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

## Round 3 · redirect active

Input pass-003, [commentary](round3/commentary.md), two one-byte residuals.

### Redirect r3 · pass-003 incomplete

[Checkpoint 3f52755a… and rejection review](redirect/r3/handoff.md). Merged islands and branch timing comparison, local indirect vector checks. R1-MOVE 0x352A6 and R1-BOX 0x3C51E remain ambiguous. Two bytes unknown, none proposed or accepted, no ready [leads](leads.json). [Toolkit](toolkit-issues.md) one confirmed NES-001, no new findings or blockers.

### Coordinator review of pass-003

I accept the [R3 rejection review](redirect/r3/handoff.md) for the two exact residuals. I checked [instruction windows](redirect/r1/windows.txt), [targets and comparisons](redirect/r2/results.txt), [singleton results](redirect/r3/results.txt), the [comparison method](redirect/r3/check.py) and the movement, route and box paths in [source](../commentary/source/game.asm).

* At 0x352A6 the backward jump and separately called setup bound a plausible RTS. The longer match at $97BC comes from the setup after it. That comparison has an independent path to the return. The direction dispatch supplies four other addresses. The similar JMP/RTS sites show a real idiom, but selecting already mapped instructions favors referenced examples. Neither those examples nor the absence of singleton data elsewhere distinguishes a leftover exit from a stray constant here. Unlike the accepted skipped slot load, the single byte gives no local operand or redundant callee interaction to test.
* At 0x3C51E an EA would preserve the following routine's entry state. The three word matches span unrelated instructions. Neither call enters before $C50F. The existing five-NOP run and the capture routine's wait supply no comparable timing constraint. The page-crossing check weakens one reason to pad, without excluding a spacer. Both alternatives fit. The destructive alternate starts that supported R1-D2 do not apply here.

No live caller was required. A forced jump would merely demonstrate opcode behavior. No supported independent producer, packing rule or revised inference remains. The [checklist](scenarios.json) includes a later siege and succession trial superseding the original deferral, as well as an artificial ending. No ready proposals remain. R1-MOVE, R1-BOX and R1-SUPPORT retain their reopening criteria. R1-D2, R1-HEIR and R1-SLOT are verified. Final editorial acceptance in progress.

## Terminal handoff · round 3 · incomplete classification

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Rounded percentage. [Pass-003](../maps/pass-003.json) SHA-256 3f52755a292caa3068a1aa93aa47069d2ef813cb5d298f46a7c18b3aa0c1f054 matches the internal store, current export and both frozen inputs. Both validators passed. [Rebuild](pass-003-verification.json) byte-identical. [Bank counts](round3/counts.md) total 59,682 code and 202,476 other classified bytes including the header. All 525 regions carry evidence. The independent complement check found only PRG 26 file 0x352A6 ($9296) and PRG 30 file 0x3C51E ($C50E). [Rejection review](redirect/r3/handoff.md) accepted as above. [Lead history](leads.json) has no actionable proposals. Execution evidence covers 2,854 distinct physical instruction starts across natural and artificial trials.

[Final editorial acceptance](round3/commentary.md), [audit](../commentary/audit.json), [verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) checked against current [source](../commentary/source/game.asm). All 527 entries and 1,383 unit slices reviewed. The final rebuild matched the unchanged input SHA-256 372f1efe7a27b511ea71c178dbed8dea1eb760d3c1c140342999aa297f7f7a5f. [Uncertainties](../commentary/uncertainties.md) remain. [Toolkit report](toolkit-issues.md) records one confirmed NES-001 input documentation mismatch. Full buttons arrays work. No blockers.

[Document selection](../archive-options.json) preserves 19 additional Markdown records. Six identical copies of supplied commentary instructions are marked for omission. No archive, deletion or publication performed. Terminal workflow handoff does not establish whole-ROM classification.

## Round 4 · disassembly resumed from pass-003

Coordinator independently checked state and current map against the checkpoint. Exact physical complement [[217766,1],[247070,1]]. User authorizes only these two ambiguous singletons as Manual generic Data, meaning unknown. No new investigation or ready leads.

## Round 4 disassembly · pass-004 · complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The authorized map includes two Manual Data bytes. Under the original evidence-only criterion, structural classification remains incomplete.

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Before edits, pass-003, current export and state matched SHA-256 3f52755a292caa3068a1aa93aa47069d2ef813cb5d298f46a7c18b3aa0c1f054. Independent physical coverage including the header gave exactly [[217766,1],[247070,1]] in offset,length pairs. The user explicitly authorized these two singletons alone as generic Data with unknown meaning. Applied map.annotate with Manual provenance, confidence 0.5 for ambiguity, no labels or execution views. All 525 original records remain unchanged.

* ID 526 R1-MOVE [0x352A6,0x352A7), PRG 26 $9296 [26,27,30,31]. The jump skips a possible RTS before a separately called setup. A constant remains possible.
* ID 527 R1-BOX [0x3C51E,0x3C51F), PRG 30 $C50E [*,*,30,31]. The preceding RTS and calls to $C50F leave both a NOP and a spacer plausible.

[Prior review](redirect/r3/handoff.md) and [lead outcomes](leads.json) stand. R1-MOVE and R1-BOX remain unresolved structurally, R1-SUPPORT remains blocked. No ready leads, new research, gameplay, execution or reachability claims. Prior 2,854 traced instruction starts unchanged. Evidence covers 59,682 Code (59,584 Static and 98 Observed), 202,460 Static Data including header and 16 Static Text. The Manual entries add no evidence. [Bank counts](round4/counts.md) show PRG 26 and 30 each gained one mapped byte. All other banks unchanged.

Internal and export validation passed. [Checkpoint](../maps/pass-004.json), [state](state.json) and [export](../maps/current.json) match SHA-256 12083637ceb870dc8c981a56a52015ff5cd5864b6292a7a0a6be2ba45880731b. [Byte-identical rebuild](pass-004-verification.json) matches unchanged input SHA-256 372f1efe7a27b511ea71c178dbed8dea1eb760d3c1c140342999aa297f7f7a5f. [Toolkit report](toolkit-issues.md) retains NES-001, no new issues or blockers. Commentary and editorial verification for pass-004 remain separate.

## Round 4 terminal redirect · pass-004

[Handoff](redirect/r4/handoff.md) confirms continuous coverage with two user-authorized Manual Data bytes. Evidence alone covers 262,158 bytes. R1-MOVE and R1-BOX remain ambiguous under the [prior review](redirect/r3/handoff.md). No new evidence or ready leads. Editorial audit and byte-identical verification passed.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

## Round 4 coordinator acceptance · terminal under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Disassembly](round4/handoff.md) took pass-003 to [pass-004](../maps/pass-004.json). [Commentary](round4/commentary.md) and [redirect](redirect/r4/handoff.md) both used and retained pass-004. No ready lead IDs consumed or produced. The two additional entries reflect authorization alone. I checked the jump and separate setup entry, the return before capture, [direct targets](redirect/r2/results.txt) and [singleton comparisons](redirect/r3/results.txt). The comparisons do not distinguish RTS from a constant or NOP from spacing here. The prior rejection review stands. Independent structural evidence covers 262,158 bytes. The exact Manual Data exception remains [[217766,1],[247070,1]], meaning unknown.

I verified continuous physical coverage, all 525 prior records unchanged, both map validators, the [checkpoint verification](pass-004-verification.json) and matching frozen commentary inputs. I reran the [strict audit](../commentary/audit.json) and checked the [source verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm) and map evidence for all 527 reviewed entries. All 1,383 units reviewed. No pending editorial work. [Prior commentary](round-3/commentary/) preserved. [Toolkit report](toolkit-issues.md) has one confirmed input documentation mismatch and no blockers.

[Archive options](../archive-options.json) retain the exception and NES profile. Checked the game against the [US cartridge record](https://nescartdb.com/profile/view/179/shingen-the-ruler), [release listing](https://www.mobygames.com/game/8445/shingen-the-ruler/releases/) and [manual](https://www.digitpress.com/library/manuals/nes/Shingen%20the%20Ruler.pdf#page=3). The PRG CRC32 is BE3BF3B3. Checked scripts/archive.py selection rules. All 25 additional final documents selected, nine duplicate instruction files marked for omission by exact content match, none unaccounted for. No archive, cleanup or publication performed.
