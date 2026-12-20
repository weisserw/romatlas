# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Input initialized workspace, no checkpoint or prior leads. Separate worker starts inspect and baseline.

## Round 1 disassembly handoff, pass-001

Baseline and [checkpoint verification](pass-001-verification.json) byte-identical. Internal map.validate passed, state saved, maps/current.json exported and checkpoint maps/pass-001.json generated under generated/pass-001. No input leads. No toolkit issues found in [report](toolkit-issues.md). Editorial review pending.

* [Scenarios](scenarios.json), [replay summaries](replay1.log) and [gameplay](gameplay.md) record independent sample windows. Full startup tracing timed out at 30s. Switched to short samples. Initial replay aggregate pagination interrupted due to a client end check, replaced with bounded independent samples.py slices from saved snapshots. Zero detail capacity discards detail by design, aggregate drops zero. Only retained .ctx files counted. Natural samples support 8057 instruction bytes and union with patched samples supports 11898 bytes, 5663 physical starts. Clean cave frame 370, one operation to boundary before edits. BC43 is after lives setup and pushes room A for the AA4E path via C6B5. Takes X spawn and a fresh stack for the main loop. $17 is flagged room, $18 low 5 bits, E14C wave. BD3E checks $22 then BD5F accepts low $9F and high $98 to invoke bank 2 BE42 win tally. The blank $22 background prevents claiming an ordinary bridge solution. $01 shows bridge. Assess spawn X and flags for richer later encounters.
* [Flow](flow1.json) keyed by decimal physical start stores length, PC, mnemonic, first derivation (hex predecessor or root), sample files. [CFG](cfg.py), [roots](roots.py), [annotations](build1.py) document derivation, not resume scripts. Opcode lengths from toolkit. [Discovery](vectors.json) from EC56 and EBA4, reset slots 0/1/14/15. IRQ zero excluded. Map views resolve instruction storage and leave unrelated switch slots null. Exact observed aliases and bank tuples in .ctx. Mapper writes do not establish subsequent switch targets. Fixed banks stay 14/15 under program R6/R7 usage. ECF4 always carries after subtracting 16 from >=F8, excluding ECF6 as code.
* C6B5/B9/BB stack rewrite consumes bank plus return-minus-one target, restores R7 through C6AD. 86 inline records. C6FA forces bank 8. C6A9 stack dispatch and inline push/RTS sites use 23-column split arrays ECF6/ED0D, ED24/ED3B, ED52/ED69 with ED80 bank. X/Y indexed object field updates, matching helpers and returns corroborate handlers. Zero targets excluded. Additional RTS tables C48E, bank 8 88E9/92C1 lead to consistent property writes and sound state changes. A187/A285 unrolled PPUDATA stores have six-byte stride and computed JMP. C78E saves registers and bank, calls 888F DMC stop, restores and RTI. C61A shift/rotate variant shares neighboring arithmetic layout. F0FF blanks background before screen dispatch.
* Data checks combined direct references, directory triples at physical 3593 selected by bank 13 AC1F, dense repeated map cells and object triples to code boundaries, pitch/command repetition in banks 8 and 13, indexed constants, HUD record links, DMC configuration and planar CHR storage. Scanned gaps for long instruction streams and fixed calls, resolving handlers before data classification. Generic extents include ancillary records, no universal use or exact sublayout assumed. No observed overlap.
* Redirect should test isolated $00 as bounds-trap BRK vs separators, including repeated CMP #$32 / BCC +1 in four copies and zero IRQ vector. Analyze carry at $053C9, $07EFB and $07F88, screen $1CD86 dispatch placeholder separately. Check stack PLA $01EA9, alternate $0B clear $03D37, duplicate JMP $04781, RTS $05844, and LDY $07 before CPY $1ADA9 against adjacent entry conventions. No sampled fetch here, and legal decoding alone is weak. These require distinguishing intentional alternate entries and defensive code from padding. Further repeated gameplay is unlikely to resolve them.
ROM classification: 99.98% (196592 / 196624 bytes classified; 32 bytes unknown).

Incomplete. Code 40596, other classified 155996. All 1243 annotations carry evidence.

