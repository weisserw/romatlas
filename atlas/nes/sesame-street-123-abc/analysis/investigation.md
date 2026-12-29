# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Round 1 · redirect handoff

Pass-001, source 0606a3e4. [Analysis and rejection review](redirect/r1-contracts/handoff.md), [exact complement](redirect/r1-contracts/check.txt), [leads](leads.json). Compared conditional restart templates with menu X contracts, all tag positions, probe stack and sign results, skipped particle paths and callback/return conventions. R1-reset, R1-tag and R1-escape ready for independent review (27 Static bytes proposed, zero accepted here). R1-flag, R1-wheel and R1-color blocked (07C2A–07C2D, 0B210, 0E0BD). No productive independent avenues deferred. Scenarios reused. [Report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 99.99% (262127 / 262160 bytes classified; 33 bytes unknown).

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

## Final review

[Round 2](redirect/r2-islands/handoff.md) left six unknown bytes. See the [terminal handoff](progress.md#terminal-handoff--round-2--classification-incomplete) for the independent decision, current audit and resumption conditions.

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

## Round 3 final disposition

[Redirect closed](redirect/r3-closure/handoff.md) after the [authorized fallback](pass3/handoff.md) and [full editorial acceptance](../commentary/editorial-audit.md). No unresolved map gaps remain. The six Manual bytes retain their structural ambiguity.
