# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.
## Round 1 disassembly handoff — incomplete

ROM classification: 100.00% (524295 / 524304 bytes classified; 9 bytes unknown).

The percentage rounds up. The internal nonoverlapping store has 1,936 regions. Code is 91,354 bytes (13,962 observed and 77,392 static). Other classified bytes are 170,272 Data, 525 Text and 262,144 Image. Physical counts by decimal 8 KiB bank follow. Each grouped count applies separately to every bank listed.

| Physical unit | Classified | Unknown |
|---|---:|---:|
| iNES header | 16 | 0 |
| PRG 0–9, 12–23, 25, 27–31 | 8192 | 0 |
| PRG 10 | 8186 | 6 |
| PRG 11, 24, 26 | 8191 | 1 |
| CHR 0–31 | 8192 | 0 |

**Verification.** Inspect matched the configured iNES MMC3 image, no trainer, original SHA-256 637fa9d773cb39fcd4e55faf46bc53f82ac9d7706f8473adeb06e2b9e95c2414. Established [baseline](baseline-verification.json) once. Loaded initialized empty state. Candidates were applied through map.annotate in bounded chunks, reassembled with unique IDs, loaded, validated together, saved to [state.json](state.json) and exported to [current](../maps/current.json). [pass-001 verification](pass-001-verification.json) confirms validation, generation and byte-identical rebuild of [game.asm](../generated/pass-001/game.asm), [map](../maps/pass-001.json) SHA-256 6e8a32eb80da23bf528542535923b10dff36b6afefe8e1ded75743170dc7fc17. No incoming or attempted lead IDs in [leads](leads.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary and editorial review pending.

**Evidence.** See [gameplay](gameplay.md) and [scenarios](scenarios.json) for all progress routes, per-window captures, accepted fetch totals and gains in checklist order. The local r1/*.json files pair trace.summary with analysis.contexts and preserve full effective slots and hits. Trace detail capacity zero discarded individual instructions by design. Aggregate drops zero. First startup trace stopped at the 30 s budget, then used bounded trace windows separated by untraced frame steps. Other steps finished within budget. Use [record.py](r1/record.py) as the accounting recipe and [session.py](r1/session.py) for RPC conventions. Local snapshots include [selection](r1/select.sav) at F588 and [Krang](r1/fight.sav) at F909.

Natural inputs reached the title code, opening co-op combat, pause/resume, stage selection and Technodrome gameplay. Separate artificial RAM branches exercised sewers, street, skateboard, cutscene, dojo, Krang, Shredder, epilogue, skyline and staff roll. $42 selects the section. D35C advances it after the $0639 countdown, choosing end mode $3C=08 on $42=0C. $0568+slot reduced Krang health. Artificial evidence establishes those fetches only. Staff roll, repeated late transitions and controls revisit established handlers. No obvious normal-play route distinguishes the residual isolated bytes.

**Static method.** [look.py](r1/look.py), [scan.py](r1/scan.py), [nested.py](r1/nested.py), [review.py](r1/review.py) and [build.py](r1/build.py) retain the pass-specific candidate construction. They assume the original empty map and must not replace a later state. Reset FDA1 and NMI FE0C enter the fixed pair. Initial static-only discover_context at 500 instructions each returned 16 and 15 instructions respectively with conservative call barriers. IRQ points into RAM at 0050. Fixed IRQ bodies have register-save, MMC3 and PPU writes, then paired register restores/RTI or shared exit. CPU aliases use effective 8 KiB slots. DB11 writes MMC3 R6 and R7 sequentially with a pair tag and successor. $20..3C even tags map to [tag&31, (tag&31)+1, 30, 31]. The fixed-code map views leave variable slots open. Actual full trace tuples retain transient contexts.

CC98 removes the return address from the stack, doubles the selector and transfers through an inline word list. analysis.pointers on the six CA8A words was treated as hypothesis only. Handler state loads, bank-local pointers abutting matching routines, nested dispatch, common exits and ordinary direct control flow support the static graph. F0CB compares class thresholds and F10A uses the shifted carry for two actor tables. EF35 event dispatch uses both pairs 04 and 16 (EED4 sign dispatch and CC98 shift, including 16:874B..882C handlers for high-bit selectors). Slot types $0412 and substates $058C drive additional nested handlers. Static entry contracts include unobserved handlers and duplicated routines with matching stack, state and continuation logic. No natural use inferred. Raw direct branches were checked against data starts, e.g. constant nonzero BNE before 00:8B8B, inverse carry pair before 10:80B7 and known zero BEQ before 28:974F. Cross-pair conflicts excluded, including embedded-looking words AAA3/AA38 in pair 22 and calls to AC6B inside repeated streams in pair 16. Those source routines are supported by exact duplication in pair 04. Runtime use of those particular paths is open.

Data inspection included indexed references, adjacent returns, pointer and repeated record formats, bank tags, runs and conflicting code checks. Sprite directories in pairs 00, 02 and 08 end at lowest local counted records. Pairs 06/14 contain repeated tile grids. Pairs 24/26 have matching sound engines before descending period tables, event and sequence data. CHR is separately mapped PPU storage. Data annotation may group adjacent structures when only non-code boundaries are clear. Specific subtable extents or all possible selectors are not implied.

**Redirect questions.** Physical half-open gaps follow, all in otherwise classified PRG. Empty lead file on entry. No terminal rejection.

| File range | Slots and CPU | Current obstacle and next test |
|---|---|---|
| [0x141AB,0x141AE) | [10,11,30,31] $819B | Second consecutive JMP F3F1 before data at $819E, first JMP has no fallthrough. Compare caller register contracts and analogous paired actor epilogues. |
| [0x159CD,0x159D0) | [10,11,30,31] $99BD | JMP $9017 between JMP $98D9 and $99C0 state update. Check bank-local tail-call convention and predecessor branch variants. |
| [0x16078,0x16079) | [10,11,30,31] $A068 | Second RTS following A042, immediately before A069. Check split or biased substate pointers including A6DC series. |
| [0x3051F,0x30520), [0x3451F,0x34520) | [24,25,30,31] and [26,27,30,31] $850F | Isolated INY in both audio engines. BCC $8510 and JMP $85BF skip it. Check event cursor preconditions at $8510 and indirect entry biases. |

A direct little-endian scan within the containing pairs found no decisive literal entry reference. Apparent $850F matches included immediate mask $0F before STA zp. Distinguishing alternate entries, structural tail stubs and residual data needs closer routine comparison in redirect. Neither a legal opcode nor lack of hits settles these cases.

## Round 2 disassembly handoff — incomplete

ROM classification: 100.00% (524303 / 524304 bytes classified; 1 bytes unknown).

The percentage rounds up. Decimal PRG 11 has 8191 classified and one unknown. Every other PRG and all CHR banks have 8192 classified each, header 16/16. [Per-bank breakdown](r2/counts.md) from [verification script](r2/verify.py). All 1,949 regions have evidence. Code 92,115 (78,153 Static and 13,962 Observed), other classified 432,188 (169,519 Data, 525 Text, 262,144 Image). Reused [scenarios](scenarios.json) through bosses, ending and staff roll. No new execution, RAM edits or reachability claims. Neither repeated progression nor forcing entry would resolve the isolated return.

Loaded pass-001 via map.load. [Independent decode](r2/review.py) and [checks and edits](r2/apply.py) use PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=analysis/r1. Apply requires the original pass-001 state. Removed only 309,757,1057,1168 and split with map.annotate. Rechecked 343 instruction starts and direct successors, unaffected regions identical. map.validate, [saved state](state.json), [export](../maps/current.json), [pass-002 map](../maps/pass-002.json), [byte-identical verification](pass-002-verification.json), [generated](../generated/pass-002/game.asm). Map SHA-256 6d281b02be5ae578938bf4b5b561260d897755bc5ac419f76d45dff2097e50ff. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

All seven [leads](leads.json) verified Static, no unchanged retry warranted. See [original ranges and evidence](redirect/r01/findings.md). Pair b uses [b,b+1,30,31]. IDs 1937–1953 are new, including preserved data fragments. Refresh commentary from pass-002, especially these intervals. No changes to round one commentary.

- R01-companion, pair 22, 672 bytes. CC98 consumes its JSR return, entries 1/2 track and set state 3 for A177. A11D chooses Y=0/2/4 for A171..A176, retained three speed words. A1EA/A1F9 balance slot changes.
- R01-action, pair 12, 11 bytes. Five dispatch words match BEA3, exact counterpart B886 through RTS. No claim that higher trajectory indices cannot overlap reads.
- R01-packet, pair 20, 42 bytes. DCC3 saves selector over mapping, 8414 preserves X and copies 13 bytes. Four words match packet stride exactly.
- R01-peers, pair 10, 28 bytes. All four odd inputs 7..13 select exactly the complementary triples. X=15 outside this contract. Caller unknown.
- R01-motion-tail and R01-idle-tail, pair 10, three bytes each. No fallthrough or known entry. 819B duplicates three X-based movement exits immediately before independently indexed placement pairs. 99BD matches the alternate state reset transfer at 8967 following another jump, and ends precisely at the A0E8 target 99C0. Neither requires local stack setup.
- R01-audio-resume, pairs 24/26, one byte each. Both fresh paths bypass 850F. The consumed-byte path is supported by nine INY/JMP 8510 sequences per copy and the 85BE/85BF parallel entry. CPX overwrites increment flags. No known entry.

Residual [0x16078,0x16079), pair 10 CPU A068. A042 ends at A067 and A069 begins a type dispatch. [Comparison](r2/verify.py) found six other RTS pairs followed by code, all with the second RTS classified, including one duplicated audio design. Two RTS/60 examples instead begin multi-byte data at the second byte. A068 alone sits between an RTS and code without a supported role. The resemblance favors a return but does not distinguish an independent no-op handler from residual contents. Unlike 850F it has no state-specific operation or parallel consumed-input contract. AA9D supplies A042 only, A07B selects A0A3 as null entry, not A068. See [redirect checks](redirect/r01/findings.md) for biases. Revisit only with independent null-handler or data evidence, such as a matching dispatch layout that accounts specifically for the second return.

## Round 2 redirect handoff — incomplete

Verified pass-002 unchanged. [Rejection review and exact ledger](redirect/r02/findings.md) and [primary tests](redirect/r02/layout.py) compare matched return locations, indexed access and prior accepted isolated exits. Only [0x16078,0x16079), [10,11,30,31] $A068 remains. Six other double returns before code have distinct control roles. The indexed data examples are longer records. Neither assigns the second byte here. No discriminating gameplay route. No new execution, 524,303 classified including 13,962 observed Code. [Leads](leads.json) unchanged except empty r02 pass, no proposed or accepted bytes. Coordinator review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 disassembly — pass-003

[Authorization, prior ambiguity, counts and verification](r3/summary.md). Only [90232,90233) changed, by user exception to Manual Data with meaning unknown. No new structural evidence, execution or lead changes. Header 16/16 and each of PRG 0–31 and CHR 0–31 8192/8192, including the one exception in PRG 11. Map validation and byte-identical checkpoint passed.

## Round 3 redirect handoff — terminal

Pass-003 matches the saved state and current map. The 1,950 physical intervals cover [0,524304) without gaps or overlaps. The sole exception remains Manual Data at [90232,90233), PRG 11, $A068 in [10,11,30,31]. The [round 2 review](redirect/r02/findings.md) still applies. Neither the preceding return nor the following dispatch establishes a role for this byte. Its meaning and reachability remain unknown. The [commentary handoff](../commentary/progress.md) adds no conflicting evidence. All seven [leads](leads.json) remain verified, with no new or updated IDs, proposals or ready work. No experiments repeated. No redirect blocker or further disassembly round indicated.