Bank | Code | Other | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG 0 | 1643 | 6548 | 8191 | 1
PRG 1 | 2430 | 5757 | 8187 | 5
PRG 2 | 7637 | 542 | 8179 | 13
PRG 3 | 7157 | 1031 | 8188 | 4
PRG 4 | 600 | 7592 | 8192 | 0
PRG 5 | 2900 | 5291 | 8191 | 1
PRG 6 | 783 | 7409 | 8192 | 0
PRG 7 | 397 | 7795 | 8192 | 0
PRG 8 | 3627 | 4565 | 8192 | 0
PRG 9 | 0 | 8192 | 8192 | 0
PRG 10 | 0 | 8192 | 8192 | 0
PRG 11 | 0 | 8192 | 8192 | 0
PRG 12 | 2051 | 6141 | 8192 | 0
PRG 13 | 2578 | 5612 | 8190 | 2
PRG 14 | 7621 | 565 | 8186 | 6
PRG 15 | 1172 | 7020 | 8192 | 0
CHR 0 | 0 | 8192 | 8192 | 0
CHR 1 | 0 | 8192 | 8192 | 0
CHR 2 | 0 | 8192 | 8192 | 0
CHR 3 | 0 | 8192 | 8192 | 0
CHR 4 | 0 | 8192 | 8192 | 0
CHR 5 | 0 | 8192 | 8192 | 0
CHR 6 | 0 | 8192 | 8192 | 0
CHR 7 | 0 | 8192 | 8192 | 0

Unknown physical bytes in hex (individual offsets) 01ea9, 03809, 03d37, 03d38, 03d39, 03d3a, 04780, 04781, 04782, 04783, 0512d, 053c9, 053ca, 053df, 054cb, 05843, 05844, 059cb, 05ad8, 061ff, 071e3, 07efb, 07f88, 0a634, 1ada9, 1adaa, 1c67b, 1cc03, 1cd86, 1cde6, 1ce07, 1d860.

## Round 1 commentary active
Input pass-001, [disassembly handoff](pass1.md). No lead IDs consumed or produced.

## Round 1 commentary complete for pass-001

