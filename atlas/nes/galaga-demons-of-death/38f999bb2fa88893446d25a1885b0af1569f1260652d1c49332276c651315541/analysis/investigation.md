# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly, checkpoint pass-001

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

11,257 Code bytes and 29,719 non-code bytes, including CHR image, header, vectors and generic data. All 40,976 bytes have evidence metadata. Annotation coverage is separate from editorial readiness: only 23 regions currently have semantic labels. Exact per-bank counts are in round1/metrics.json and progress.md.

R1-DISPATCH verified: validated reset/NMI vectors, full decoded control-flow closures, actual natural fetch roots, seven return-address-indexed C301 inline target lists, and coherent handler contracts. The 0x66a8..0x66ab numeric lookup is read by E660 and skipped by an always-taken BPL after LDA #0; recording that data barrier eliminated the only spurious KIL. Primary evidence: round1/static-reviewed.json, closure-reviewed.json, dispatch-reviewed.json, data-review.json. Static routine roles do not claim natural selection of every handler.

R1-DATA verified: entire first 8 KiB bank and most second bank are FF data; fixed CHR is pattern image backing. PPU records BF00..BFFF have explicit C191/BE00 consumers. Audio pitch periods ED8E..EDA5 have indexed APU note consumers, while subsequent pointer/command/note streams are bounded by executable F790. Tail F7B4..FFF9 has 53 reviewed indexed consumers, repeated records/waves/text tiles and FF runs. Small numeric slices use generic Data when no specific role was justified. Supported non-code classification does not require full original schemas. No raw-export fallback was counted.

R1-BITSKIP verified: intentional BIT skip instructions overlap alternate operand-byte entry interpretations. Narrowed the original model concern by using the three-byte BIT as physical emission owner and documenting the alternate entry; all bytes classify Code and rebuild exactly. Earlier issue record preserved with correction, no classification blocker.

Gameplay: natural startup/title/start/stage1 combat, movement, shooting, score and one life lost. Artificial count-only wave completion visits stage2, challenge label, stage10 and associated execution; old enemies persist in skipped transitions, so fidelity is not claimed. Dual/capture and game-over bounded attempts did not establish complete mechanics/terminal screen. Source stage counter wraps FF→FC, suggesting repeating late waves; no separate ending established. Exact recipes and limitations: scenarios.json, gameplay.md, selected snapshots/frames in round1/.

No unresolved structural bytes. Next phase must review full current source, generic data acceptance and routine contracts, then perform final editorial audit. This is not a terminal incomplete exhaustion handoff and needs no residual rejection review. Detailed music/display schemas, capture entry contracts, game-over routing and late-stage fidelity remain semantic/runtime questions, not missing classification evidence. Do not repeat failed state patches without a better supported contract.

Verification: map.validate; python3 run.py checkpoint pass-001; byte_identical=true, ROM hash 38f999bb2fa88893446d25a1885b0af1569f1260652d1c49332276c651315541, map hash f8eb372f099bdb7f8fcd53473c72885e966e5cfb9c831d35aa01c7123f2162fa. See pass-001-verification.json. No toolkit edits, publishing, archiving or deletion. Two nonblocking toolkit findings (one docs/API bug, one editorial missing feature), toolkit-issues.md.

## Round 1 redirect — source contracts, 2026-12-12

Completed analysis/redirect/r1-source-contract-20261212/ investigation. Input exact pass-001 unchanged, zero unknown. Retrieved primary broad-data/dispatcher evidence and current source consumers; no conflicting structural boundary or missing executable contract identified. Decimal helper/caller establishes truncated hit percentage to one decimal within valid-digit/no-overflow limits. Improved source-driven artificial contracts reached GAME OVER/results (25shots9hits36.0%) and active dual ships with14pixel spacing; preserves historical failures and distinguishes artificial mechanics from natural capture. All exact patches, inputs, bounded budgets and selected captures retained. Two verified research records added; no new structural proposal. See results.md for residual dispositions, evidence and diminished-prospect reasons, handoff.md for coordinator. Final editorial audit and fresh verification next; not terminal incomplete and no empty phase cycle recommended.
