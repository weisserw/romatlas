# Round013 primary rejection review

Current checkpoint round-013-disassembly; commentary current and complete. Actual39778Code/91077Data/233Unknown in97 physical intervals. Proposed0, accepted0. Exact entries, neighbors, bytes, effective contexts and dispositions: [unknown-ledger.json](unknown-ledger.json). Primary fresh configured-binary decodes: [primary.json](primary.json), [follow-primary.json](follow-primary.json). Current19529 accepted instruction starts/reference audit: [target-contracts.json](target-contracts.json), [current-code-index.json](current-code-index.json). No accepted direct control reference enters current Unknown; absence is a conflict check, not positive Data evidence.

This review distinguishes role from reachability. It requires neither natural callers, an original generator, a complete selector domain nor an ordinary return for all code. Sound prior primary constraints are reused below; no unchanged gameplay experiment was repeated.

## Connected13A43: one-byte return

Claim: physical13A43/CPU BA33/banks8,9,14,15 is an independent RTS. Fresh primary at13A40 shows JMP BD36 followed by60 RTS then the already classified stored-pointer block13A44. Current source identifies BD36 as StoreSoundAndRouteService; the R12 joint initializer witness tail-jumps through it and its palette tail returns to139B7, not13A43. Thus the new initializer contract establishes no implicit fallthrough or return into13A43. The reader's first cell is BA34 and its six-word extent excludes BA33 independently.

Combined constraints are an exact RTS byte, preceding supported tail transfer, independent pointer-data boundary and actual nested-return relationship. Strongest competitor is an orphan return instruction; a scalar/unused native byte is equally consistent with these observations. No independent selecting instruction, matching bounded routine or finite repeated noncode representation discriminates the one-byte role. Retain Unknown. This is not a natural-caller requirement: the actual newly accepted static contract was checked and bypasses this byte.

## Independent1869B and narrower suffix1869E

Claim: physical1869B..186A4 (nine bytes of the ten-byte unknown interval1869A..186A4) is STA03DA/LDA20/CMP7/BCC8699, followed by independently accepted LDA18/STA03DA/RTS. Fresh primary1869A demonstrates concrete competing alignment ORA(8D,X)/NOP/SLO(A5,X)/JSR07C9, joining the same final branch; R12 primary1869B supplies the intended alignment. Fresh1ADB3 reads the same zero-page20 and conditionally clears03DA, but uses CMP3/BCS and a distinct completion.

Together the shared input/latch pairing, bounded comparison and accepted return/body make the code interpretation credible. The alternative is a mixed byte seam whose trailing bytes happen to join the latch setter. The input/latch pairing does not select1869B, and narrowing to1869E removes the initial STA but still has no independently established entry/boundary or exact semantic twin. The leading misalignment disproves only an entry at1869A; it does not veto1869B. Neither alignment is independently selected by the new actor-pointer evidence. Retain10Unknown without claiming that lack of natural selection proves anything.

## Independent19D4B: conditional queue suffix

Claim:19D4B..19D4D (two bytes) is BEQ9D53, skipping to the accepted queue RTS; otherwise it joins QueueOpponentHealth. R12 primary19D4B establishes the branch. Fresh19D4A shows BPL9D2C then ASL(AC,X)/KIL at19D4E, so the old whole-gap ordinary-flow claim fails at that alignment only. Known player/opponent queue bodies and branch endpoint independently make the shifted BEQ plausible.

Strongest competitor is a three-byte mixed seam10/F0/16 before the known queue body; byteF0 may be a branch displacement rather than a branch opcode. No accepted incoming condition/entry or exact operation twin selects the shifted branch, and the preceding accepted JMP queues opponent health directly. The KIL does not reject the alternate entry; the missing discriminating alignment does. Retain3Unknown.

## Localized13D07/13D13/13D25, excluding accepted neighbors

Claims tested separately:13D07 two calls;13D13 DEC00/BNE/transfer suffix and DEY/JMP suffix;13D25 arithmetic/transfer and13D32 queue commit/call/return. Fresh primary and follow-primary show:

-13D07 calls B228, physical13238, which calls RAM028E/0271 and reaches KIL13240. The following C3FE entry, physical1C40E, is BPL/RTS. The first failure does not reject the independently accepted vblank loop13D0D..13D13, which remains Code. No source-upload identity/contract for those RAM calls emerges from the accepted initializer.
-13D13 decrements00; its nonzero branch goes13D1A DEY/JMPB154, while zero jumpsB158/physical13168, an operand BVC/NOP interpretation before accepted queue stores. B154/physical13164 is a supported packet store, but its following header/cursor commit does not use the modifiedY. A dead DEY is permitted code; it simply supplies no independent operation relationship. Target-contracts finds no accepted direct transfer to B154 orB158. Thus a supported target alone does not discriminate this particular unselected fragment from mixed bytes. No ordinary universal return is required.
-13D25 SBC3/BPL enters13D2C STA00/JMPB1C2; physical131D2 is KIL. The other JMPBD25 enters13D35 JSRB121; physical13131 is also KIL.13D32 STX0162/JSRB121/RTS has the same call failure. These counterexamples reject ordinary queue-update return only; they do not prove Data or exclude intentional stop code. A queue-store appearance plus a known KIL destination provides no independent trap contract. The bounded mixed fragment has no repeated noncode representation either.

Accepted queue-tail helper13D1E..13D25 and sevenFF13D39..13D40 remain separated. Retain the exact6+11+20Unknown bytes, without extending one failure over those classified neighbors.

## DB10 inline dispatcher stack relationship