Full [commentary handoff](commentary1.md) with [redirect observations](../commentary/uncertainties.md). All classified ranges covered and 32 unknown bytes explained across 23 gaps. Fresh [verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No new scenario inputs or lead IDs. Editorial audit pending. No toolkit issues found in [report](toolkit-issues.md).

## Round 1 redirect active
Input pass-001 and [commentary handoff](commentary1.md), no previous lead IDs.

## Round 1 redirect handoff
pass-001 unchanged. [Combined batch](redirect/r1/handoff.md) with ten ready IDs in [leads](leads.json), [32-byte ledger](redirect/r1/ledger.md), [structural evidence](redirect/r1/review.md) and [gameplay shortcuts](scenarios.json). Corrected bank-call premise, sector census and independent history-row check. No new accepted bytes or sampled starts. No toolkit issues found in [report](toolkit-issues.md).

## Round 2 disassembly active
Input pass-001. R1-planes, R1-link, R1-input, R1-mask, R1-chaser, R1-cart, R1-scan, R1-bounds, R1-dispatch and R1-skip from [redirect](redirect/r1/handoff.md).

## Round 2 disassembly handoff, pass-002

[Checkpoint verification](pass-002-verification.json) reports byte-identical assembly under generated/pass-002. [Map](../maps/pass-002.json), maps/current.json and analysis/state.json compare identical after map.validate, save and export. [Pass script](pass2.py) assumes pass-001 as input. Keep [pass 1 flow](flow1.json) historical. Supersede the two ORA decodes at A384 and A4D8 physical. Commentary should transfer its labels by physical identity, replace ApparentPlaneOperand and unresolved gap descriptions, name the new dispatch and linked continuation entries, and refresh the full reading copy. Editorial review remains pending.

All ten leads verified as Static structural inferences. Exact physical offsets, CPU aliases, effective bank slots and original lines are in the [ledger](redirect/r1/ledger.md) and [lead records](leads.json). In addition, bank 5 A374 and A4C8 (file A384 and A4D8) each change three code bytes to data. Bank 3 BFB5 (file 7FC5) changes one data byte to code. No observed bytes displaced. Reuse [scenarios](scenarios.json) through rope climb, win tally and Game Over. Prior 8057 natural and 11898 combined sampled instruction bytes remain separate from classification. Redirect found no additional physical starts. No further inputs or edits to emulator state this pass. Replaying valid inputs cannot discriminate the failure branches. No natural execution asserted for any new region.

Independent checks against the ROM, [source](../commentary/source/game.asm) and [redirect evidence](redirect/r1/review.md) follow. Retry only on contradictory control flow, data references or new source evidence.

* R1-planes. Found 88 JSR starts to C6B5/B7/B9/BB in flow1. Exactly these two records absent from prior inventory. C6B7 stores Y before A, the bank parser destroys Y and consumes three bytes by stacked return adjustment. Both records select 13 and AD98+1. AD99 LDY $07 restores selectors including 01, 80 and 00 for AD9B. CPY dispatch uses A320, A334 and A32A respectively and copies offsets 9 through 0. Caller then loads $08 for palette staging. ORA contradicts the adjusted return.
* R1-link. Linked record below FC pushes shifted successor then BE98 then initializer minus one. Paired returns leave index for BE99 PLA to join BE9A in A, matching consumed-record path. No extra pull of eviction wrapper Y. Terminal skips both pushes. R1-input. BD27–2A between debug exits and BD2B has no known entry. Exact immediate zero and store to PollPads previous byte supplies reset history to same-frame Select and B tests via TickPlayer if pause and restart gates allow. Current input retained. Matching nearby zero-store idiom and specific local input dependency favor detached code over literal data. No shortcut inferred.
* R1-mask. Recomputed all 31 map spans, row deltas and sector dimensions in pass2.py. No relevant tile outside enabled 50-row window including modular negative bases. Four PHP/PLP sequences use saved half selection after doubling, matching 100 cleared bytes. Disabled and negative explicitly target the isolated zero, upper bound falls into it. This independently establishes a one-byte BRK convention. IRQ vector zero, no ordinary return assumed.
* R1-chaser. BNE on unhandled mode enters zero. Separate JMP A8FC duplicates preceding exit and matches release path. R1-cart. Negative sum without carry enters height addition, negative with carry violates small row step and meets BRK. Separate CLC recreates required ADC input. Map pointer overflow is another guard. AcquireSprite fails with carry and negative Y. FF invalidation would be undone by CopyCartPose and Y would misindex sprite storage. Separate RTS preserves invalidation. In ClaimCartSlot only inactive FF skips guard on failure. No fallthrough from BRK claimed for any fallback.
* R1-scan. Both loops compare low then high at index +1 and increment three more on miss. Wrap after 64 misses would impersonate spawn zero. Independent matched path skips exactly the guard. R1-bounds. Attribute area 3C0–3FF violates tile transfer domain. ScaleSigned tests bit zero then four inverted bits, excluding low five zero as confirmed by rounded room sizes. Zero marker lookup fails before exceptional room ten arm while nonzero types enter SaveKind.
* R1-dispatch. Reconstructed all 23 columns. CD76 is an exact exceptional cleanup entry for protected 13–17 between RTS and distinct next initializer. Type four indexes bank 3 and BFB4+1 through unconditionally stacked update dispatch. Although the entire tail is zero, the exceptional dummy type and the independent CD76 convention, distinct normal CLC/RTS ignore entry and exact placement immediately after final RTS support BRK at the first byte only. Remaining 74 bytes retain generic data. No claim that dummy type runs.
* R1-skip. All five preceding branches are guaranteed on these paths. The strongest alternative is unused spacing. Three compare-equal arms preserve carry across different operations (style lookup, DEC and AND), then BCS over an independently entered conflicting arm. In each case the prior BNE targets precisely one byte after that BCS fallthrough. The fourth short CPX immediate/BNE case found at 6D56 uses BCS without such a slot, so this is optional. At 59CB CMP then SBC 2 guarantees carry and a failed branch would replace the computed offset with the alternate spin result. At 1CE07 immediate $21 guarantees BNE. Independent CDD6 checks the same nonzero condition for the same save destination, and the other side here enters retry. Unlike routine-end spacing these five are internal to a decision, exactly on failure before an incompatible arm, with no common alignment or data structure. Together with explicit mask traps and parallel scan failures this supports defensive BRK even for redundant conditions. Lower confidence than direct targets. No claim about assembler intent, actual failed predicates or execution.

No toolkit issues found in [report](toolkit-issues.md).

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Structural coverage complete. Code 40623, other classified 156001. All 1274 annotations carry evidence.

Bank | Code | Other | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG 0 | 1644 | 6548 | 8192 | 0
PRG 1 | 2435 | 5757 | 8192 | 0
PRG 2 | 7650 | 542 | 8192 | 0
PRG 3 | 7162 | 1030 | 8192 | 0
PRG 4 | 600 | 7592 | 8192 | 0
PRG 5 | 2895 | 5297 | 8192 | 0
PRG 6 | 783 | 7409 | 8192 | 0
PRG 7 | 397 | 7795 | 8192 | 0
PRG 8 | 3627 | 4565 | 8192 | 0
PRG 9 | 0 | 8192 | 8192 | 0
PRG 10 | 0 | 8192 | 8192 | 0
PRG 11 | 0 | 8192 | 8192 | 0
PRG 12 | 2051 | 6141 | 8192 | 0
PRG 13 | 2580 | 5612 | 8192 | 0
PRG 14 | 7627 | 565 | 8192 | 0
PRG 15 | 1172 | 7020 | 8192 | 0
CHR 0 | 0 | 8192 | 8192 | 0
CHR 1 | 0 | 8192 | 8192 | 0
CHR 2 | 0 | 8192 | 8192 | 0
CHR 3 | 0 | 8192 | 8192 | 0
CHR 4 | 0 | 8192 | 8192 | 0
CHR 5 | 0 | 8192 | 8192 | 0
CHR 6 | 0 | 8192 | 8192 | 0
CHR 7 | 0 | 8192 | 8192 | 0

## Round 2 commentary active
Input [pass-002](pass2.md) after acceptance of ten R1 leads. Transfer pass-001 review credit by physical interval.

## Round 2 commentary complete

[Handoff](commentary2.md) for pass-002. All source reviewed and verified byte-identical. Reading copy refreshed. No new structural questions. Redirect next, editorial acceptance pending.

## Round 2 redirect active
Input pass-002, [current commentary](commentary2.md). All ten R1 leads verified.

## Round 2 redirect complete

[Handoff](redirect/r2/handoff.md) and [per-bank counts](counts2.md) for pass-002. Verified 196624/196624 physical bytes, 40623 code and 156001 other, 1274 regions. No gaps, new proposals, changed classifications or ready leads. Rechecked current symbolic actor argument sources and guard destinations. Static uncertainty retained. Reused linked encounter, rope, tally and restart evidence. No new runtime edits. No toolkit issues found in [report](toolkit-issues.md). Editorial audit and verification next.

## Final editorial acceptance active
Input pass-002, [closed redirect](redirect/r2/handoff.md), no outstanding leads.

## Final editorial acceptance complete

Pass-002 [findings](../commentary/editorial-audit.md) and [audit](../commentary/audit.json). All 1,274 regions and 1,784 units reviewed. Rebuild byte-identical and reading copy refreshed. No deferred ranges, new leads or map edits.

## Terminal handoff — whole ROM classified

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Round 2 ends on [pass-002](pass2.md), [per-bank counts](counts2.md) and [redirect review](redirect/r2/handoff.md). All ten R1 leads verified, none ready. 40,623 code bytes include 11,898 sampled across [natural and artificial runs](scenarios.json), 8,057 in natural samples. No ordinary clear inferred. [Static caveats](../commentary/uncertainties.md) include the five guaranteed skips and dummy update entry.

Coordinator verified the physical partition, evidence, effective code views, store and portable map validation, matching frozen state and checkpoint, and exact input comparisons for both rebuilds. [Editorial audit](../commentary/audit.json) passed. [Source](../commentary/source/game.asm) matches verification hash and [reading copy](../commentary/reading-after.asm). Review locations and unit coverage checked for all code. The remaining 643 bytes outside named units are reviewed generic zero spans. No toolkit issues found in [report](toolkit-issues.md).

[Archive options](../archive-options.json) retain 14 additional Markdown records and omit only the superseded instructions from the frozen first round. All 17 extra paths accounted for. [Game profile evidence](gameplay.md) checked. No archive or publication performed.
