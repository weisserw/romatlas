# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

### Pass 001 — incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Of 262156 classified bytes, 40136 are code and 222020 data including the header, text and CHR images. 534 regions have evidence. This is structural coverage only. Contextual aggregates identify 12887 distinct instruction bytes across 5990 instruction starts, including 9032 bytes in unedited scenarios. No trace aggregate overflow. Capacity zero intentionally discarded details. A 200-frame continuous trace hit a 60 s timeout, discarded before the bounded route windows. No incoming leads.

| 8 KiB PRG | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 3622 | 4570 | 8192 | 0 |
| 1 | 6993 | 1198 | 8191 | 1 |
| 2 | 5901 | 2291 | 8192 | 0 |
| 3 | 4629 | 3563 | 8192 | 0 |
| 4 | 2034 | 6158 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 488 | 7704 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 4573 | 3619 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 690 | 7502 | 8192 | 0 |
| 14 | 6915 | 1274 | 8189 | 3 |
| 15 | 4291 | 3901 | 8192 | 0 |

Each CHR bank 0–15 has 8192 data bytes and zero unknown. Header 16 data bytes. The only unknowns are file $03DE2 (bank 1 $BDD2) and $1C208–$1C20A (bank 14 $C1F8–$C1FA).

[Baseline](baseline-verification.json) and [pass-001 checkpoint](pass-001-verification.json) both rebuilt byte-identically. Internal validation succeeded. [Exact map](../maps/pass-001.json) SHA-256 944330b90a7967ac83b52e2767df545a500a821fbd3d4d70ccc356aabdd33dfe. [Source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) has one confirmed documentation/input mismatch NES-001, worked around with button lists. No blockers.

#### Evidence and open questions

- Static discovery checked the three vectors in reset context 0,1,14,15. analysis.discover_context with 500 instructions, use_observed false produced 126 candidates without exhaustion or diagnostics. Only reset has that demonstrated initial context. Fixed upper slots 14/15 remain the physical identities for the interrupt routines. The $FFCC sequence calls $E37B/$E381 then jumps to $8000 in pair 2/3. Mapper select $E372 drives PRG slots 6 and 7. $DBBB explicitly swaps in 0/1 for actor calls then restores the previous pair. Fixed code views deliberately leave other slots unspecified. See [flow ledger](d1/flow.tsv) for each accepted instruction, one root/predecessor and trace filenames. Bank numbers in its second column are decimal, CPU addresses hex. Full effective banks remain in each contextual root in the corresponding JSON. [Static helper](d1/scan.py) records additional seeds, derives lengths from toolkit addressing modes, rejects unofficial and BRK hypotheses, and follows direct control flow in a known pair. It is an investigation aid. The inspected annotations in the checkpoint are authoritative.
- JSR $D3C0 consumes a selector via stacked return manipulation. $D41E/$D437 are the low/high arrays, $D450 selects the pair via packed nibbles. Selectors 13 and 15 decimal were excluded from seeding because targets fall in display data or zero. $C9AE and $C9E4 have five and six inline parameter bytes. $CA46 pops the stream address and resumes after $83 via $CA52. Checked tag skips against $CB4D, $CB14 RTS dispatch and the coherent next routine. Do not blindly walk through these calls. Sprite $9256 and sound $8133 use different conventions. The latter indexes biased split arrays with high-bit tags, pushes high then low and uses RTS, also repeated across the other five channels. Object handlers share X-slot fields in $04xx/$05xx, signed position arithmetic and event calls into the fixed banks. Dispatch and return contracts were checked in addition to decodability. The fallthrough to $8804 in bank 4 would be BRK after the clipping loop, rejected as code because the zero and $FF sentinel bytes start a repeated sprite record directory.
- Several instructions consume a second path's bytes as operands to skip it. See flow.tsv rows marked alternate, e.g. $C06B CMP abs,X over LDA $93. Primary decode alone is represented in the nonoverlapping map. Trace membership in the ledger is instruction-level. Mixed blocks marked Static contain both observed and inferred instructions. The ledger and map agree on every instruction byte. Table or screen evidence covers structural role, not the natural selection of every index.
- PRG 0, 4–7, 8–9 and 10–13 contained large regular tile sequences, attribute-like masks, repeating coordinate and command payloads. Checked fixed and indexed references, boundary bytes, repeated layouts and overlapping code before assigning data. Sprite, audio and screen stream interiors can be refined later. PRG 1 $A185–88 was accepted as a non-code fragment after the previous carry return, with no matching reference. It cannot form a coherent instruction path before the dispatch-confirmed $A189 entry. Distinguish this from the return-only case below.
- $03DE2 RTS in 0/1 at $BDD2 lies after JMP $DF17 and immediately before $BDD3, which has its own dispatch contract. No accepted branch into it or contiguous LE target found. A standalone no-op callback versus leftover byte remains ambiguous. Redirect should check biased, split, stack-return or script references with the correct bank, and compare adjacent object family dispatch shapes.
- $1C208–$1C20A in slot 14 contains three EA bytes between JMP $C1DD and vector-selected $C1FB. Uniform padding is plausible. The same three bytes form coherent delay instructions immediately before a timing-sensitive IRQ path, and no alignment boundary is apparent. No matched direct target found. Check interrupt timing stubs, alternate entries, and repeated vector placement patterns to distinguish these. These two questions are a nonterminal handoff.
- Progression and replay are recorded in [scenarios](scenarios.json) and [gameplay](gameplay.md). Reversed stage indices, the initial wrong story pointer, and $06F9 edits after the briefing comparison were superseded. The corrected pairings and earlier snapshot changed the premise. No ordinary route or selector is asserted by the artificial cases.

