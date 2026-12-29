# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 • pass-001 • disassembly incomplete

No incoming lead IDs. Verified the following original avenues. [State](state.json), [map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [verification](pass-001-verification.json) and [routes](scenarios.json). File offsets include the header. CPU addresses below use MMC3 slots [variable,variable,14,15] and file = CPU + $10010 for $C000 and up.

* Vector roots FD58/FB03/FCAE produce 138 consistent static candidates (1024 instruction budget, no diagnostic or budget stop). Initial context [0,1,14,15]. All identified $8000 writes are selectors 0–7 or restore the shadow $00. FC23/FC32 only replace the lower CPU slots, and NMI temporarily selects audio banks. Traced contexts agree. Static views keep lower windows unknown. [Inference](pass1/infer.py) uses the toolkit opcode matrix, closes direct branches, calls and fallthrough in this fixed pair and checks instruction overlaps. [Additional roots](pass1/addseeds.py) use dispatch contracts below. [Annotations](pass1/classify.py) include inline barriers, data explanations and effective fetch views. The scripts document the original empty-map run. Do not rerun into current state.
* 118 inline payloads. C49A/C4BE/C5F0/C629 use the stacked return to install object fields and advance by 2 or 6. D771, E9B8 and E9F3 read two-byte operands. E6AB reads four bytes then transfers a nametable and palette. E8C2 and EA45 select pointer or terminated text via their flags. Ordinary linear decode would misclassify these bytes.
* FB5A seeds a JMP opcode in RAM $03E7. C6B3 maps 6/7, selects a script via object +$0B and dispatches commands using C85D handler words and steps. Bank 6 $8C0B..91DC inclusive parses to a final loop, every $10 jump lands on a command. $18 calls through C8EA, $24 stores +$12 for C4E2, actor render +$14 dispatches via C515. Script-installed routines consistently use $31 indirect object fields, frame counters, script replacements and RTS or a documented stack unwind. C7B4 types 1–4 feed split collision handlers. D8CA uses terrain codes 0–15 from E698 bank 6. E1F8 chooses complementary nibble helpers, E741/E80A choose status and pause text, CE0E chooses rank scenes. F4FC scans command triples to zero, F705 dispatches effect commands to handlers that consume stream bytes and rejoin the channel loop. F6FD allows $12, but the apparent nineteenth word overlaps the F739 body. No table extension assumed.
* DB12 loads Y=7. BIT at DB14 absorbs the bytes of a second entry LDY #4 at DB15. Multiple direct transfers select each axis, then DB17 adds to a 16-bit coordinate. Map uses linear BIT for rebuild. Commentary should explain the alternate entry. EF1A/EF41 have a paired status contract, C5AF signed position updates, ECE1 zero-extends the divisor, C000 bank-base jump matches reset, unused-in-traces MMC3 helpers have parallel register contracts. These are structural judgments, no natural caller assumed.
* Switched pairs were inspected for regular runs, tile/attribute and sprite records, text terminators, audio tuple repetition and code conflicts. DDB6/DF89 connect map spans to stages, E6AB links ten screen records with $413 stride and E698 links their gameplay counterparts to tile response data. Audio bank $0A in FB95 and ED62/NMI reads support 10/11. [Map construction](pass1/classify.py) gives bounds and confidence scope. Grouping is physical, including possible extras in a bank. Zero tails use generic data. CHR grouped by file geometry and pattern selection. No ordinary direct control flow or recorded PRG execution contradicts these data ranges.
* Accepted observations use analysis.contexts ROM entries only, one natural-preferred matching context per start in map, all contexts in the route JSON files. Instruction trace capacity 0 discards detail by design. All saved summaries have zero aggregate drops. Early 10-second exploratory startup timeout discarded and replayed from fresh start with 120-second step timeout. No patched PC or ROM writes. The route visits eight stages and a trophy, including an independently tested score/tip transition. Artificial results do not demonstrate natural completion. Later representative stage probes largely repeat known fixed code. No useful route to remaining gaps identified.
* Redirect questions in priority order. File $1FCD8..1FCE1 ($FCC8..FCD1) TAY, PLA/TAX, PLA, IRQ disable and JMP $1000 follows unconditional skip at FCC5. Test a specific partial restore contract against the real interrupt saving convention, $1000 RAM mirror and other epilogues. File $1C33D ($C32D) isolated INY immediately before the Y skip ladder. Check whether a four-byte skip entry is supported by the sprite record loop, given C2F9/C307/C30E enter later and C32C returns. File $1D8E9 ($D8D9) isolated RTS between trampoline and split handler columns. D8DA/D8EA select D8FA, not D8D9. Test for alternate indexing or shared return contracts. None resolved by opcode alone. These are open questions, not a terminal rejection review.

[Toolkit report](toolkit-issues.md) • no toolkit issues found. Pass-001 verified byte-identical. Commentary and redirect pending.
ROM classification: 100.00% (262148 / 262160 bytes classified; 12 bytes unknown).

13542 code and 248606 non-code bytes. 701 evidence-bearing regions, 103 labels, 7886 observed instruction bytes.

| Storage | Code | Non-code | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 6777 | 1413 | 2 |
| PRG 15 | 6765 | 1417 | 10 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

Accepted physical instruction starts in traced windows: 3708 . Natural subset 2980 .

## Redirect 1 • pass-001

[Exact complement, structural proposals and rejection review](redirect/r1-fixed/review.md). R1-skip and R1-irq ready for independent disassembly, 11 bytes total. R1-return rejected as insufficiently supported. No classification or reachability changes.

## Round 2 • pass-002 • disassembly incomplete

[Independent checks and map update](pass2/apply.py) loaded pass-001, checked physical bytes against the [redirect comparisons](redirect/r1-fixed/comparison.txt) and source, and preserved all 701 prior regions. Effective MMC3 slots [variable, variable, 14, 15]. [Leads](leads.json) R1-skip and R1-irq verified as static code only.

* Bank 14 file $1C33D, CPU $C32D. Actor reads at $C2ED/$C2FB/$C310/$C316 advance Y four times. Clipping after one or two reads enters at $C32E or $C32F. The extra INY after RTS completes a full skip from dx, clears carry before the next dx add and consumes one count without allocating OAM. The scene budget branch at $C382 independently enters the same four advances and count update at $C3B8. Actor budget exhaustion instead exits, so no actual entry is claimed.
* Bank 15 file $1FCD8..$1FCE1 inclusive, CPU $FCC8..$FCD1. Both $FD53 and $FED6 restore Y from A followed by stacked X and A. The same suffix here, local $E000 acknowledge as at $FCD2 and terminal jump fill exactly the interval skipped by $FCC5. This requires saved Y already pulled. The actual IRQ jump bypasses it with all saves stacked. No executable destination inferred at $1000 (mirror of $0000).
* Sole unknown is bank 14 file $1D8E9, CPU $D8D9. [R1-return rejection](redirect/r1-fixed/review.md#r1-return) stands. $D8D6 jumps via $03E7, and the empty case is $D8FA beyond both columns. Analogous dispatches $CE20 and $E74D directly abut tables. A redundant RTS and a spacer remain indistinguishable. Reopen only with new evidence or a supported alternate inference. [Existing scenarios](scenarios.json) cover all courses and trophy including artificial shortcuts. No new runs or reachability changes. Stage variation would still use the same two columns. Accepted starts 3708 including 2980 natural.
* map.validate passed. [State](state.json) exported to [current](../maps/current.json), identical to [pass-002](../maps/pass-002.json) SHA-256 781971d3cdfb864913613ff8a4503e8b96d57ab1f1d07790840b41a32f22b56e. [Rebuild](pass-002-verification.json) byte-identical. Commentary should refresh [assembly](../generated/pass-002/game.asm) lines 563 and 9178, preserve uncertainty at line 4080 and review the full current source. Previous commentary untouched. [Toolkit report](toolkit-issues.md) • no toolkit issues found.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

13553 code and 248606 non-code bytes. 703 evidence-bearing regions, 105 labels, 7886 observed instruction bytes.

| Storage | Code | Non-code | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 6778 | 1413 | 1 |
| PRG 15 | 6775 | 1417 | 0 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

## Redirect 2 • pass-002 • commentary b1c8cdad

[Complement and terminal rejection review](redirect/r2-return/review.md) • [leads](leads.json). Overlapping $D8D8 check and split dispatch comparison leave only file $1D8E9, bank 14 CPU $D8D9, ambiguous between spare RTS and spacer. No new classification, execution, ready leads or productive next test. Incomplete pending coordinator review. [Toolkit report](toolkit-issues.md) • no toolkit issues found.

## Round 3 • pass-003 • disassembly complete under the user exception

[Precheck and annotation](pass3/apply.py) verified the exact physical complement of pass-002 as `[[121065,1]]` (decimal offset and length, header included). The user explicitly authorized generic Data for this byte alone despite the unresolved [R1-return review](redirect/r2-return/review.md). File $1D8E9, PRG 14 CPU $D8D9, value $60, could be a spare RTS or spacer. Region 704 records Manual provenance with zero confidence and unknown meaning. No execution, reachability or spacer function established. The earlier rejection stands. No new research or gameplay, no ready leads.

All 703 prior regions match pass-002. The complement is now empty. Internal map validation and exported map validation passed. [Checkpoint pass-003](pass-003-verification.json) rebuilt byte-identically. [Bank counts](pass3/counts.md) include the exception. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

13,553 code and 248,607 non-code bytes including one user-authorized Manual Data byte. Observed instruction coverage remains 7,886 bytes.

| Storage | Code | Non-code | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 6778 | 1414 | 0 |
| PRG 15 | 6775 | 1417 | 0 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |
