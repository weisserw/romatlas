# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input is initialized workspace 5af9190d, no prior checkpoint or leads. Baseline pending.

## Round 1 disassembly checkpoint pass-001

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

44,469 code bytes and 86,619 non-code bytes. All 946 regions carry evidence. Unique sampled instruction footprints cover 11,687 bytes at 5,683 starts including 10,655 bytes in unedited scenarios, 1,032 additional bytes in edited play. Other 32,782 code bytes are static. Capacity zero intentionally discards details, aggregate drops zero. [Scenarios](scenarios.json) include ordinary Knockout gameplay, League, controls, an artificial win and terminal congratulations. [Investigation](investigation.md) records bank contracts and data checks. No incoming lead IDs or failed leads pending. Structural pass complete subject to review. Full current-source commentary and editorial verification remain.

[Raw baseline](baseline-verification.json) verified once. Internal map.validate passed, [saved state](state.json) exported to [current map](../maps/current.json). [Checkpoint](pass-001-verification.json) validates [pass-001](../maps/pass-001.json) and byte-identical [source rebuild](../generated/pass-001/game.asm). Map SHA-256 6bae49dd8d2372cddca75b45175cf33bc1d7ee4edbc45cf737414f3321fa1f0b. Input SHA-256 unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| PRG 8 KiB | Code | Data incl. text, images, padding | Unknown |
|---|---:|---:|---:|
| Header |0|16|0|
| 0 | 7684 | 508 | 0 |
| 1 | 3262 | 4930 | 0 |
| 2 | 2959 | 5233 | 0 |
| 3 | 2634 | 5558 | 0 |
| 4 | 4947 | 3245 | 0 |
| 5 | 735 | 7457 | 0 |
| 6 | 7 | 8185 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 7 | 8185 | 0 |
| 9 | 0 | 8192 | 0 |
| 10 | 6490 | 1702 | 0 |
| 11 | 4280 | 3912 | 0 |
| 12 | 1171 | 7021 | 0 |
| 13 | 850 | 7342 | 0 |
| 14 | 4695 | 3497 | 0 |
| 15 | 4748 | 3444 | 0 |

## Round 1 — commentary in progress

Input pass-001, no lead IDs produced or consumed. Classification reported to user.

[Commentary handoff](handoffs/round-1-commentary.md) on unchanged pass-001 covers all 946 regions, no pending readability ranges. Fresh byte-identical verification and refreshed reading copy. No leads consumed or added. Final acceptance pending.

## Round 1 — redirect in progress

Input pass-001 and round 1 commentary. Check structural consistency including the conditional pattern source.

[Redirect complete](handoffs/round-1-redirect.md) on unchanged pass-001. Empty residual, no incoming or ready leads. Artificial ending replay reached rotating credits. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Final coordinator acceptance pending.

## Round 1 — final editorial acceptance in progress

Input pass-001 after redirect r1-closure. Check list transfer aliases and incorporate audio and credit findings.

## Round 1 terminal handoff — whole-ROM classification complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001](pass-001-verification.json) unchanged across commentary, [redirect review](redirect/r1-closure/review.md) and editorial acceptance. Sorted physical intervals cover the entire image without gaps or overlaps. All 946 have evidence, including 44,469 code bytes and 86,619 non-code bytes. Both configured store and map validators passed. Checkpoint, current map, internal store and frozen inputs match by SHA-256. No lead IDs consumed, produced or outstanding in [ledger](leads.json).

[Editorial acceptance](../commentary/editorial-audit.md) resolved the transfer aliases and incorporated audio and credit findings. [Audit](../commentary/audit.json) passed on all 946 regions and 1,405 reviewed unit pieces. Verified [assembly](../commentary/source/game.asm) SHA-256 bde839c0148d3865f33fe50fc9a1f080929d9c490c5d2101ca17d6c90fa6755a against audit, verification and [reading copy](../commentary/reading-after.asm). Rebuilt image matches the unchanged input. [Uncertainties](../commentary/uncertainties.md) remain about game meanings and natural use. The observed count above belongs to pass-001. [Redirect](handoffs/round-1-redirect.md) additionally sampled the credits after an artificial season shortcut, without changing provenance. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain both handoffs and the redirect plan and review. The two omitted working fragments are verbatim duplicates of the counts and summary here. All additional Markdown paths reconciled against the toolkit selection contract. Game metadata follows [gameplay research](gameplay.md). Disk at handoff had 23 GiB free and round 1 scratch used 196 KiB. No archive, cleanup or publication performed.
