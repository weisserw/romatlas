# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly in progress

Input is the initialized workspace (no checkpoint, no incoming leads). Baseline pending.

## D1 | pass-001 | Incomplete

ROM classification: 100.00% (196618 / 196624 bytes classified; 6 bytes unknown).

999 structural annotations with evidence. Code 37,249 bytes, other classified 159,369. Sampled execution covers 3646 distinct physical opcodes (7344 instruction bytes including operands). Artificial branches included, natural sample 2,556 opcodes. Commentary and source audit pending.

|Bank|Code|Other|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|0|8192|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|3251|4941|8192|0|
|PRG 10|6227|1965|8192|0|
|PRG 11|6531|1659|8190|2|
|PRG 12|5904|2288|8192|0|
|PRG 13|2093|6098|8191|1|
|PRG 14|6830|1361|8191|1|
|PRG 15|6413|1777|8190|2|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|

[Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) both byte identical. Internal map.validate succeeded and [current export](../maps/current.json) passed stock checks as [pass-001](../maps/pass-001.json), map SHA256 c553c40f63827f6c490da858e381bad7134f96d824568502ac26468e88812932. [Generated source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. No incoming leads.

[Routes and gains](scenarios.json) and [gameplay](gameplay.md) document stages 1, 5, 7, 9, dragon and separate terminal screens. The initial 200-frame fully traced probe timed out. Short aggregate windows completed. Further play has little prospect for these isolated gaps. Frames can show displaced HUD strips. No display fidelity inference.

Physical unknowns, one byte each, for redirect after commentary
* 17974, 17B9D and 1C4F2 hex. RTS bytes at data/handler and double-return seams. Check repeated routine tails and event target bias, no direct incoming edge established.
* 1A4BD hex. Zero between JMP A499 and following JSR. Check alternate audio-engine residue or alignment.
* 1FCA1 and 1FE7B hex. Compare with 1FAC7 and 1FE74 respectively. They align with trailing operand bytes in copied sequences interrupted by preceding returns. Evaluate generic data as truncated residues separately from complete instructions.

Static evidence in [graph.py](d1/graph.py), [scan.py](d1/scan.py), [make.py](d1/make.py), [refine.py](d1/refine.py) and state region evidence. Historical construction scripts require empty state, do not replay over current work. Reset C000, NMI C1DB and IRQ C200 fixed by physical vectors and initial [0,1,14,15]. Reset discovery probe stopped at conservative propagation (20 candidates). Extended with analysis.decode successors, R6/R7 setter inspection C302/C30D, bank-local A000 jump interfaces 9–13, CFBA mode targets, C831 inline dispatch barriers, B241/B267 stacked RTS targets plus one, E0AF updates, A60B audio commands and matching duplicate entity paths. Consistent register/stack contracts, branch joins and separation from table runs, no unofficial decode accepted. Observed roots cross-checked by CPU address and physical offset. Map views constrain relevant slots only. Detailed traces in d1/*.json retain actual aliases and sampled banks. No execution claim for static tails. In particular A94D in bank 13 consumes two stream bytes and stores through A95F. Sound ID indexing is biased by two, ID zero bypasses lookup at A119 and the first sound header pointer starts A960. A971/A97E table words do not justify decoding inside resources.

Non-code inspection included references, table repetition and neighboring boundaries. Stage banks 0–8 share palette setup and stage layout readers, with additional title and scene resources. Sparse bank tails and repeated bit fields are data without assumed fill purpose. CHR pattern backing separate from CPU. Validation and coverage do not resolve semantic uncertainty.

## Round 1 · Commentary in progress

Input pass-001, 999 annotations. Six unresolved bytes carried forward in the disassembly handoff above. No lead IDs consumed or produced in disassembly.

## Round 1 · Commentary complete on pass-001

ROM classification: 100.00% (196618 / 196624 bytes classified; 6 bytes unknown).

[C1 handoff](c1/handoff.md) covers all current source. [Verification](../commentary/verification.json) byte identical, [reading copy](../commentary/reading-after.asm) refreshed. Frozen map and state unchanged. No lead IDs consumed or produced. [Six redirect questions](../commentary/uncertainties.md). Final editorial acceptance pending. No toolkit issues found.

## Round 1 · Redirect in progress

Input pass-001 and C1. Investigate six isolated gaps from commentary/uncertainties.md. No incoming lead IDs.

## Round 1 · Redirect on pass-001 · incomplete

ROM classification: 100.00% (196618 / 196624 bytes classified; 6 bytes unknown).

[R1 audit and rejection review](redirect/r1/handoff.md) examined all six. [Ready](leads.json) R1-A via BRK resume contract, R1-S and R1-P via relocation and palette argument setup. Three proposed bytes, none accepted here. Three isolated RTS remain ambiguous. Reused D1 scenarios and C1 verification. State and map unchanged. [Report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · Disassembly in progress

Input pass-001, C1, R1-A, R1-S, R1-P. Reuse D1 progression evidence.

## D2 · pass-002 · incomplete

ROM classification: 100.00% (196621 / 196624 bytes classified; 3 bytes unknown).

Loaded pass-001 state, retained all 999 annotations. Added three Static Data annotations without execution claims, now 1002 with evidence, code 37,249 bytes and other classified 159,372. [Leads](leads.json) R1-A/S/P verified. [Independent checks](d2/check.py) and [results](d2/results.txt) supplement [R1 review](redirect/r1/handoff.md). Effective banks [*,13,14,15] for A4AD, [*,*,14,15] for FC91 and FE6B. Physical hex, single bytes.

* R1-A 1A4BD closes the gap between JMP A499 and TickAudio service A4AE. BRK would resume inside JSR at KIL via unchanged C200 interrupt return. No supported halt convention. Zero's purpose uncertain.
* R1-S 1FCA1 corresponds to the operand in STA $73,X after correcting every relocation including the split stacked return across 474 bytes. FC90 is already a selected RTS. Starting at FC91 instead hits KIL at FC95.
* R1-P 1FE7B repeats the high operand and entire six-byte tail of the relocated palette path. FE6A already ends dispatch cases. INC would alter stack or adjacent RAM and consume the #1 argument stored by C2C7. Weaker inference but coherent boundaries. No claim of original build order.

Rechecked neighboring code and consumers for 17974 (11:B964), 17B9D (11:BB8D), 1C4F2 (14:C4E2). Arena indexing ends before B964. Stacked B964 and BB8D enter the following handlers after RTS increments. Nametable calculation returns at C4E1 and attribute service starts C4E3. Spare returns versus leftover bytes remain unresolved. No connected gaps. Reopen for a distinct computed entry or independently bounded residue pattern. Artificial RTS tests would return under either hypothesis. Reused [D1 scenarios](scenarios.json), including ordinary play, stage shortcuts, dragon, ending and game over. No new route likely to resolve these seams. Execution sample unchanged at 3646 opcodes including artificial branches, 2556 natural.

Internal validation passed. Initial request with code views on data correctly rejected before save, corrected to record bank context in evidence. [Export](../maps/pass-002.json) SHA256 3d170e80efdb0b331403903ec25479ad3a805b363e3b6d2b108850663ea9b1e4 passed stock validation and [byte-identical verification](pass-002-verification.json) of [source](../generated/pass-002/game.asm). C1 untouched. Next refresh commentary across current source and review residuals in redirect. [Report](toolkit-issues.md) — no toolkit issues found.

|Bank (each)|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0–8|0|8192|8192|0|
|PRG 9|3251|4941|8192|0|
|PRG 10|6227|1965|8192|0|
|PRG 11|6531|1659|8190|2|
|PRG 12|5904|2288|8192|0|
|PRG 13|2093|6099|8192|0|
|PRG 14|6830|1361|8191|1|
|PRG 15|6413|1779|8192|0|
|CHR 0–7|0|8192|8192|0|

## Round 2 · Commentary in progress

Input pass-002 after D2 verified R1-A, R1-S and R1-P. Preserve C1 and carry forward sound review.

[C2](c2/handoff.md) complete on pass-002. All 1214 units reviewed, reading refreshed and rebuild byte identical. No leads consumed or produced. No toolkit issues found.

## Round 2 · Redirect in progress

Input C2 and pass-002. Review residuals from R1 in light of D2 decisions.

R2 redirect · pass-002 · [plan](redirect/r2/plan.md). Testing local displacement and event order against D2 decisions and checking synthesized entries.

## R2 · pass-002 · incomplete

ROM classification: 100.00% (196621 / 196624 bytes classified; 3 bytes unknown).

[Review and residual ledger](redirect/r2/handoff.md) and [checks](redirect/r2/results.txt). 37,249 code and 159,372 other classified. Physical 17974, 17B9D and 1C4F2 remain ambiguous. No alternate transfer or discriminating copied fragment. No proposals, map edits or new execution. Reused [scenarios](scenarios.json) and C2 byte-identical verification. No toolkit issues found. Coordinator review pending.

## Coordinator rejection review · pass-002

I accept [R2](redirect/r2/handoff.md) as terminal incomplete. Checked the [stack and match survey](redirect/r2/results.txt), [R1 word and branch evidence](redirect/r1/full.txt), [D2 alternate decodes](d2/results.txt) and C2 assembly. The column dispatcher pushes EventReturns+39 then +38 indexed by twice the ID. RTS adds one, so IDs 13 and 15 target B965 and BB8E. The eight ArenaPoints pairs stop at B963 and the large actor path returns at BB8C. The nametable branches converge on or return before C4E1, and the caller saves X:Y then calls C4E3. These observations exclude specific entries only. The seven comparable double returns have separate structural anchors. No comparable event convention, repeated operand fragment or other independent boundary evidence distinguishes a stub from residue at these three positions. Unlike D2 the alternate instruction is a valid self-contained return with no incompatible continuation. A forced entry would not discriminate. No useful revised test or pending progression target identified. R2 consumed no open IDs and produced none. Final editorial acceptance in progress.

## Final handoff · pass-002 · terminal incomplete

ROM classification: 100.00% (196621 / 196624 bytes classified; 3 bytes unknown).

The rounded figure includes 37,249 code bytes and 159,372 other classified bytes. The three single-byte gaps are physical 0x17974, 0x17B9D and 0x1C4F2. See [current line references](../commentary/uncertainties.md) after editorial changes. Historical source line numbers in [R2](redirect/r2/handoff.md) refer to C2 before those edits. [Leads](leads.json) R1-A, R1-S and R1-P were verified by D2. None remain ready. Reopen only with evidence distinguishing the roles described in the rejection review above.

[Checkpoint](pass-002-verification.json) and [final commentary verification](../commentary/verification.json) both byte identical. Internal store and portable map revalidated, with exact agreement against the frozen commentary inputs. [Editorial report](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) cover 1,005 regions including the three unknowns, and 1,214 units. [Reading copy](../commentary/reading-after.asm) refreshed. No new execution beyond [D1](scenarios.json). Later progression and terminal screens used RAM shortcuts. Natural victory unverified. [No toolkit issues found](toolkit-issues.md). [Selection](../archive-options.json) retains all additional conclusions and omits only historical copies of instructions. No archive or publication performed.

## D3 · pass-003 · complete under the user’s batch exception

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

196,621 structurally supported bytes (37,249 code and 159,372 other) plus three user-authorized generic Data fallbacks. The exception to structural proof applies only to the exact pass-002 physical complement, rechecked before annotation as decimal offset and length pairs [[96628,1],[97181,1],[115954,1]]. All three are $60 with unknown meaning. [R2](redirect/r2/handoff.md) and the coordinator rejection review still leave a standalone RTS and residue plausible. Manual provenance, zero confidence, no labels or execution claims.

|File inclusive|MMC3 slots $8000/$A000/$C000/$E000|CPU|Prior ambiguity|
|---|---|---|---|
|0x17974–0x17974|?,11,14,15|$B964|ArenaPoints stops at B963 and event 13 enters B965|
|0x17B9D–0x17B9D|?,11,14,15|$BB8D|BB8C returns and event 15 enters BB8E|
|0x1C4F2–0x1C4F2|?,?,14,15|$C4E2|C4E1 returns and paired calls enter C4E3|

Header 16 classified, 0 unknown. Each PRG bank 0–15 and CHR bank 0–7 has 8,192 classified and 0 unknown. PRG 11 has 8,190 supported plus 2 fallbacks and PRG 14 has 8,191 plus 1. All other counts are supported. No ready leads, new research, gameplay or execution gains. D2 lead outcomes unchanged.

[Checks](d3/results.txt) verified all 1,002 original annotations retained and 1,005 total. Internal validation, state save, current map export, portable validation and [byte-identical checkpoint](pass-003-verification.json) succeeded. [No toolkit issues found](toolkit-issues.md). Commentary refresh pending.

## C3 · pass-003

[Commentary handoff](c3/handoff.md) complete for all 196,624 bytes including three Manual Data fallbacks of unknown meaning. Checked 1,005 regions and 1,214 units. Rebuild byte-identical, reading copy refreshed. No new leads. Redirect and final editorial audit pending.

## R3 · pass-003 · redirect closed

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

[Closure review](redirect/r3/handoff.md) confirmed 196,621 supported bytes plus three Manual Data fallbacks under the user exception. [R2 rejection review](redirect/r2/handoff.md#rejection-review) unchanged. [Leads](leads.json) remain three verified and zero ready. No new proposals, experiments or annotation changes. Final editorial audit pending.

## Round 3 · terminal handoff under the authorized exception

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json) supplied 196,621 structurally supported bytes. [D3](d3/handoff.md) retained every prior region and added only the user-authorized Manual Data ranges [[96628,1],[97181,1],[115954,1]] in decimal file offsets and lengths. Each $60 is still ambiguous between an independent RTS and residue. No new execution claim. The [D1 routes](scenarios.json) include artificial progression and ending shortcuts. Natural victory remains unverified.

[Pass-003](../maps/pass-003.json) SHA256 c16946718e9c75d811403cf3ed5965e3ef09a9e4c072957e1f1c81fb1183e7ec matches the validated store, current export and both frozen commentary inputs. [Checkpoint verification](pass-003-verification.json) passed. [C3](c3/handoff.md) and [R3](redirect/r3/handoff.md) retained pass-003. No lead IDs consumed or produced this round. R1-A, R1-S and R1-P remain verified in the [ledger](leads.json).

[Final editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for all 1,005 regions and 1,214 units. [Final verification](../commentary/verification.json) matched all input bytes. [Source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [remaining uncertainties](../commentary/uncertainties.md) are current. [Archive options](../archive-options.json) preserve the fallback and game profile. All 31 Markdown documents accounted for, including 15 additional selections and six omitted copies of historical instructions. No archive, publication or cleanup performed. [No toolkit issues found](toolkit-issues.md).

### Pass-003 physical coverage

Counts apply to each bank in a grouped row. The first two numeric columns have structural support. Manual Data counts only the user-authorized exception.

|Bank|Code|Other supported|Manual Data|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0–8|0|8192|0|0|
|PRG 9|3251|4941|0|0|
|PRG 10|6227|1965|0|0|
|PRG 11|6531|1659|2|0|
|PRG 12|5904|2288|0|0|
|PRG 13|2093|6099|0|0|
|PRG 14|6830|1361|1|0|
|PRG 15|6413|1779|0|0|
|CHR 0–7|0|8192|0|0|
|Total|37249|159372|3|0|
