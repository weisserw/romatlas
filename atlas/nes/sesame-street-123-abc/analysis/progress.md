# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is initialized workspace 4075bbb9, no checkpoint or ready leads. Baseline pending.

## Pass 001 · verified, incomplete

ROM classification: 99.99% (262127 / 262160 bytes classified; 33 bytes unknown).

44,695 code bytes (35,187 Static and 9,508 Observed), 217,432 non-code (126,212 Data, 90,112 Image, 1,108 Text). Unique physical instruction starts sampled 4,583. No incoming leads or prior rejections. [Evidence](pass1/evidence.md) and [scenarios](scenarios.json) cover natural Astro-Grover, all menus, late arithmetic and shapes, letter wheel and terminal duck/tub sequence using RAM edits. Natural completion of those shortcuts remains untested.

Classified/unknown by physical 8 KiB PRG bank

0 8192/0, 1 8189/3, 2 8192/0, 3 8185/7, 4 8192/0, 5 8188/4, 6 8186/6, 7 8188/4, 8 8192/0, 9 8189/3, 10 8192/0, 11 8189/3, 12 8192/0, 13 8189/3, 14 8192/0, 15 8192/0. Header 16/0. CHR 0–15 each 8192/0.

Remaining file offsets inclusive and redirect questions

- 04007–04009, 08007–08009, 0C007–0C009, 10007–10009, 14007–14009, 18007–18009, 1C007–1C009. Seven identical JMP $FFF0 forms after reset stores. Ordinary MMC1 reset forces the final bank before this fetch. Evaluate the **structural** restart contract of these copies against literal filler using the shared reset template, vectors and X preservation, separately from execution.
- 07C2A–07C2D at $FC1A in [0,1,2,3]. LDA $5D then zero-displacement BEQ into $FC1E, preceded by JMP $FC1E. Compare related object state handlers for a timing or alternate-entry contract.
- In [4,5,6,7], 0B210 and 0E0BD are isolated RTS values at $B200 and $E0AD. Check return conventions and possible shared tails around the former and a three-byte palette just before the latter. 0C6CC–0C6D0 at $C6BC has PLA PLA LDA #$FF RTS, suggesting stack escape near $C63B, but distinguish an intended unwind from an orphan fragment by comparison with callers. 0E00E at $DFFE is FF before marker $83 between exhaustive branches and $E000. Test half-bank alignment against $9FFF and neighboring tag layouts. These need comparative reasoning beyond direct-flow discovery. No repeated gameplay indicated.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. map.validate, map.save and map.export successful. [Checkpoint map](../maps/pass-001.json) SHA-256 bf2d32d00c34200a9a87b5908ea33320df2ffdeaba49e92641f11c6578891dc9 equals current export. Input SHA-256 unchanged. [Assembly](../generated/pass-001/game.asm) awaits full commentary. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers.

## Round 1 · commentary active

Input pass-001, verified. No lead IDs consumed or produced in disassembly. Full current-source review pending.

## Round 1 · commentary handoff

Pass-001 [current source](../commentary/source/game.asm) reviewed across all 1,035 regions, including 717 code regions and notes on 33 unknown bytes. [Scope and verification](../commentary/progress.md) · [reading copy](../commentary/reading-after.asm) · [redirect questions](../commentary/uncertainties.md). Byte-identical rebuild passed and reading copy refreshed. Map and ROM hashes unchanged. No outstanding current-source ranges or new structural claims. Final editorial audit pending. Redirect can compare warm-entry reset templates, the skipped flag read, isolated returns, candidate stack escape and half-bank padding at the twelve original gaps.

## Round 1 · redirect active

Input pass-001 and reviewed commentary 0606a3e4. No lead IDs outstanding. Investigate twelve gaps.

## Round 1 · redirect handoff