### Pass 002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification complete. Internal regions sorted without gaps or overlaps, 536/536 with evidence, 40137 code and 222023 data. All 534 previous records unchanged. Each of CHR 0–15 contains 8192 data bytes and zero unknown, plus the separate 16-byte classified header.

| PRG bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 3622 | 4570 | 8192 | 0 |
| 1 | 6994 | 1198 | 8192 | 0 |
| 2 | 5901 | 2291 | 8192 | 0 |
| 3 | 4629 | 3563 | 8192 | 0 |
| 4 | 2034 | 6158 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 488 | 7704 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 4573 | 3619 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 690 | 7502 | 8192 | 0 |
| 14 | 6915 | 1277 | 8192 | 0 |
| 15 | 4291 | 3901 | 8192 | 0 |

Verified both [leads](leads.json) as Static after [independent checks](d2/check.py) and [results](d2/results) against [redirect evidence](redirect/r1-contracts/review.md). R1-actor-return adds one detached RTS at $03DE2. R1-irq-gap adds generic data at $1C208–$1C20A. See [investigation](investigation.md#pass-002). No further structural gaps or connected paths pending. Neither lead establishes execution. Reused [broad gameplay](scenarios.json) through the artificially reached ending and title. Unique instruction bytes across pass-001 and the three redirect windows total 13156, including 9032 from unedited scenarios. No extra runtime edits or replay.

[RPC changes](d2/apply.py) loaded pass-001 state, annotated, validated, saved and exported. [Checkpoint](../maps/pass-002.json) SHA-256 94f5949ff3af40fa3657dc2c5ccedf7fadbec5afeb54cacb423caf15c4204c0d. [Generated source](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json). [Toolkit report](toolkit-issues.md) retains one confirmed nonblocking input bug NES-001, worked around by full button lists. No new findings. Handoff to full current-source commentary and final editorial audit. Preserve uncertainty about actor entry, IRQ gap purpose and natural victory.

#### Independent structural decisions

- R1-actor-return, region 535, PRG [0,1,14,15], $BDD2. Direct flow still fails. In the round 1 source, UpdateIntervalItem can branch back to EndSetStepPose, return at $BDCC or retire through $DF17. The next dispatch entry at $BDD3 bounds the isolated byte. The $B295 analogue also has an immediate result followed by the same retirement jump, then a one-byte exit just before a dispatched state. Its BCC establishes the exit role there only. Among primary kind entries this particular terminal plus one-byte spacing is unique, so no universal trailer or mandatory return is inferred. The broader 15 JMP/RTS comparisons establish local exit placement. Both other singleton inserts between code blocks in this pair are consumed inline by a particular JSR, absent here. The dispatch JSR leaves exactly a return word over the bank saves, X must survive for NextActor, and an immediate RTS honors both requirements. The template and boundary convention favor a detached code exit over an incidental data singleton despite no demonstrated caller. No inference from the null slot. Reopen on conflicting access or actual entry evidence.
- R1-irq-gap, region 536, PRG [variable,variable,14,15], $C1F8–FA. A jump to $C1DD seals the NMI tail, which restores registers from RAM and returns at $C1EA. The hardware vector enters at $C1FB. Five save instructions end exactly before $C200. Even extending the biased split loads to every nonzero byte index, including hypothetical out-of-bounds reads, yields no suffix target. In contrast selectors 15 and 16 enter $C36C and $C3B9 and execute delay runs with four saved bytes already above the interrupt frame. Falling through any disputed NOP suffix into a fresh IRQ save would leave those four bytes for RTI after the new frame is unwound at $C24C. A normal JSR lacks saved status. This distinguishes the uniform remainder from the established delays without assuming a timing or linker rule. Revisit on evidence of a separate compatible interrupt entry. Patching PC into either gap imposes the disputed role and adds no discriminating evidence.