Claim:DB10..DB13 is a JMP C48B trampoline. Fresh primary at physical1C49B (CPU C48B, not physical1C48B) proves ASL/TAY/PLA0B/PLA0C, then indexed reads at return+2*A+1/+2 and JMP(0D). Current accepted index has38 direct calls toC48B, all JSR, and no exact accepted JMP twin. Their independently bounded inline words are tied to their own return sites. A valid ordinary return alone is insufficient for this consumer: it treats it as an inline-table origin.

Strongest competitor is an unreferenced but genuine tail-dispatch wrapper whose caller deliberately supplies such a table. That is possible and not disproved. However choosing an arbitrary known inline table address on stack would manufacture precisely the missing relationship; the residual wrapper has no independent return-site/table alignment or semantic twin. Target semantics plus the adjacent sound trampoline do not establish that relationship. This is a claim-specific stack dependency, not a universal caller requirement. Retain3Unknown; no useful new bounded test follows without independently selecting a return/table origin.

## Header2B and BC40: reconsider non-returning code

19C17..19C1D is LDA2B/JSRDD8A/RTS. Fresh primary shows the call; current source's StorePermittedActorState CMP26/BCS enters NOP/NOP/BCS self-loop for2B, so this does not reach a header reader. Ordinary return failure alone is not a veto: intentional invalid-state trap code remains a competitor. Target-contracts checks56 accepted DD8A calls; immediate predecessor selectors, including the maximal25 witness, do not provide an accepted invalid-selector trap twin. The generic call shape does not establish why2B is selected here. New header7 facts apply only to permitted selector7, not2B. Retain6Unknown for lack of positive structural discrimination, not for lack of universal return.

13C50..13C60 calls soundC5A2 then9076. Fresh actual9076/physical11086 reaches BRK; reset vectorC118 means no ordinary returned-result path to STA00/LDA13/STA01/JMP8A03. An intentional sound/reset path could be code, so the BRK result only falsifies the ordinary-result inference. The separate shifted DCP04A9 interpretation likewise lacks an independently supported mutation consumer; accepted neighboring comparison Data does not establish it. No full semantic twin/bracket independently identifies these16bytes as code or noncode. Retain separately from known palette helper and threshold data.

## Scratch prefixes versus the accepted DDCA copy

DDBD5 is SEC/SBC2/STA02;D5F7nine reads actor/Y, masksF0, subtracts30 and stores02. Fresh primary/follow-primary show resolver setup overwrites02/03, and the frame selector overwrites02 before any surviving argument use. This rules out surviving scratch arguments only. Independent DDCA's exact full11-byte copy twin and BEQ skip bracket were valid evidence despite overwrite, and remain accepted. Neither excluded prefix has that full semantic twin or independent branch bracket; their dead arithmetic could still be code. The next known body supplies no tested field, observable arithmetic result or selected entry separating it from coincidental native bytes. Retain5+9Unknown. Do not use overwrite as a blanket code rejection.

## Generic data alternatives and concrete native competition

Fresh primary/follow-primary and current map/source boundary inspection test E745+10,1E894+5,1A515+4EA,1E663+5EA,1FFEB+5,20000+5 separately. The audio prefix is mixedFF3FEC3FD5BFBDBFE930 before already classified three zeros; no uniform suffix is being withheld. Previous R10 format-primary's unrelated pointer values do not prove a table, but do not disprove generic Data either. Native ISC/RLA/CMP/BMI also forms an unselected mixed fragment. Neither independently bounded waveform/record consumption nor a newly repeated finite representation discriminates the prefix.

The1E894 fragment86/7D/EA/80/8C can be STX7D/NOP/NOP8C before known LDA C0; it is not a repeated noncode run. The4EA/5EA runs are uniform but differ from accepted zero/FF data in admitting ordinary harmless NOP fallthrough into independently established adjacent code. Preceding RTS/tailJMP prevents known fallthrough, not an independent entry. Thus uniformity, exact bounds and no current conflicts do not discriminate padding Data from a genuine NOP entry sequence here. No schema or fill ownership is demanded.

Footer1FFEB=A6AAAD5AAA decodes LDXAA/LDAAA5A, ending exactly at the16-byte ASCII title.20000=9075000038 decodes BCC0067/BRK/BRK/SEC before independently read comparison cells20005 and vectors. The title and stage loop independently establish bounds but do not consume these two fragments. ThreeAA bytes do not make the first a uniform/repeated object; the second's internal two zeros have no separate boundary from the enclosing mixed sequence. Strongest competitor to metadata is bounded unused native fragments; the native route is not claimed executable through the ASCII title or beyondFFFF. Both fit the local bytes. Retain both5-byte fragments without requiring an original schema/generator.

## Stopping assessment

The connected accepted initializer/reader/palette paths and independent localized alternatives above expose no supported proposal or materially improved actionable test. Exact isolatedRTS/EA/scalar dispositions elsewhere are reused from the linked R8/R9/R10 primary ledger; no new pattern, consumer or encoded origin changes them. Current commentary's explicit uncertainties and generic scopes were inspected rather than treated as a proof of no leads.

Broad gameplay evidence remains active journey stages7/13 and both terminal narratives; failed stage3/17 player initialization84frames is preserved. The new local actor witness does not initialize the journey player or reveal a new stage transition contract. Repeating the same initializer or sweeping arbitrary RAM would not discriminate a new hypothesis. No new gameplay experiment is justified by this review.

Terminal incomplete is recommended subject to coordinator inspection of these primary artifacts. This is not ROM completion or a toolkit blocker. No useful revised inference remains identified; new evidence could reopen a localized claim later. Final editorial acceptance remains pending. No map/state/source/ROM/runtime/toolkit edits, archive/publication/deletion/cleanup.