Pass-001, source 0606a3e4. [Analysis and rejection review](redirect/r1-contracts/handoff.md), [exact complement](redirect/r1-contracts/check.txt), [leads](leads.json). Compared conditional restart templates with menu X contracts, all tag positions, probe stack and sign results, skipped particle paths and callback/return conventions. R1-reset, R1-tag and R1-escape ready for independent review (27 Static bytes proposed, zero accepted here). R1-flag, R1-wheel and R1-color blocked (07C2A–07C2D, 0B210, 0E0BD). No productive independent avenues deferred. Scenarios reused. [Report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 99.99% (262127 / 262160 bytes classified; 33 bytes unknown).

## Round 2 · disassembly active

Input pass-001 and R1-reset, R1-tag, R1-escape. Retain prior review and investigation.

## Pass 002 · verified, incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

All 1032 regions annotated. 44721 code (35,213 Static, 9,508 Observed), 217433 non-code. Reused 4,583 sampled physical instruction starts and [routes](scenarios.json), no new execution. [Independent checks](pass2/handoff.md) verified [leads](leads.json) R1-reset (21 Static code), R1-tag (1 Static data), R1-escape (5 Static code). Conditional reset retries and probe escape entry remain unobserved. R1-flag $07C2A–07C2D in [0,1,2,3], R1-wheel $0B210 and R1-color $0E0BD in [4,5,6,7] remain blocked pending independent timing, exit or record evidence.

| PRG bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 4663 | 3529 | 8192 | 0 |
| 1 | 8056 | 136 | 8192 | 0 |
| 2 | 6101 | 2091 | 8192 | 0 |
| 3 | 4894 | 3294 | 8188 | 4 |
| 4 | 3319 | 4873 | 8192 | 0 |
| 5 | 6326 | 1865 | 8191 | 1 |
| 6 | 3017 | 5175 | 8192 | 0 |
| 7 | 3273 | 4918 | 8191 | 1 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 12 | 8180 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 12 | 8180 | 8192 | 0 |
| 12 | 1784 | 6408 | 8192 | 0 |
| 13 | 12 | 8180 | 8192 | 0 |
| 14 | 3240 | 4952 | 8192 | 0 |
| 15 | 12 | 8180 | 8192 | 0 |
| Header | 0 | 16 | 16 | 0 |
| CHR 0–15 each | 0 | 8192 | 8192 | 0 |

map.validate/save/export passed. State, current and [checkpoint](../maps/pass-002.json) SHA-256 d51a4c2cdac37807b57759366c6c5f8930c7a7c4ab3b5ad333a669ebe6590b89. [Rebuild](pass-002-verification.json) byte-identical. [New source](../generated/pass-002/game.asm) pending commentary. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · commentary active

Input pass-002 d51a4c2c. Preserve pass-001 commentary and carry valid review. Six unknown bytes.

## Round 2 · commentary verified, redirect active

[Commentary](../commentary/progress.md) on pass-002 d51a4c2c, source 96e3a906. All 1,035 regions reviewed, byte-identical verification, no leads changed. Redirect input R1-flag, R1-wheel and R1-color with prior review retained. Coordinator supplemental check for synthesized return or high-first references in each effective 32 KiB view found no contiguous target-minus-one words in either order. Extra high-first matches B2 00 at CPU E68E in a tile sequence and F43B across STA operand and BRK, E0 AD at C2C1 across branch displacement and LDA. These provide no callback evidence. No claim about arbitrary computed addresses.

## Round 2 · redirect handoff, incomplete

Pass-002 d51a4c2c, commentary 96e3a906. [Rejection review](redirect/r2-islands/handoff.md), [exact complement and comparisons](redirect/r2-islands/bounds.txt), [leads](leads.json). Compared short forward jumps and literal islands, split-frame return and actual color strides against the prior rejection premises. R1-flag, R1-wheel and R1-color remain blocked at 07C2A–07C2D, 0B210 and 0E0BD. No new proposals, accepted bytes or gameplay edits. No promising tests outstanding. Coordinator review required. No toolkit issues found.

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

## Terminal handoff · round 2 · classification incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

The displayed percentage rounds 99.997711… up to 100.00. Corrected the redirect summary's rounding above. The workflow ends after rejection review. The ROM remains incomplete. [Pass-002](../maps/pass-002.json) and both current maps share d51a4c2cdac37807b57759366c6c5f8930c7a7c4ab3b5ad333a669ebe6590b89. Both validations passed. [Generated rebuild](pass-002-verification.json) and [commentary audit](../commentary/audit.json) are byte-identical. [Reading copy](../commentary/reading-after.asm) refreshed. [Editorial findings](../commentary/editorial-audit.md) cover 1,035 regions and 1,584 unit slices. No toolkit issues found in the [report](toolkit-issues.md).

I inspected the [first comparisons](redirect/r1-contracts/check.txt), reran the [final ledger](redirect/r2-islands/bounds.txt) with identical results, and checked the [rejection review](redirect/r2-islands/handoff.md) against the source. [Lead history](leads.json) records R1-reset, R1-escape and R1-tag verified and the following three unresolved. No actionable proposals remain.

* R1-flag, file $07C2A–07C2D. At $FC1A in [0,1,2,3] a possible load and zero-distance branch have no surviving effect on the randomizer. The earlier particle test branches to a distinct loop path. Neither instruction alone has an independent role or a timing constraint, and short skipped literals also occur. The nearby jump pins the join only.
* R1-wheel, file $0B210. At $B200 in [4,5,6,7] the frame wrappers transfer their return to the split routine. The parallel $B414 exit has a guard selecting it. Its existence supports a possible RTS here without proving it. Neither a stack contract like the accepted probe escape nor a repeated data layout like the tags constrains this single byte.
* R1-color, file $0E0BD. At $E0AD in [4,5,6,7] the preceding three colors are consumed. Tub palettes pack triples and variant colors can occupy more storage than uploaded. Neither supplies a repeated spacer convention here. The final byte could also stand alone as a return.

These local ambiguities concern code versus data. No requirement for a live caller was imposed. A forced fetch would not distinguish the alternatives. [Progression](scenarios.json) covers the four games, advanced modes and a RAM-assisted tub sequence, with no supported separate campaign. Reopen only on distinguishing evidence such as a constrained timing path, independently selected callback or repeated record layout. No phase is awaiting execution. Archive selection is in archive-options.json. No archive, publication or cleanup performed.

## Pass 003 · round 3 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

**Authorization.** The user explicitly authorized this batch of six residual bytes as generic Data of unknown meaning. The physical complement of pass-002 d51a4c2c matched exactly `[[31786,4],[45584,1],[57533,1]]` before editing, within the ten-byte limit. Three map.annotate calls added unlabeled Manual regions 1033–1035 with confidence 0.0. All 1,032 prior regions survived unchanged.

**Evidence limits.** The [round 2 review](redirect/r2-islands/handoff.md) still leaves code versus data unresolved for these six bytes. The authorization supplies their classification. Independent structural evidence covers the other 262,154 bytes. Prior [lead outcomes](leads.json) stand. No new research, gameplay, execution or reachability claims. The [routes](scenarios.json) previously sampled 4,583 distinct physical instruction starts.

| Lead | Physical file range inclusive | CPU and effective PRG banks | Prior ambiguity |
|---|---|---|---|
| R1-flag | $07C2A–07C2D | $FC1A–FC1D [0,1,2,3] | Possible skipped test has no distinct effect or proven timing role. Literal bytes remain possible. |
| R1-wheel | $0B210 | $B200 [4,5,6,7] | A return lacks a selecting guard. No data layout established. |
| R1-color | $0E0BD | $E0AD [4,5,6,7] | The preceding color triple ends before this byte. Neither a spacer nor a return is established. |

All 1035 regions annotated. 44,721 code bytes (35,213 Static and 9,508 Observed), 217,439 non-code bytes including the six Manual bytes.

| PRG bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 4663 | 3529 | 8192 | 0 |
| 1 | 8056 | 136 | 8192 | 0 |
| 2 | 6101 | 2091 | 8192 | 0 |
| 3 | 4894 | 3298 | 8192 | 0 |
| 4 | 3319 | 4873 | 8192 | 0 |
| 5 | 6326 | 1866 | 8192 | 0 |
| 6 | 3017 | 5175 | 8192 | 0 |
| 7 | 3273 | 4919 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 12 | 8180 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 12 | 8180 | 8192 | 0 |
| 12 | 1784 | 6408 | 8192 | 0 |
| 13 | 12 | 8180 | 8192 | 0 |
| 14 | 3240 | 4952 | 8192 | 0 |
| 15 | 12 | 8180 | 8192 | 0 |
| Header | 0 | 16 | 16 | 0 |
| CHR 0–15 each | 0 | 8192 | 8192 | 0 |

map.validate, save and export succeeded. Both saved maps passed CLI validation. State, current and [pass-003](../maps/pass-003.json) share SHA-256 beb76a834f1343b94f159ff268ccb1fe158c6b58b4434497c4320519ff90dfb2. [Rebuild](pass-003-verification.json) byte-identical, ROM hash unchanged. [Generated source](../generated/pass-003/game.asm) awaits commentary and final editorial review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Retained handoff](pass3/handoff.md)

