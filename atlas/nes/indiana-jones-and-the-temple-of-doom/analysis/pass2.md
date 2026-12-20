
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