## Round 3 · commentary active

Input pass-003 beb76a83. Carry pass-002 review where unchanged and recheck R1-flag, R1-wheel and R1-color as Manual Data. No new leads.

## Round 3 · commentary complete

[Handoff](../commentary/progress.md) for pass-003 beb76a83, source 20236f47. [Strict audit](../commentary/audit.json) passed all 1,035 regions and 1,584 unit slices, fresh byte-identical verification and reading refresh. No pending source ranges. The six user-authorized Manual Data bytes retain unresolved structural roles.

## Round 3 · redirect closed

[Closure](redirect/r3-closure/handoff.md) on pass-003 beb76a83 and audited source 20236f47. All 262,160 bytes mapped, zero unknown. Six user-authorized Manual Data bytes remain structurally unresolved. Round 2 findings and lead statuses stand. No new proposals or ready leads.

## Round 3 terminal handoff · accepted under the six-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-003](../maps/pass-003.json) is final. Independent evidence covers 262,154 bytes. The [user-authorized fallback](pass3/handoff.md) accounts for the remaining six. R1-flag, R1-wheel and R1-color retain their original ambiguity. The [closure](redirect/r3-closure/handoff.md) and [lead history](leads.json) contain no ready proposals. Execution coverage is unchanged.

Both maps validated. The [checkpoint rebuild](pass-003-verification.json) and [audited source](../commentary/audit.json) matched the unchanged ROM byte for byte. The [editorial review](../commentary/editorial-audit.md) covers the full inventory. The [reading copy](../commentary/reading-after.asm) matches the source. Checked the archive document contract and retained all findings and handoffs in the [selection](../archive-options.json). Only superseded instruction copies are marked for omission. No archive, cleanup or publication performed. Scratch remains 228 KiB with 21 GiB available. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
